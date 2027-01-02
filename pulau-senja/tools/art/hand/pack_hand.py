# Puts everything drawn by hand into the game: python pack_hand.py. Writes art/two/hand.png and its places in map.json, and hangs the new sign on the clinic.
# Runs after ../pack.py. A picture drawn here takes the place of the older one with the same name.
import json, os, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); OUT = here + '/../../../art/two/'
import hen, duck, cat, dog, rabbit, buffalo, quail, peafowl, monkey, silkworm, pumpkin, cabbage, strawberry, potato, melon, wheat, sheep, goat, cow, donkey, meteor, sign, table
import importlib, sprout
# one plant per file, c/<file>0 and c/<file>1, the second with its light still from the upper left. They stand in the middle of their picture
PLANTS = '''tomato eggplant corn chili carrot pineapple sunflower rice bokchoy garlic mint longbean tulip blueberry lavender artichoke butterflypea cucumber okra passionfruit hibiscus cotton sweetpotato yam peanut ginger roselle grapes cosmos soybean banana sugarcane tea coffee vanilla bellflower stormberry candycloud emberfruit clockmelon glasspear ghostpepper starfall snowlotus moonfruit firstseed'''.split()
P = {}
# what there is: key, how to draw it, where it stands. None: the middle of its foot
ONE = [(f'c/{n}{v}', m, v, ax + (v if n == 'pump' else 0), None) for n, m, ax in (('pump', pumpkin, 27), ('cabb', cabbage, 31), ('straw', strawberry, 25), ('potato', potato, 25.5), ('wheat', wheat, 28)) for v in (0, 1)] + [(f'd/melon{v}', melon, v, 32, None) for v in (0, 1)] + [(f'c/{n}{v}', importlib.import_module(n), v, None, None) for n in PLANTS for v in (0, 1)] + [(f'd/{k}{v}', f, v, None, None) for k, f in (('seed', sprout.seed), ('sprA', sprout.small), ('sprB', sprout.middle), ('sprC', sprout.big), ('sunb', sprout.sun), ('grassB', sprout.grassB), ('grassC', sprout.grassC), ('vineB', sprout.vineB), ('vineC', sprout.vineC), ('lowB', sprout.lowB), ('lowC', sprout.lowC), ('oddB', sprout.oddB), ('oddC', sprout.oddC)) for v in (0, 1)] + [('p/meteor', meteor, None, 38, 48)]
import fence, yard
# what stands in the yard. f/KIND.LINKS/0-1: a fence, see fence.py; m/ID: what stands on the farm, with /0-2 where it moves
ONE += [(f'f/{k}.{m}/{v}', (lambda v, f=f, m=m: f(m, v)), v, fence.C, fence.F) for k, f in enumerate(fence.KINDS) for m in [*range(16), 28] for v in (0, 1)]
ONE += [('m/garden_gate/0', yard.gate, 0, 28, 62), ('m/garden_gate/1', yard.gate, 1, 28, 62), ('m/scarecrow', yard.scare, None, 42, 104), ('m/stone_lantern', yard.lantern, None, 24, 79)] + [(f'm/bamboo_torch/{v}', yard.torch, v, 20, 79) for v in range(3)]
import farm1
ONE += [('m/storage_chest', farm1.chest, None, 26, 47), ('m/simple_sprinkler', farm1.sprink1, None, 26, 50), ('m/good_sprinkler', farm1.sprink2, None, 28, 54), ('m/beehive_box', farm1.hive, None, 30, 70), ('m/mini_shipping_box', farm1.shipbox, None, 25, 47)] + [(f'm/campfire/{v}', farm1.fire, v, 28, 57) for v in range(3)] + [(f'm/bee/{v}', farm1.bee, v, 4, 4) for v in (0, 1)]
import machbag
# the machines: m/ID rests, m/ID/1 and m/ID/2 when it works (the three helpers stir a little all day)
ONE += [(f'm/{k}' + (f'/{v}' if v else ''), f, v, x, y) for k, (f, x, y) in machbag.WORLD.items() for v in range(3)]
ONE += [(f'm/{k}' + (f'/{v}' if v else '') + '*', lambda q: machbag.glow(*q), (k, v), *machbag.WORLD[k][1:]) for k, (_, w) in machbag.GLOW.items() for v in range(3) if v or not w]
ONE += [(f'm/{k}/{v}*', lambda q: machbag.glow(*q), (k, v), x, y) for k, (_, _, x, y) in machbag.EXTRA.items() for v in range(3)]
import station; ONE += [(k, *t) for k, t in station.PICS.items()]
import wild
ONE += [(f'p/{n}', getattr(wild, n), None, x, y) for n, x, y in (('fern1', 42, 60), ('fern3', 28, 34), ('fern4', 30, 44), ('fern5', 25, 36))]
import pond
ONE += [(f'g/{n}', getattr(pond, n), None, x, y) for n, x, y in (('pads0', 20, 20), ('pads1', 25, 24), ('pads2', 18, 18), ('lotus0', 22, 30), ('lotus1', 24, 40), ('lotus2', 24, 27), ('reed0', 25, 69), ('reed1', 17, 63), ('reed2', 21, 51), ('wfern0', 27, 47), ('wfern1', 23, 53))]
import works
import meadow
ONE += [(f'p/{n}', getattr(meadow, n), None, x, y) for n, x, y in (('daisy', 20, 41), ('violet', 21, 33), ('sunny', 22, 43), ('dande', 23, 38), ('clover', 24, 34), ('cloverw', 23, 35), ('cloverp', 21, 43), ('candy', 22, 47), ('coral', 22, 54), ('lilac', 18, 50), ('marig', 22, 44), ('rosy', 25, 43), ('tulipp', 22, 49), ('tulipy', 21, 30), ('thistle', 23, 51), ('palmlet', 30, 46), ('aroid', 30, 52), ('penny', 23, 38), ('fern2', 30, 47), ('spiral', 24, 42))]
import stone
ONE += [(f'p/{n}', getattr(stone, n), None, x, y) for n, x, y in (('boulder1', 39, 47), ('boulder0', 36, 43), ('boulder2', 40, 42), ('basalt', 37, 49), ('goldrock', 37, 48), ('rocka', 22, 28), ('rockb', 22, 31), ('rockc', 22, 25), ('rock1', 18, 20), ('rock2', 18, 18), ('rock3', 17, 14), ('searock0', 27, 29), ('searock1', 24, 38), ('snowrock0', 32, 32), ('snowrock1', 25, 39))]
import timber
ONE += [(f'p/{n}', getattr(timber, n), None, x, y) for n, x, y in (('stumpa', 26, 31), ('stumpb', 26, 37), ('stumpc', 26, 39), ('bigstump', 40, 56), ('ironstump', 40, 56), ('log0', 36, 36), ('log1', 34, 38), ('twiga', 23, 16), ('twigb', 23, 21), ('twigc', 22, 17))]
import street
ONE += [(f'p/{n}', getattr(street, n), None, x, y) for n, x, y in (('crates', 40, 68), ('barrel1', 20, 58), ('barrels', 35, 58), ('pots', 39, 67), ('bales', 42, 56), ('roll', 31, 63), ('cart', 52, 89), ('barrow', 48, 57), ('harvest', 41, 58), ('lamp', 19, 133), ('bench', 46, 59), ('mailbox', 27, 77), ('cart_3', 52, 89), ('bench_3', 46, 59), ('barrow_3', 48, 57), ('pots_3', 39, 67), ('pots1', 36, 87), ('pots1_3', 36, 87), ('lamp_3', 19, 133), ('lampd', 19, 133), ('lampd_3', 19, 133), ('mailbox_3', 27, 77))]
import market, shore
ONE += [(f'p/{n}', getattr(market, n), None, x, y) for n, x, y in (('stallr', 75, 118), ('stallt', 75, 118), ('parasol0', 56, 106), ('parasol1', 56, 106), ('parasol2', 56, 106), ('board', 52, 133), ('well', 52, 138), ('well_3', 52, 138), ('board_3', 52, 133), ('stallt_3', 75, 118))]
ONE += [(f'p/{n}', getattr(shore, n), None, x, y) for n, x, y in (('boatup0', 68, 51), ('boatup1', 68, 51), ('boatup2', 68, 51), ('rowboat', 68, 47), ('nets', 58, 88), ('buoy0', 16, 41), ('buoy1', 16, 41), ('castle', 30, 46), ('crabpot', 22, 65), ('pole', 16, 108), ('pole_3', 16, 108), ('lantern2', 23, 66), ('clothes', 73, 89), ('sellbox', 40, 54), ('fishtable', 62, 116))]
import plaza, rig, fest, bread, lost, home9, tree, woods, orchard
ONE += [(f'p/{n}', getattr(plaza, n), None, x, y) for n, x, y in (('statue', 62, 179), ('statue_3', 62, 179), ('trishaw', 72, 128), ('tidepole', 20, 101), ('tidepole_3', 20, 101), ('bunt', 177, 35), ('boat', 121, 180), ('boat_3', 121, 180))]
ONE += [(f'p/{n}', getattr(rig, n), None, x, y) for n, x, y in (('pen', 95, 119), ('pen_3', 95, 119), ('kelp', 80, 32), ('kelp_3', 80, 32), ('wreck', 95, 93), ('rigtower', 100, 296), ('rigtower_3', 100, 296), ('rigflare', 26, 202), ('rigflare_3', 26, 202), ('rigcrane', 44, 208), ('rigcrane_3', 44, 208), ('rigvalve', 94, 106), ('rigvalve_3', 94, 106), ('drums', 42, 89), ('hose', 33, 61), ('tubestack', 51, 57), ('deckrose', 82, 72))]
ONE += [(f'p/{n}', getattr(fest, m), None, x, y) for n, m, x, y in (('booth', 'prizebooth', 86, 152), ('booth_2', 'prizebooth_2', 86, 152), ('booth_3', 'prizebooth_3', 86, 152), ('icecart', 'icecart', 65, 150), ('longtable', 'longtable', 107, 76), ('tub', 'tub', 50, 74), ('songpots', 'songpots', 62, 69))]
ONE += [(f'p/{n}', getattr(fest, m), None, x, y) for n, m, x, y in (('fbox', 'fbox', 52, 54), ('ball', 'rattan', 14, 26), ('ballot', 'ballot', 70, 94), ('spadepost', 'spadepost', 33, 94), ('mayordesk', 'mayordesk', 72, 96), ('parcel0', 'parcel0', 19, 35), ('parcel1', 'parcel1', 16, 40), ('parcel2', 'parcel2', 22, 32)) + tuple((f'quilt{i}', f'quilt{i}', 50, 30) for i in range(4)) + tuple((f'mat{i}', f'mat{i}', 47, 28) for i in range(3))] + [(f'p/sheet{k}', fest.sheet_, k, 24, 86) for k in ('00', '01', '10', '11', '20', '21', '30', '31')]
ONE += [(f'p/{n}', getattr(bread, m), None, x, y) for n, m, x, y in (('bigoven0', 'oven0', 62, 146), ('bigoven1', 'oven1', 62, 146), ('breadrack', 'breadrack', 55, 114), ('offer', 'offer', 72, 84), ('breadwagon', 'breadwagon', 84, 154))]
ONE += [(f'p/{n}', getattr(lost, m), None, x, y) for n, m, x, y in (('lostdoor', 'lostdoor', 61, 136), ('losttable', 'losttable', 70, 82), ('lostpile0', 'pile0', 54, 60), ('lostpile1', 'pile1', 58, 72), ('lostpile2', 'pile2', 48, 52), ('lostclock', 'lostclock', 42, 146), ('keytree', 'keytree', 82, 170), ('suitcases', 'suitcases', 62, 100), ('sockline', 'sockline', 92, 88), ('bellpost', 'bellpost', 36, 100), ('umbrlamp', 'umbrlamp', 37, 108), ('lightjar', 'lightjar', 28, 66), ('toyboat', 'toyboat', 30, 46), ('ticketboat', 'ferry', 104, 125))]
ONE += [(f'p/{n}', getattr(home9, m), None, x, y) for n, m, x, y in (('stairs9', 'stairs', 84, 149), ('heights', 'heights', 40, 107), ('rocker', 'rocker', 31, 90), ('loft', 'loft', 71, 88), ('plot9', 'plot', 120, 66), ('frame9', 'frame', 122, 177))]
ONE += [(f'p/{n}', getattr(tree, n), None, x, y) for n, x, y in (('raintree', 167, 304), ('raintree_0', 167, 304), ('raintree_2', 167, 304), ('raintree_3', 167, 304))]
ONE += [(f'p/{n}{q}', getattr(woods, n + q), None, x, y) for n, x, y in (('kapok', 78, 192), ('fig', 84, 188), ('breadfruit', 74, 178), ('orchidtree', 76, 192), ('evergreen', 65, 196), ('lianatree', 82, 186)) for q in ('', '_0', '_2', '_3') if (n, q) != ('evergreen', '_2')]
ONE += [(f'p/{n}{q}', getattr(woods, n + q), None, x, y) for n, x, y in (('almond', 82, 182), ('paperbark', 63, 190), ('tamarind', 88, 172), ('willow', 79, 176), ('jacaranda', 84, 180), ('flametree', 90, 166)) for q in ('', '_0', '_2', '_3')]
ONE += [(f'p/{n}{q}', getattr(woods, n + q), None, x, y) for n, x, y in (('fir', 64, 204), ('spruce', 52, 160), ('oldpine', 89, 176), ('mangrove', 84, 168), ('mangrove2', 62, 150), ('mangrove3', 64, 146)) for q in ('', '_3')]
ONE += [(f'p/{n}{q}', getattr(woods, n + q), None, x, y) for n, x, y in (('palm', 110, 188), ('palm2', 74, 200), ('palm3', 88, 192)) for q in ('', '_2', '_3')]
ONE += [(f'p/banana{v}{t}{q}', getattr(woods, f'banana{v}{t}{q}'), None, 68, 168) for v in range(3) for t in 'abc' for q in ('', '_2', '_3')]
ONE += [(f'p/{n}{q}', getattr(orchard, n + q), None, x, y) for n, x, y in (('lime', 66, 133), ('lychee', 76, 131), ('mango', 74, 147), ('coconut', 68, 142), ('starfruit', 66, 149), ('figtree', 70, 141), ('cacao', 64, 145), ('mandarin', 67, 135)) for q in ('', '_0', '_2', '_3', '_f', '_b')]
ONE += [(f'p/young_{n}{s}{"" if a == 1 else f"_{a}"}', (lambda n=n, s=s, a=a: orchard.young(n, s, a)), None, (22, 28, 32, 36, 42)[s], (32, 50, 70, 84, 98)[s]) for n in orchard.HOW for s in range(5) for a in ((1, 2, 3) if n in ('lychee', 'starfruit', 'figtree', 'wild') else (1, 3))]
ONE += [(f'p/flame{k}', rig.flame, k, 20, 47) for k in range(4)] + [(f'p/salmon{k}', rig.salmon, k, 12, 6) for k in range(4)]
import shrub
ONE += [(f'p/{n}', getattr(shrub, n), None, x, y) for n, x, y in (*((q, *dict(bush=(37, 51), busho=(37, 53), bushp=(38, 55), bushv=(39, 55), bushw=(40, 53), bushs=(28, 47), bushb=(46, 76), hedge=(31, 45), planto=(33, 43), plantp=(33, 43), plantw=(33, 49))[q[:-2]]) for q in 'bush_2 bush_3 busho_0 busho_3 bushp_2 bushp_3 bushv_0 bushv_2 bushv_3 bushw_2 bushw_3 bushs_2 bushs_3 bushb_2 bushb_3 hedge_3 planto_3 plantp_2 plantp_3 plantw_3'.split()), ('bush', 37, 51), ('busho', 37, 53), ('bushp', 38, 55), ('bushv', 39, 55), ('bushw', 40, 53), ('bushs', 28, 47), ('bushb', 46, 76), ('hedge', 31, 45), ('planto', 33, 43), ('plantp', 33, 43), ('plantw', 33, 49), ('sapling', 21, 63), ('dead0', 48, 116), ('dead1', 48, 116))]
import frost
ONE += [(f'w/{n}', getattr(frost, n), None, x, y) for n, x, y in (('heap0', 16, 15), ('heap1', 22, 20), ('heap2', 31, 33), ('heap3', 42, 39), ('heap4', 54, 53), ('heap5', 60, 29), ('heap6', 36, 18), ('leaf0', 26, 17), ('leaf1', 35, 25), ('leaf2', 47, 35), ('dry0', 11, 15), ('dry1', 15, 21), ('dry2', 14, 27), ('weed3', 19, 28), ('weed0', 24, 36), ('berry0', 17, 29), ('berry1', 25, 31), ('weed1', 24, 40), ('weed2', 27, 48), ('hole', 23, 18))]
ONE += [(f'm/rail/{k}', works.rail, k, 23, 48) for k in range(5)] + [(f'p/post{k}', works.post, k, 20, 66) for k in range(3)]
SIX = [('sheep', sheep.draw, None, 58.7, 68.5), ('goat', goat.draw, None, 49.6, 68.2), ('donkey', donkey.draw, None, 58.3, 74.5), ('cow', cow.draw, None, 57, 72), ('hen', hen.draw, hen.WHITE, 29, 47), ('hen2', hen.draw, hen.RUSSET, 29, 47), ('duck', duck.draw, None, 29, 44), ('rabbit', rabbit.draw, None, 27, 45.5), ('quail', quail.draw, None, 20, 35), ('buff', buffalo.draw, None, 60, 89.5),
       ('monkey', monkey.draw, None, 47, 61.5), ('peafowl', peafowl.draw, None, 75, 67), ('silkworm', silkworm.draw, None, 29, 28), ('cat', cat.draw, cat.ORANGE, 33, 47.5), ('blackcat', cat.draw, cat.SOOT, 33, 47.5), ('greycat', cat.draw, cat.SMOKE, 33, 47.5), ('catsit', cat.sit, None, 23, 50), ('catnap', cat.nap, None, 24, 30.5), ('dog', dog.draw, dog.GOLD, 50, 63.5), ('spotdog', dog.draw, dog.SPOT, 50, 63.5)]
