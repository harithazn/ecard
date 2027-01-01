"""check_speech.py MIX.wav : transcribes the finished mix and compares it with the script"""
import sys, os, re, difflib, soundfile as sf
from scipy.signal import resample_poly; from script import LINES; from faster_whisper import WhisperModel
x, sr = sf.read(sys.argv[1]); x = resample_poly(x.mean(1), 1, 3).astype('f4'); m = WhisperModel(os.environ['TTS_DIR']+'/wh', device='cpu', compute_type='int8', cpu_threads=3); n = lambda t: re.sub(r"[^a-z' ]", '', t.lower()).split(); h = []
for a, b in ((0, 30), (27, 57), (54, 84)): # overlapping windows, so nothing is lost at a join
    s, _ = m.transcribe(x[a*16000:b*16000], language='en', beam_size=5, condition_on_previous_text=False, initial_prompt='A recipe for nasi ayam with pandan, star anise and cardamom.'); h.append(' '+' '.join(n(' '.join(q.text for q in s)))+' ')
for shot, p in LINES:
    for sent in re.findall(r'[^.?!]+', ' '.join(t for t, _ in p)):
        w = ' '.join(n(sent))
        if w and not any(f' {w} ' in q for q in h): print('not exact:', shot, '|', w)
print('done')
