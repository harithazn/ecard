# Every house of the game: who drew it, where its left wall and its foot are, and where smoke comes out. NAME: (drawing, left wall x, foot y, [chimneys], more light [x, y, 0, r])
# The lamps come from the drawing itself (house.lantern). b/NAME in spring and summer, b/NAME_2 in autumn, b/NAME_3 in winter; with a star only what shines after dark
import house, farmhouses, village, village2, village3, village4, waterside, wildhouses as wild_, barns, ruins
H = {
    'home': (farmhouses.home, 44, 300, [(249, -240)]), 'store': (village.store, 50, 306, [(262, -284)]), 'carpenter': (village.carpenter, 40, 306, [], [88, -60, 0, 110]), 'clinic': (village.clinic, 40, 306, [(172, -246)]), 'hall': (village.hall, 44, 380, [], [144, -70, 0, 120]),
    'museum': (village.museum, 54, 362, []), 'smith': (village.smith, 48, 292, [(66, -236)], [72, -70, 0, 130]), 'cafe': (village2.cafe, 72, 292, [(234, -262)], [214, -76, 0, 130]), 'bakery': (village2.bakery, 44, 344, [(240, -278)], [60, -70, 0, 110]),
    'dewi': (village3.dewi, 44, 290, []), 'home1': (village3.home1, 42, 286, [(149, -262)]), 'home2': (village3.home2, 42, 318, [(262, -222)], [216, -60, 0, 100]), 'home3': (village3.home3, 40, 290, [(153, -262)], [200, -70, 0, 100]),
    'home4': (village4.home4, 50, 282, []), 'home5': (village4.home5, 42, 276, [(241, -250)]), 'home6': (village4.home6, 44, 300, [(252, -254)], [80, -80, 0, 90]), 'home7': (village4.home7, 46, 288, [(245, -262)]),
    'fishshop': (waterside.fishshop, 46, 262, []), 'boathouse': (waterside.boathouse, 42, 290, [(189, -272)]), 'rigmess': (waterside.rigmess, 40, 306, []),
    'container': (wild_.container, 28, 236, [(190, -220)]), 'glass': (wild_.glasshouse, 42, 262, [], [60, -80, 0, 110], [230, -80, 0, 110]), 'hut': (wild_.hut, 38, 302, [(112, -290)], [112, -60, 0, 90]), 'oldhouse': (wild_.oldhouse, 42, 332, [(218, -262)]), 'home9': (wild_.home9_, 40, 292, [(245, -276)]), 'cabin': (wild_.cabin, 34, 242, [(246, -244)]),
    'barn': (barns.barn, 48, 344, []), 'coop': (barns.coop, 36, 276, []), 'silo': (barns.silo, 34, 302, []), 'mill': (barns.mill, 42, 392, []), 'shed': (barns.shed, 38, 262, [(132, -236)]), 'pickle': (barns.pickle, 42, 272, []), 'dairy': (barns.dairy, 36, 294, []), 'smoke': (barns.smoke, 40, 282, [(62, -250)], [140, -60, 0, 70]),
}
# the walls and the door of each house, for its poles and for what lies in front of it: (width, door from the left wall, how high the poles go)
WALL = {n: (288, d, t) for n, d, t in (('home', 176, 150), ('store', 144, 184), ('carpenter', 88, 160), ('clinic', 112, 150), ('hall', 144, 170), ('museum', 144, 180), ('smith', 176, 150), ('cafe', 112, 150), ('bakery', 144, 190), ('dewi', 144, 150), ('home1', 144, 150), ('home2', 48, 150), ('home3', 80, 150), ('home4', 144, 130), ('home5', 144, 130), ('home6', 208, 150), ('home7', 144, 134), ('fishshop', 176, 130), ('cabin', 144, 130), ('glass', 144, 130))}
WALL.update(boathouse=(320, 176, 150), container=(320, 240, 120), barn=(256, 128, 170), coop=(192, 112, 140), silo=(128, 64, 150), mill=(128, 64, 190), shed=(160, 64, 130), pickle=(160, 80, 130), dairy=(160, 80, 130), smoke=(160, 62, 140))
def stand(n, s, f=None): w, d, t = WALL[n]; g, ax, y = H[n][:3]; return house.state(f or g, s, ax, ax + w, y, ax + d, y - t, sum(map(ord, n)) % 50)  # the same house: 1 broken, 2 half repaired, 3 whole with poles in front
def wood(n): w, d, t = WALL[n]; g, ax, y = H[n][:3]; return ruins.frame(g, ax, ax + w, y, ax + d)
OLD = {'barn': (ruins.ruin_barn, 48, 344), 'coop': (ruins.ruin_coop, 36, 276), 'shed': (ruins.ruin_shed, 38, 262), 'silo': (ruins.ruin_silo, 34, 172)}  # what stood on the farm before
WARM = {'fishshop'}  # no snow falls on the beach
def jobs():  # (key, drawing, foot)
    L = []
    for n, (f, ax, y, *_) in H.items():
        L += [(f'b/{n}', f, ax, y), (f'b/{n}*', house.night(f), ax, y)]
        if n not in WARM: L += [(f'b/{n}_2', house.year(f, 2), ax, y), (f'b/{n}_3', house.year(f, 3), ax, y), (f'b/{n}_3*', house.year(house.night(f), 3), ax, y)]
    return L + [(f'b/site{w}', (lambda w=w: barns.plot(w)), 30, 160) for w in (4, 5, 6, 8)] + [(f'p/sail{n}' + ('_3' if t == 3 else ''), (lambda n=n, t=t: barns.sail(n, t)), 108, 108) for n in range(18) for t in (1, 3)]
VILLAGE = 'hall museum carpenter store home2 bakery home6 clinic boathouse smith cafe home3 dewi home1 home7 home5 home4 fishshop'.split(); FARM = 'barn coop silo mill shed pickle dairy smoke'.split()
def states():  # NAME!0 broken, NAME!1 half repaired. On the farm: !0 what is left of the old one, !1 only wood, !2 half a roof, !3 finished, but with poles in front because it grows
    L = []; two_ = lambda k, f, ax, y, snow=1: L.extend([(k, f, ax, y)] + ([(k + '_3', house.year(f, 3), ax, y)] if snow else []))
    for n in VILLAGE: [two_(f'b/{n}!{s}', stand(n, s + 1), *H[n][1:3], n not in WARM) for s in (0, 1)]
    for n, (f, ax, y) in OLD.items(): two_(f'b/{n}!0', f, ax, y)
    for n in FARM: two_(f'b/{n}!1', wood(n), *H[n][1:3], 0); two_(f'b/{n}!2', stand(n, 2), *H[n][1:3])
    for n in FARM + ['home', 'cabin', 'container']: two_(f'b/{n}!3', stand(n, 3), *H[n][1:3]); L.append((f'b/{n}!3*', house.night(stand(n, 3)), *H[n][1:3]))
    two_('b/glass!0', stand('glass', 1), *H['glass'][1:3]); return L
JOBS = jobs() + states()
def work(i):  # the picture, and where its lamps hang, counted from the left wall and the foot
    import numpy as np; k, f, ax, y = JOBS[i]; e = f(); return np.array(e.image()), [[round(a - ax), round(b - y), 0, 0] for a, b in e.__dict__.get('lamps', [])]
def places(k, L):  # lamps and smoke of one picture, for every time of the year
    n = k[2:].replace('!3', ''); return ({k: L + [list(q) for q in H[n][4:]]} if L or H[n][4:] else {}), ({k: [list(q) for q in H[n][3]]} if H[n][3] else {})