# on planks and steel no grass grows: the same things with a clean foot, NAMEb
import stone
def clean(m, v):
    def f():
        stone.BARE[0] = 1
        try: return m() if v is None else m(v)
        finally: stone.BARE[0] = 0
    return f
DECK = 'lamp lampd crates harvest bench barrel1 barrels nets lantern2 board'.split(); ONE += [(f'p/{n}b{k[2 + len(n):]}', clean(getattr(m, 'draw', m), v), None, x, y) for k, m, v, x, y in ONE for n in DECK if k in (f'p/{n}', f'p/{n}_2', f'p/{n}_3', f'p/{n}_0')]
def work(j):
    kind, i, n = j
    if kind == 1: k, m, v, ax, ay = ONE[i]; m = getattr(m, 'draw', m); return np.array((m() if v is None else m(v)).image())
    name, f, c, ax, ay = SIX[i]; return np.array((f(n) if c is None else f(n, c)).image())
def cut(I, ax, ay):  # all poses in one frame, cut to what the largest one needs
    ys, xs = np.nonzero(np.any([i[..., 3] for i in I], 0)); x0, y0, x1, y1 = int(xs.min()) & ~1, int(ys.min()) & ~1, int(xs.max()) + 1, int(ys.max()) + 1; return [(i[y0:y1, x0:x1], round(ax - x0, 1), round((y1 if ay is None else ay) - y0, 1)) for i in I]
