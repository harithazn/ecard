"""Shared plumbing: picks the film from $FILM and lets the v2 tools (voice, captions) run on it."""
import os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.environ['FILM']; V2 = os.path.join(HERE, '..', 'v2')
from scripts import FILMS
F = FILMS[FILM]; LINES, TAGS = F['lines'], F['tags']
sc = types.ModuleType('script'); sc.LINES = LINES; sys.modules['script'] = sc
