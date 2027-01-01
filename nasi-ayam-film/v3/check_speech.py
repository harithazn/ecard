"""FILM=name check_speech.py MIX.wav : hears the finished mix shot by shot and compares with the script"""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, shots, soundfile as sf; from scipy.signal import resample_poly; from faster_whisper import WhisperModel
x, _ = sf.read(sys.argv[1]); x = resample_poly(x.mean(1), 1, 3).astype('f4'); m = WhisperModel(os.environ['TTS_DIR']+'/wh', device='cpu', compute_type='int8', cpu_threads=2); n = lambda t: re.sub(r"[^a-z' ]", '', t.lower()).split(); TL, N = shots.timeline(); T = N/30.; h = []
for a in range(0, int(T), 20): h.append(' '+' '.join(n(' '.join(q.text for q in m.transcribe(x[a*16000:int(min(T, a+27)*16000)], language='en', beam_size=5, condition_on_previous_text=False, initial_prompt='A Malaysian recipe: '+film.F['title']+'.')[0])))+' ')
bad = [w for sent in re.findall(r'[^.?!]+', ' '.join(t for _, p in film.LINES for t, _ in p)) for w in [' '.join(n(sent))] if w and not any(f' {w} ' in q for q in h)]; print(film.FILM, round(T, 1), 's, frames', N, '| not exact:', bad)
