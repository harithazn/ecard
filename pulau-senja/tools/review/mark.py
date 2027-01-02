#!/usr/bin/env python3
# Marks on the list: python3 tools/review/mark.py GROUP NAME[,NAME ...] REVIEWS [note] (names that hold a comma: put | between names)   REVIEWS: 123 puts a mark on reviews 1, 2 and 3; 0 takes all marks away (it was drawn anew). Add n to say it is drawn by this hand now: 123n.
# Without anything: how far we are. A mark means: looked at it myself, large, and what was wrong is put right.
import sys, os, collections
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../docs/REVIEW.tsv'); L = [l.split('\t') for l in open(F).read().rstrip('\n').split('\n')]
if len(sys.argv) < 4:
    n = collections.OrderedDict()
    for r in L[1:]: q = n.setdefault(r[0], [0, 0, 0, 0, 0, 0, 0]); q[0] += 1; q[1] += r[2] == 'new'; [q.__setitem__(i - 1, q[i - 1] + (r[i] == 'x')) for i in range(3, 8)]
    print('group'.ljust(22), 'all  new   1   2   3   4   5'); [print(a.ljust(22), ' '.join(str(x).rjust(3) for x in q)) for a, q in n.items()]; t = [sum(q[i] for q in n.values()) for i in range(7)]; print('together'.ljust(22), ' '.join(str(x).rjust(3) for x in t)); sys.exit()
g, names, rev = sys.argv[1], sys.argv[2], sys.argv[3]; note = sys.argv[4] if len(sys.argv) > 4 else None; N = None if names == 'all' else set(names.split('|' if '|' in names else ',')); hit = 0
for r in L[1:]:
    if r[0] == g and (N is None or r[1] in N):
        hit += 1; r += [''] * (9 - len(r))
        if '0' in rev: r[3:8] = [''] * 5
        for c in rev:
            if c in '12345': r[2 + int(c)] = 'x'
        if 'n' in rev: r[2] = 'new'
        if note: r[8] = note
open(F, 'w').write('\n'.join('\t'.join(r) for r in L) + '\n'); print(hit, 'marked'); sys.exit(0 if hit and (N is None or hit == len(N)) else 1)
