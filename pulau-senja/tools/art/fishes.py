# All the fish of the game. python fishes.py [names] -> f2/NAME.png (the big picture) and f2/NAME_s.png (the small one for the bag)
import sys, os
from concurrent.futures import ProcessPoolExecutor
import fish as F, fish1, fish2, fish3, fish4
def one(n): p = F.Pic(); F.ALL[n](p); p.done().save(f'f2/{n}.png'); F.little(p).done().save(f'f2/{n}_s.png')
if __name__ == '__main__':
    os.makedirs('f2', exist_ok=True); want = sys.argv[1:] or list(F.ALL)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, want))
    print(len(want), 'fish')