from multiprocessing import get_context
J = [(1, i, 0) for i in range(len(ONE))] + [(6, i, n) for i in range(len(SIX)) for n in range(6)]
with get_context('fork').Pool(max(1, min(4, os.cpu_count() or 1))) as pool: R = pool.map(work, J, 2)
for i, (k, m, v, ax, ay) in enumerate(ONE): P[k] = cut([R[i]], R[i].shape[1] / 2 if ax is None else ax, ay)[0]
for i, (name, f, c, ax, ay) in enumerate(SIX):
    z = getattr(f, 'z', 1)  # how large it is drawn
    for n, q in enumerate(cut(R[len(ONE) + i * 6:len(ONE) + i * 6 + 6], ax * z, ay * z)): P[f'a/{name}/{n}'] = q
for k, f in table.ALL.items(): P['i/' + k] = np.array(f()), 13, 26
# the harvest, the seeds and the young trees in the bag
import harvest, packets, pantry, stuff, kit, arms, larder, gifts, dishes, feast, catch, small, relics, wear, made, machbag, furnbag
for mod in (harvest, packets, pantry, stuff, kit, arms, larder, gifts, dishes, feast, catch, small, relics, wear, made, machbag, furnbag):
    for k, f in mod.ALL.items(): P['i/' + k] = np.array(harvest.bag(f)()), 13, 26
