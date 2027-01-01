"""FILM=name audio.py OUT.wav : voice, a bed in the film's own key and tempo, and foley. Built on the v2 mixer."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import film, shots; from kit import P; FILM = film.FILM
src = open(film.V2+'/audio.py').read(); i, j, k = src.index('# ------------------------------------------------- bed'), src.index('# ------------------------------------------------- foley'), src.index('# ------------------------------------------------- mix')
# key shift, beat length, hush (from, to)
SPANS = dict(kekbatik=lambda a: (0, .60, (a['chill']+P('chill', 1)+.2, a['cut']+P('cut', 1)-.05)), karamel=lambda a: (-5, .66, (a['flip']+1.2, a['wobble']+.42)),
             masakmerah=lambda a: (-3, .56, (a['split']-.1, a['split']+P('split', 1)-.05)), cucur=lambda a: (2, .52, (a['crack']-.05, a['dip']-.02)))
bed = src[i:j]
def sub(a, b):
    global bed
    assert a in bed, a; bed = bed.replace(a, b)
sub("Q = .6;", "TR, Q, (hush0, hush1) = SPANS[FILM](ST); mm = lambda s: midi(s)+TR;"); sub("hush0, hush1 = ST['honey']+DU['honey']*.35, ST['thecut']+2.35; intro = ST['ginger'];", "intro = ST[film.LINES[1][0]];"); sub("ST['plating']-.5", "SECS-9."); sub("ST['hero']+DU['hero']-ST['plating']-2.3", "6.2"); sub("ST['plating']+.05", "SECS-8.6"); sub("put('cello', note('cello', midi('A4'), hush1-hush0+.1-1.7, .2, .5, .5), hush0, .16)", "(hush1-hush0 > 1.2) and put('cello', note('cello', midi('A4')+TR, hush1-hush0-.5, .2, .4, .5), hush0, .16)")
bed = bed.replace('midi(', 'mm(').replace('mm = lambda s: mm(s)+TR', 'mm = lambda s: midi(s)+TR').replace("mm('A4')+TR", "mm('A4')")
if FILM == 'masakmerah': bed = bed.replace("A_ = [('F2', 'A3', 'C4', 'E4'), ('D2', 'A3', 'C4', 'F4'), ('G2', 'A#3', 'D4', 'F4'), ('C2', 'A#3', 'D4', 'E4')]", "A_ = [('D2', 'A3', 'D4', 'F4'), ('G2', 'A#3', 'D4', 'G4'), ('C2', 'G3', 'C4', 'E4'), ('F2', 'A3', 'C4', 'F4')]")
fol = src[j:k]; keep = [l for l in fol.split('\n') if l.startswith('def ')]
code = '\n'.join([src[:i], bed, '\n'.join(keep), open(HERE+'/foley.py').read(), src[k:]])
exec(compile(code, 'mix', 'exec'), dict(globals(), __name__='__main__'))
