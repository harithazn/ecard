"""FILM=name overlay.py words | seg FRAMES OUT from to : the v2 caption tool with this film's words and tags"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, shots, re
src = open(film.V2+'/overlay.py').read(); src = re.sub(r"TAGS = \[.*\]\n", "TAGS = shots.TAGS\n", src)
def sub(a, b):
    global src
    assert a in src, a; src = src.replace(a, b)
sub("for s, a, b, x in TAGS: t0, d = T[s]; ev.append((t0+a, t0+(b or d-.10), tag(x), 300, 't'))", "for s, a, b, x, *at in TAGS: t0, d = T[s]; ev.append((t0+a, t0+(b or d-.10), tag(x), (at[1] if at else 300), 't', at[0] if at else W//2))")
sub("cap(x), 1345, 'c')", "cap(x), 1345, 'c', W//2)"); sub("for a, b, o, y, kind in ev:", "for a, b, o, y, kind, cx in ev:"); sub("(W//2-q.width//2,", "(cx-q.width//2,"); sub("KEEP = {", "KEEP = {('kek', 'batik'), ('pecah', 'minyak'), ('masak', 'merah'), ('ayam', 'masak'), ('cucur', 'udang'), ('red', 'oil'), ('condensed', 'milk'), ('evaporated', 'milk'), ('bean', 'sprouts'), ('peanut', 'sauce'), ('hot', 'oil'), ('baking', 'powder'), ('lime', 'water'), ")
exec(compile(src, 'overlay', 'exec'))