import bigfish
for k, f in bigfish.ALL.items(): P[f'i/{k}_l'] = np.array(f()), 26, 26  # the catch card
# what you find outside: f/NAME how it grows or lies there, i/NAME how it looks in the bag
import finds
for k in finds.SHORE_ + finds.WOODS_ + finds.HILLS_:
    a = np.array(getattr(finds, k)().image()); ys, xs = np.nonzero(a[..., 3]); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; P['f/' + k] = a, a.shape[1] / 2, a.shape[0]; P['i/' + k] = np.array(getattr(finds, k + '_b')().image()), 13, 26
# what shines at night: the lit parts alone (key with a star) and the places where light falls from
LAMPS = {}
import glow
for mod in (plaza, rig, fest, glow):
    at_ = {k: (ax, ay) for k, m, v, ax, ay in ONE}
    for n, (f, L) in mod.NIGHT.items(): P[f'p/{n}*'] = cut([np.array(f().image())], *at_['p/' + n])[0]; LAMPS['p/' + n] = L
# the houses: every one in summer, in autumn and under snow, and what shines in them
import homes
HJ = homes.JOBS; SMOKE = {}; HL = {}
with get_context('fork').Pool(max(1, min(4, os.cpu_count() or 1))) as pool: HR = pool.map(homes.work, range(len(HJ)), 2)
for (k, f, ax, ay), (a, L) in zip(HJ, HR):
    P[k] = cut([a], ax, ay)[0]
    if k[2:].replace('!3', '') in homes.H: l, s = homes.places(k, L); HL.update({q + y: v for q, v in l.items() for y in ('', '_2', '_3')}); SMOKE.update({q + y: v for q, v in s.items() for y in ('', '_2', '_3')})
