# Everything that has been drawn: file, function, its name, where it comes from, what it is, frames in one round
import importlib, sys, os; H = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, p) for p in (H, H + '/rides')]
A = []
def add(mod, rows, kind='ride', frames=12):
    for r in rows: A.append(dict(mod=mod, fn=r[0], name=r[1], place=r[2], kind=r[3] if len(r) > 3 else kind, frames=r[4] if len(r) > 4 else frames))
add('classics', [('carousel', 'The Gallopers', 'England'), ('ferris', 'Great Wheel', 'United States')])
add('europe', [('viking', 'Longship', 'Norway'), ('helter', 'Helter Skelter', 'England'), ('chairswing', 'Mountain Swing', 'Austria'), ('teacups', 'Blue Tile Cups', 'Portugal'), ('matryoshka', 'Nesting Dolls', 'Russia'), ('windmill', 'Windmill Wheel', 'Netherlands'), ('geyser', 'Geyser Tower', 'Iceland'), ('icehill', 'Ice Hill', 'Russia')])
add('asia', [('dragoncoaster', 'Dragon and Pearl', 'China'), ('koinobori', 'Flying Carp', 'Japan'), ('wau', 'Moon Kites', 'Malaysia'), ('gasing', 'Giant Tops', 'Malaysia'), ('handwheel', 'Wheel Without Engine', 'Myanmar'), ('bamboo_swing', 'Bamboo Swing', 'Nepal'), ('rocket', 'Rain Rockets', 'Thailand, Laos'), ('basketboats', 'Basket Boats', 'Vietnam'), ('skylantern', 'Wish Lanterns', 'Taiwan'), ('buntower', 'Bun Tower', 'Hong Kong'), ('seesaw', 'Jumping Board', 'Korea'), ('jeepney', 'Flying Jeepneys', 'Philippines'), ('autorick', 'Rickshaw Dance', 'India')])
def fn(a): return getattr(importlib.import_module(a['mod']), a['fn'])
def pick(names): D = {a['fn']: a for a in A}; return [D[n] for n in names]
