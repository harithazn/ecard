"""The film named in $FILM, in the shape the v2 caption and audio tools expect."""
import film, importlib, kit
from kit import *
MOD = importlib.import_module(film.FILM); LINES, TAGS = film.LINES, film.TAGS
def timeline(): return kit.build(MOD.SHOT)