LAMPS.update(HL)
# the sheets, rows by height: hand for everything, handb for the houses, handw for the houses in autumn and winter
d = json.load(open(OUT + 'map.json')); size = []
def sheet(name, K, W, part=0):  # not higher than 4000 dots, because old phones cannot hold more in one piece: what is left goes into the next one
    x = y = row = 0; at = {}; rest = []; first = name; name = name + str(part or '')
    for k in sorted(K, key=lambda k: -P[k][0].shape[0]):
        h, w = P[k][0].shape[:2]
        if x + w > W: x = 0; y += row + 1; row = 0
        if rest or y + h > 4000: rest.append(k); continue
        at[k] = x, y; row = max(row, h); x += w + 1
    S = np.zeros((y + row, W, 4), np.uint8)
    for k, (x, y) in at.items(): a = P[k][0]; S[y:y + a.shape[0], x:x + a.shape[1]] = a
    S[S[..., 3] == 0] = 0; Image.fromarray(S, 'RGBA').save(OUT + name + '.png', optimize=True); size.append((name, len(K), S.shape[:2], os.path.getsize(OUT + name + '.png')))
    if name not in d['a']: d['a'].append(name)
    n = d['a'].index(name)
    for k, (x, y) in at.items(): a, ax, ay = P[k]; d['m'][k] = [n, x, y, a.shape[1], a.shape[0], ax, ay]
    if rest: sheet(first, rest, W, part + 1)
