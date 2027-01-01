"""voice.py OUTDIR : speaks script.py with Kokoro-82M. Pronunciation from misaki's lexicon plus hand-set weak forms."""
import sys, os, re, json, importlib.util, numpy as np, onnxruntime as ort, soundfile as sf
from script import LINES
T = os.environ['TTS_DIR']; D = os.path.dirname(importlib.util.find_spec('misaki').origin)+'/data/'
GOLD, SILV = json.load(open(D+'us_gold.json')), json.load(open(D+'us_silver.json'))
WEAK = {'a': 'ɐ', 'the': 'ðə', 'of': 'ʌv', 'and': 'ænd', 'to': 'tə', 'you': 'ju', 'your': 'jʊɹ', 'it': 'ɪt', "it's": 'ɪts', 'in': 'ɪn', 'into': 'ˌɪntu', 'is': 'ɪz', 'are': 'ɑɹ', 'so': 'sO', 'if': 'ɪf', 'with': 'wɪð', 'some': 'sˌʌm', 'that': 'ðæt', "that's": 'ðæts', 'them': 'ðɛm', 'on': 'ˌɔn', 'when': 'wˌɛn', 'because': 'bəkˌʌz', 'has': 'hæz', 'have': 'hæv', "let's": 'lˌɛts', "there's": 'ðɛɹz', 'like': 'lˌIk', 'while': 'wˌIl', 'just': 'ʤˌʌst', 'for': 'fɔɹ'}
HAND = {'nasi': 'nˈɑsi', 'ayam': 'ˈIjɑm', 'pandan': 'pˈɑndˌɑn', 'anise': 'ˈænɪs', 'cardamom': 'kˈɑɹdəməm', 'soy': 'sˈY', 'on.': 'ˈɔn', 'lid': 'lˈɪd', 'not': 'nˈɑt', 'goes': 'ɡˌOz', 'gets': 'ɡˌɛts', 'poured': 'pˈɔɹd', 'pour': 'pˈɔɹ', 'no': 'nˈO'}
STRONG = {('marinade', 'that'): 'ðˈæt', ('stock', 'on'): 'ˈɔn', ('frying', 'out'): 'ˈWt'}
def ph(word, shot):
    w = word.lower()
    for d in (STRONG,): 
        if (shot, w) in d: return d[(shot, w)]
    if w in HAND: return HAND[w]
    if w in WEAK: return WEAK[w]
    v = GOLD.get(w, SILV.get(w))
    if isinstance(v, dict): v = v.get('DEFAULT') or next(x for x in v.values() if x)
    if v: return v
    for suf, ps in (('s', 'z'), ('ed', 'd'), ('ing', 'ɪŋ')):
        for base in (w[:-len(suf)], w[:-len(suf)]+'e'):
            if w.endswith(suf) and base in GOLD: b = GOLD[base]; b = b if isinstance(b, str) else b['DEFAULT']; return b+('s' if suf == 's' and b[-1] in 'ptkfθ' else 't' if suf == 'ed' and b[-1] in 'ptkfθsʃʧ' else ps)
    raise KeyError(word)
def phon(text, shot):
    t = re.sub(r'the (?=[aeiou])', 'thee ', text); out = []
    for m in re.findall(r"[A-Za-z']+|[.,?!]", t): out.append(m if m in '.,?!' else ('ði' if m == 'thee' else ph(m, shot)))
    return re.sub(r' ([.,?!])', r'\1', ' '.join(out))
cfg = {c: i for i, c in enumerate(json.load(open(os.path.dirname(importlib.util.find_spec('kokoro_onnx').origin)+'/config.json'))['vocab'])} if 0 else None
def vocab():
    from kokoro_onnx.config import DEFAULT_VOCAB as v
    return v
if __name__ == '__main__':
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    V = vocab(); S = ort.InferenceSession(T+'/kokoro.onnx'); voice = sys.argv[2] if len(sys.argv) > 2 else 'af_heart'; spd = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    W = WhisperModel(T+'/wh', device='cpu', compute_type='int8', cpu_threads=4)
    st = np.fromfile(f'{T}/kjs/package/voices/{voice}.bin', 'f4').reshape(-1, 256); out = sys.argv[1]; os.makedirs(out, exist_ok=True); SR = 24000
    sents, cur = [], [] # whole sentences, even when one runs across a cut
    for shot, phr in LINES:
        for k, (text, gap) in enumerate(phr):
            cur.append((shot, k, text, gap))
            if text[-1] in '.?!' and not shot == 'plating' or (shot == 'plating' and k == len(phr)-1): sents.append(cur); cur = []
    cue = {s: [] for s, _ in LINES}; words = {}; bad = 0; norm = lambda w: re.sub(r"[^a-z']", '', w.lower())
    for sent in sents:
        p = ' '.join(phon(t, s) for s, _, t, _ in sent); ids = [V[c] for c in p]; x = S.run(None, dict(input_ids=np.array([[0, *ids, 0]]), style=st[[len(ids)]], speed=np.array([spd], 'f4')))[0].ravel()
        i = np.where(np.abs(x) > .012)[0]; x = x[max(0, i[0]-480):i[-1]+1600]; x[-900:] *= np.linspace(1, 0, 900); txt = ' '.join(t for _, _, t, _ in sent)
        seg, _ = W.transcribe(resample_poly(x, 2, 3).astype('f4'), language='en', beam_size=5, word_timestamps=True, initial_prompt='A recipe for nasi ayam with pandan, kicap, star anise and cardamom.'); ws = [w for q in seg for w in q.words]
        a, b = [norm(w.word) for w in ws], [norm(w) for w in txt.split()]; ok = a == b; bad += not ok; print('OK ' if ok else '?? ', f'{len(x)/SR:5.2f}s', txt, '' if ok else '   HEARD: '+' '.join(w.word.strip() for w in ws))
        cuts, n = [0], 0; e = np.convolve(np.abs(x), np.ones(480)/480, 'same')
        for s, k, t, g in sent[:-1]: n += len(t.split()); c = (ws[min(n, len(ws)-1)].start+ws[min(n, len(ws)-1)-1].end)/2; lo, hi = int(max(0, c-.22)*SR), int((c+.22)*SR); cuts.append(lo+int(np.argmin(e[lo:hi])))
        cuts.append(len(x)); n = 0
        for (s, k, t, g), i0, i1 in zip(sent, cuts, cuts[1:]):
            y = x[i0:i1].copy(); joined = i1 != len(x) and s != 'plating'; f = min(120, len(y)//4); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); sf.write(f'{out}/{s}_{k}.wav', y, SR); cue[s].append([len(y)/SR, 0. if joined else g, t])
    cue['_words'] = {}; d = cue['plating']; cue['_words']['plating'] = [round(sum(a+b for a, b, _ in d[:k]), 3) for k in range(4)]
    json.dump(cue, open(out+'/cue.json', 'w'), indent=1); print('sentences misheard:', bad, 'of', len(sents), ' total', round(sum(a+b for s, _ in LINES for a, b, _ in cue[s]), 1), 's')