for k in [k for k in d['m'] if k.startswith('i/') and k.endswith('_s')]: del d['m'][k]  # the older small fish
B = [k for k in P if k.startswith('b/')]; sheet('hand', [k for k in P if k not in set(B)], 1000); sheet('handb', [k for k in B if '_' not in k and '!' not in k], 1500); sheet('handw', [k for k in B if '_' in k and '!' not in k], 1500); sheet('hands', [k for k in B if '!' in k and '_' not in k], 1500); sheet('handz', [k for k in B if '!' in k and '_' in k], 1500)
for k in [k for k in d['m'] if k.endswith('*') and k not in P and k[:-1] in P]: del d['m'][k]; d['lamp'].pop(k[:-1], None)  # a light of an older picture would hang in the air beside the new one
for k in [k for k in d['m'] if k.startswith('b/') and '!' in k and k not in P]: del d['m'][k]; d['lamp'].pop(k.rstrip('*'), None)
for k in homes.H: d['smoke'].pop('b/' + k, None); d['lamp'].pop('b/' + k, None); d['m'][f'b/{k}_2*'] = d['m'][f'b/{k}*']
d['lamp'].update(LAMPS); d['smoke'].update(SMOKE)
used = sorted({v[0] for v in d['m'].values()}); d['a'] = [d['a'][i] for i in used]; d['m'] = {k: [used.index(v[0])] + v[1:] for k, v in d['m'].items()}  # a sheet that nobody needs any more stays out of the game
json.dump(d, open(OUT + 'map.json', 'w'), separators=(',', ':'))
print(len(P), 'pictures', size)
