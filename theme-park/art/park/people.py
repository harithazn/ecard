# The guests and the staff. Drawn from nothing for this park: a round head, a small body, clothes from everywhere.
# One sheet a person: rows look down, left, right, up; columns are four steps of the walk, then standing, then cheering.
from fair import *
CW, CH = 36, 54
def P(skin, hair, style, top, low, shirt, pants, hat=RED, kind='grown', beard=False, extra=(), shoe=BROWN, name='', sash=None): return dict(skin=SKINS[skin], hair=HAIRS[hair], style=style, shirt=shirt, pants=pants, hat=hat, top=top, low=low, kind=kind, beard=beard, extra=extra, shoe=shoe, name=name, sash=sash)
def side_head(e, x, y, p):  # looks to the right; x is its middle, y the chin
    K, H, T = p['skin'], p['hair'], p['hat']; st = p['style']; x = int(round(x)) - 5; y = int(round(y)) - 11; c = dict(s=K[4], S=K[3], w='fffdf4', k='1c1424', p='f08c7c' if K is not SKINS[3] else K[3], m='8c2c34', h=H[3], H=H[4], d=H[2], t=T[4], T=T[3], u=T[5], v=T[2]); L = H.line
    if st == 'long': e.rows(x - 2, y + 2, ['.hhhhhhh'] + ['hhhhhhhh'] * 4 + ['hhhhhhh.', 'hhhhhh..', 'hhhhh...', 'hhhdd...', 'hhdd....', '.dd.....'], c, L)
    if st == 'tails': e.rows(x - 5, y + 3, ['.hhh.', 'hHhhd', 'hhhhd', 'hhhd.', '.hd..'], c, L)
    if st == 'bun': e.ball(x, y + 1, 3.4, 3, H, .5, spec=0)
    if st == 'afro': e.ball(x + 4, y + 3.5, 8.5, 7.5, H, .42, tex=grain(.5), spec=0)
    e.rows(x, y + 3, ['..sssssss..', '.sssssssss.', '.sssssssss.', '.sssswkswk.', '.sssskksskS', '.Sssspssss.', '..Sssssmm..', '...SSSS....'], c, T.line if st == 'scarf' else L)
    if st == 'scarf': e.rows(x - 2, y - 1, ['....ttttt....', '..tuuttttT...', '.tuuttttttT..', '.ttttttttttT.', 'tttttttt.....', 'ttttttt......', 'tttttt.......', 'tttttt.......', 'tttttt.......', 'tttttttt.....', 'ttttttttttT..', '.ttttttttTT..', '..tttttttTv..'], c, None); e.rows(x - 2, y - 1, ['....ttttt....', '..tuuttttT...'], c, T.line)
    if st in ('short', 'long', 'bun', 'tails', 'curl'): e.rows(x - 1, y, ['....hhhhh...', '..hHHHhhhh..', '.hHHhhhhhhd.'], c, L); e.rows(x - 1, y, ['....hhhhh...', '..hHHHhhhh..', '.hHHhhhhhhd.', '.hHhhhhhhhd.', '.hhhhhhhh.d.', '.hhhhhh.....', '.dhhhh......', '.ddhh.......'], c, None)
    if st == 'curl': e.dots([(x + a, y + b) for a, b in ((1, 2), (3, 1), (5, 2), (7, 1), (1, 5), (3, 4), (0, 6))], H[5])
    if st == 'afro': e.rows(x, y + 3, ['..hh.sssss.'], c)
    if st == 'cap': e.rows(x - 1, y, ['...tttttt.....', '..tuutttTT....', '.tuuttttTTT...', '.tttttttTTT...', '.tttttttvvvvvv'], c, T.line)
    if st == 'straw': e.rows(x - 3, y - 1, ['.....ttttttt.....', '....tuutttTTv....', '....tutttTTTv....', '....vvvvvvvvv....', 'uuuutttttttTTTTvv', '.ttttttttTTTTvvv.'], dict(t=PINE[4], u=PINE[5], T=PINE[3], v=T[3]), PINE.line)
    if st == 'bald': e.dots([(x + 3, y + 3), (x + 4, y + 3)], K[5])
    if p['beard']: e.rows(x, y + 8, ['...hhhh..h.', '...hhhhhhh.', '....hhhhh..', '.....hhd...'], c)
def hatwork(e, x, y, p, d):  # what sits on top of the head; x middle, y chin
    for k in p['extra']:
        if k == 'turban': R = p['hat']; e.ball(x, y - 11, 8, 5.4, R, .56, spec=0, tex=lambda u, v: -.22 * (((u * .5 + v) % 4) < 1)); e.ball(x, y - 15, 5, 3, R, .6, spec=0) if 1 else None; e.dots([(x, y - 11)], GOLD[5]) if d != 'up' else None
        if k == 'keffiyeh': e.rows(x - 7, y - 13, ['...wwwwwww...', '..wwwwwwwwW..', '.kkkkkkkkkkk.', '.wwwwwwwwwwW.', '.wwwwwwwwwwW.'] if d == 'up' else ['...wwwwwww...', '..wwwwwwwwW..', '.kkkkkkkkkkk.', '.ww.......WW.', '.ww.......WW.', '.ww.......WW.', '.ww.......WW.', '.www.....WWW.', '..ww.....WW..'], dict(w=WHITE[5], W=WHITE[3], k=DARK[1]), WHITE.line)
        if k == 'cone': e.poly([(x - 11, y - 8), (x, y - 17), (x + 11, y - 8)], PINE, .62, tex=lambda u, v: -.12 * ((v % 3) < 1))
        if k == 'fez': e.poly([(x - 5, y - 9), (x - 4, y - 16), (x + 4, y - 16), (x + 5, y - 9)], RED, .5); e.line([(x, y - 16), (x + 6, y - 13)], GOLD[4])
        if k == 'chef': e.ball(x, y - 15, 7, 5, WHITE, .7, spec=0); e.box(x - 5, y - 13, x + 5, y - 9, WHITE, .66)
        if k == 'crown': e.poly([(x - 6, y - 9), (x - 7, y - 15), (x - 3, y - 12), (x, y - 16), (x + 3, y - 12), (x + 7, y - 15), (x + 6, y - 9)], GOLD, .64)
        if k == 'flower': [e.ball(x + a, y + b, 1.8, 1.8, R, .64, spec=0) for a, b, R in ((-6, -10, PINK), (-3, -12, YEL), (0, -13, RED), (3, -12, WHITE), (6, -10, VIOLET))]
        if k == 'feather': e.tube([(x + 4, y - 11), (x + 7, y - 19)], lambda u: 1.8 - u, RED, .6)
        if k == 'ears': [(e.poly([(x + s * 9, y - 7), (x + s * 8, y - 17), (x + s * 1.5, y - 11)], PINK, .6), e.dots([(x + s * 7, y - 12), (x + s * 6, y - 11)], PINK[5])) for s in (-1, 1)]
        if k == 'glasses' and d == 'down': e.rows(x - 5, y - 6, ['kkkkkkkkkkk', 'kbbbk.kbbbk', '.kkk...kkk.'], dict(k=DARK[1], b=SKY[3]))
        if k == 'furhat': e.ball(x, y - 11, 8.6, 5, BROWN, .5, tex=grain(.5), spec=0)
def guest(p, d='down', k=0, act='walk'):
    e = Fair(CW, CH); kid = p['kind'] == 'kid'; old = p['kind'] == 'old'; f = CH - 3; x = CW / 2; L = {'kid': 6, 'old': 8}.get(p['kind'], 10); Th = {'kid': 8, 'old': 10}.get(p['kind'], 11); w = 4.6 if kid else 5.4; st = [0, 1, 0, -1][k % 4] if act == 'walk' else 0; bob = [0, 1, 0, 1][k % 4] if act == 'walk' else (2 * (k % 2) if act == 'cheer' else 0); S, B, K, Sh = p['shirt'], p['pants'], p['skin'], p['shoe']; fl = d == 'left'; sd = d in ('left', 'right'); hipy = f - L - (bob if act != 'cheer' else bob); sy = hipy - Th; R_ = p['low']
    jump = bob if act == 'cheer' else 0
    def leg(lx, lift, fwd, l):
        bare = R_ in ('shorts', 'skirt', 'kilt'); C = K if bare else B
        if sd: e.tube([(lx, hipy), (lx + fwd * .5, hipy + L * .5), (lx + fwd, f - 2 - lift - jump)], 1.9 if not kid else 1.7, C, l); e.ball(lx + fwd + 1, f - 1 - lift - jump, 2.8, 1.6, Sh, .5, spec=0)
        else: e.box(lx - 1.6, hipy, lx + 2, f - 2 - lift - jump, C, l, edge=.08); e.ball(lx + .2, f - 1 - lift - jump, 2.5, 1.7, Sh, .5, spec=0)
    def arm(ax, sw, l, up=False):
        sleeve = S if p['top'] != 'bare' else K
        if up: e.beam(ax, sy + 2, ax + np.sign(ax - x) * 2, sy - 8, 3, sleeve, l); e.ball(ax + np.sign(ax - x) * 2, sy - 9, 1.8, 1.8, K, .6, spec=0); return
        if sd: e.tube([(ax, sy + 2), (ax + sw * .4, sy + Th * .5), (ax + sw, sy + Th - 1)], 1.7, sleeve, l); e.ball(ax + sw, sy + Th, 1.7, 1.7, K, .6, spec=0)
        else: e.box(ax - 1.5, sy + 2, ax + 1.5, sy + Th - 2 - sw, sleeve, l, edge=.08); e.box(ax - 1.5, sy + Th - 2 - sw, ax + 1.5, sy + Th + .6 - sw, K, .6, edge=0)
    if sd:
        arm(x, -st * 4, .42, act == 'cheer'); leg(x, 0 if st >= 0 else 1, -st * 4, .42); leg(x, 0 if st <= 0 else 1, st * 4, .56); bw = w - .8
    else: leg(x - 2.7, 2 if st > 0 else 0, 0, .56); leg(x + 2.3, 2 if st < 0 else 0, 0, .48); bw = w
    if not sd and act != 'cheer': arm(x - bw - 1.4, st * 1.4, .58); arm(x + bw + 1.4, -st * 1.4, .46)
    if 'cape' in p['extra']: e.poly([(x - bw - 1, sy + 1), (x + bw + 1, sy + 1), (x + bw + 4, hipy + 4), (x - bw - 4, hipy + 4)], p['sash'] or RED, .44)
    pat = {'stripes': lambda u, v: .0 * u, 'dots': lambda u, v: .3 * (((u % 4) < 1.4) & ((v % 4) < 1.4)), 'check': lambda u, v: -.2 * (((u % 4) < 1) | ((v % 4) < 1)), 'folk': lambda u, v: .3 * ((np.abs((u % 6) - 3) + np.abs((v % 6) - 3)) < 1.8)}.get(p['top'])
    if R_ in ('skirt', 'kilt', 'robe', 'dress', 'puff'):
        ln = {'skirt': L * .62, 'kilt': L * .6, 'robe': L - 1, 'dress': L - 1.5, 'puff': L - 1}[R_]; fw = {'skirt': 2.6, 'kilt': 1.6, 'robe': 1.2, 'dress': 2.4, 'puff': 5}[R_]; C = B if R_ != 'robe' else S; top_y = hipy - (1 if R_ != 'puff' else 5); sw = st * .8; e.poly([(x - bw, top_y), (x + bw, top_y), (x + bw + fw + sw, hipy + ln - jump), (x - bw - fw + sw, hipy + ln - jump)], C, .54, tex=(lambda u, v: -.2 * (((u % 4) < 1) | ((v % 4) < 1))) if R_ == 'kilt' else (lambda u, v: -.12 * ((u % 4) < 1)))
        if p['low'] in ('robe', 'dress', 'puff') and p['sash']: e.line([(x - bw - fw + sw + 1, hipy + ln - 2 - jump), (x + bw + fw + sw - 2, hipy + ln - 2 - jump)], p['sash'][4], 1)
    e.poly([(x - bw + .6, sy), (x + bw - .6, sy), (x + bw, sy + 3), (x + bw - .6, hipy), (x - bw + .6, hipy), (x - bw, sy + 3)], S if p['top'] != 'bare' else K, .58, tex=pat)
    if p['top'] == 'stripes': [e.line([(x - bw + 1.2, sy + q), (x + bw - 1.6, sy + q)], WHITE[5] if S is not WHITE else RED[3]) for q in range(3, int(Th), 4)]
    if p['top'] == 'vest': [e.poly([(x + s * bw, sy + 1), (x + s * bw, hipy), (x + s * 1.6, hipy), (x + s * 2.4, sy + 1)], p['sash'] or BROWN, .5, edge=.05) for s in (-1, 1)] if d == 'down' else e.poly([(x - bw, sy + 1), (x + bw, sy + 1), (x + bw - .5, hipy), (x - bw + .5, hipy)], p['sash'] or BROWN, .5)
    elif p['top'] == 'apron' and d != 'up': e.poly([(x - 3.4, sy + 3), (x + 3.4, sy + 3), (x + 4.4, hipy + 4), (x - 4.4, hipy + 4)], p['sash'] or WHITE, .66)
    elif p['top'] == 'sari': e.poly([(x - bw, sy), (x - bw + 4, sy), (x + bw, hipy - 2), (x + bw, hipy + 2), (x - bw + 1, sy + 5)], p['sash'] or GOLD, .6, edge=.04)
    elif p['top'] == 'poncho': e.poly([(x - 3, sy), (x + 3, sy), (x + bw + 3.4, hipy - 1), (x, hipy + 3), (x - bw - 3.4, hipy - 1)], S, .58, tex=lambda u, v: .26 * ((v % 5) < 1.3) - .2 * (((v + 2) % 5) < 1.2))
    elif p['sash'] and R_ not in ('robe', 'dress', 'puff'): e.box(x - bw + .4, hipy - 2, x + bw - .4, hipy, p['sash'], .6, line=0, edge=0)
    elif p['sash']: e.box(x - bw + .4, hipy - 4, x + bw - .4, hipy - 1.5, p['sash'], .6, line=0, edge=0)
    if p['top'] == 'tie' and d == 'down': e.line([(x - .5, sy + 1), (x - .5, sy + 7)], (p['sash'] or RED)[3], 1); e.dots([(x - 1.5, sy), (x + .5, sy)], WHITE[6])
    if 'bag' in p['extra']: e.line([(x - bw + 1, sy), (x + bw - 1, hipy - 2)], BROWN[2]); e.box(x + bw - 2, hipy - 3, x + bw + 3, hipy + 2, BROWN, .56) if d != 'up' else None
    if 'pack' in p['extra'] and d != 'down': e.box(x - 4 - (3 if sd else 0), sy + 1, x + (4 if not sd else -2), hipy - 1, p['sash'] or ORANGE, .56)
    if 'lei' in p['extra'] and d != 'up': [e.ball(x + 4 * np.sin(q), sy + 1 + 4 * np.cos(q), 1.4, 1.4, [PINK, YEL, WHITE][j % 3], .64, line=0, spec=0) for j, q in enumerate(np.linspace(-1.5, 1.5, 7))]
    if 'beads' in p['extra'] and d != 'up': [e.ball(x + 4 * np.sin(q), sy + .5 + 2.4 * np.cos(q), 1.2, 1.2, [RED, BLUE, WHITE, ORANGE][j % 4], .6, line=0, spec=0) for j, q in enumerate(np.linspace(-1.5, 1.5, 7))]
    if sd: arm(x, st * 4, .58, act == 'cheer')
    elif act == 'cheer': arm(x - bw - .6, 0, .58, True); arm(x + bw + .6, 0, .48, True)
    hx, hy = x + (1 if sd else 0) + (.5 if old and sd else 0), sy + (1 if not kid else 1)
    (side_head(e, hx, hy, p) if sd else head(e, hx, hy, p, back=d == 'up')); hatwork(e, hx, hy, p, 'side' if sd else d)
    for q in p['extra']:
        hx2 = x + (bw + 3 if not sd else 4); hy2 = sy + Th - 2
        if act == 'cheer': continue
        if q == 'balloon': s = np.sin(k * PI / 2); e.line([(hx2, hy2), (hx2 + 2 + s, hy2 - 16)], WHITE[4]); e.ball(hx2 + 2 + s, hy2 - 21, 5, 6, p['hat'], .58)
        if q == 'floss': e.line([(hx2, hy2), (hx2, hy2 - 6)], WHITE[5]); e.ball(hx2, hy2 - 9, 4.4, 4.4, PINK, .62, tex=grain(.3))
        if q == 'cone_ice': e.poly([(hx2 - 2, hy2 - 3), (hx2 + 2, hy2 - 3), (hx2, hy2 + 2)], ORANGE, .56); e.ball(hx2, hy2 - 5, 2.6, 2.4, CREAM, .64)
        if q == 'stick': e.beam(hx2, hy2, hx2 + 1, f - 1, 1.6, OAK, .6)
        if q == 'broom': e.beam(hx2, hy2 - 9, hx2 + 2, f - 5, 1.4, PINE, .6); e.poly([(hx2, f - 6), (hx2 + 4, f - 6), (hx2 + 6, f), (hx2 - 2, f)], YEL, .5)
        if q == 'wrench': e.beam(hx2, hy2 + 1, hx2, hy2 - 7, 1.8, STEEL, .7); e.ball(hx2, hy2 - 8, 2.4, 2.2, STEEL, .7, spec=0)
        if q == 'torch_': e.beam(hx2, hy2 + 3, hx2, hy2 - 3, 2, DARK, .5); e.dots([(hx2, hy2 - 4)], YEL[5])
        if q == 'drum' and d != 'up': e.lathe(x + (3 if sd else 0), hipy + 1, [(6, 0), (6, 6)], RED, .3, 8, 0, .56, cap=CREAM)
    if fl: e.c, e.a = e.c[:, ::-1].copy(), e.a[:, ::-1].copy()
    return e
FOLK = [  # skin, hair, style, top, low, shirt, trousers ...
    P(0, 1, 'short', 'stripes', 'trousers', BLUE, STEEL, name='Tourist', extra=('bag',)), P(1, 0, 'long', 'plain', 'skirt', YEL, BLUE, name='Summer girl'), P(2, 0, 'bald', 'plain', 'trousers', TEAL, BROWN, beard=True, name='Father'), P(3, 0, 'afro', 'folk', 'trousers', ORANGE, DARK, name='Dashiki'), P(1, 0, 'scarf', 'plain', 'robe', ROSE, ROSE, hat=TEAL, sash=GOLD, name='Headscarf'),
    P(2, 0, 'bun', 'sari', 'dress', PINK, VIOLET, sash=GOLD, name='Sari'), P(0, 3, 'short', 'vest', 'kilt', WHITE, RED, sash=DARK, name='Kilt', beard=True), P(0, 0, 'bun', 'plain', 'robe', SKY, SKY, sash=RED, extra=('flower',), name='Kimono'), P(0, 0, 'tails', 'plain', 'puff', YEL, RED, sash=GOLD, name='Hanbok'), P(1, 0, 'short', 'poncho', 'trousers', RED, BROWN, extra=('feather',), name='Poncho'),
    P(1, 0, 'short', 'plain', 'robe', WHITE, WHITE, extra=('keffiyeh',), beard=True, name='Long white shirt'), P(2, 0, 'short', 'plain', 'trousers', GREEN, CREAM, hat=ORANGE, extra=('turban',), beard=True, name='Turban'), P(1, 0, 'short', 'plain', 'trousers', BROWN, DARK, extra=('cone',), name='Leaf hat'), P(2, 0, 'long', 'dots', 'skirt', RED, LIME, extra=('lei',), name='Island girl'), P(3, 0, 'short', 'check', 'robe', RED, RED, extra=('beads', 'stick'), name='Herdsman'),
    P(0, 2, 'long', 'vest', 'dress', WHITE, GREEN, sash=RED, extra=('flower',), name='Midsummer'), P(0, 4, 'bun', 'plain', 'dress', VIOLET, VIOLET, kind='old', extra=('stick',), name='Grandmother'), P(3, 4, 'short', 'vest', 'trousers', CREAM, STEEL, kind='old', sash=BROWN, extra=('stick', 'glasses'), name='Grandfather'), P(0, 1, 'straw', 'plain', 'shorts', ORANGE, GREEN, extra=('pack',), name='Backpacker'), P(2, 0, 'curl', 'tie', 'trousers', WHITE, BLUE, sash=RED, extra=('glasses',), name='Office'),
    P(0, 1, 'short', 'plain', 'trousers', BLUE, RED, extra=('furhat',), name='Fur hat'), P(1, 0, 'short', 'plain', 'trousers', CREAM, RED, extra=('fez',), beard=True, sash=GOLD, name='Fez'), P(1, 0, 'tails', 'folk', 'skirt', TEAL, PINK, sash=YEL, name='Mountain girl'), P(0, 3, 'curl', 'stripes', 'trousers', GREEN, BROWN, extra=('floss',), name='Candyfloss'),
    P(0, 2, 'tails', 'dots', 'skirt', PINK, WHITE, hat=RED, kind='kid', extra=('balloon',), name='Girl with balloon'), P(3, 0, 'short', 'stripes', 'shorts', YEL, BLUE, kind='kid', extra=('cone_ice',), name='Boy with ice'), P(2, 0, 'cap', 'plain', 'shorts', RED, STEEL, hat=LIME, kind='kid', name='Cap kid'), P(1, 0, 'scarf', 'plain', 'dress', LIME, GREEN, hat=PINK, kind='kid', name='Little scarf'), P(0, 3, 'curl', 'plain', 'shorts', SKY, BROWN, kind='kid', sash=RED, extra=('cape',), name='Small hero'), P(1, 0, 'bun', 'plain', 'puff', WHITE, PINK, kind='kid', extra=('crown',), sash=GOLD, name='Princess'), P(2, 0, 'afro', 'folk', 'shorts', VIOLET, ORANGE, hat=YEL, kind='kid', extra=('balloon',), name='Afro kid'), P(0, 1, 'short', 'check', 'trousers', ORANGE, BLUE, kind='kid', extra=('ears',), name='Cat ears')]
STAFF = [P(1, 0, 'cap', 'plain', 'trousers', LIME, GREEN, hat=LIME, extra=('broom',), name='Cleaner'), P(2, 0, 'cap', 'plain', 'trousers', BLUE, BLUE, hat=YEL, extra=('wrench',), name='Mechanic', sash=ORANGE), P(3, 0, 'cap', 'tie', 'trousers', STEEL, DARK, hat=DARK, extra=('torch_',), name='Guard'), P(0, 1, 'short', 'apron', 'trousers', RED, DARK, extra=('chef',), name='Cook'), P(1, 0, 'long', 'plain', 'skirt', WHITE, WHITE, sash=RED, extra=('flower',), name='Nurse') if 0 else P(1, 0, 'bun', 'apron', 'dress', WHITE, WHITE, sash=RED, name='First aid'), P(2, 0, 'curl', 'vest', 'trousers', WHITE, RED, sash=RED, extra=('drum',), name='Drummer')]
BEARFUR = BROWN
def mascot(kind, d='down', k=0, act='walk'):  # the animals that hug: a tapir, a red panda, a hornbill, a frog prince
    e = Fair(CW + 8, CH + 6); x = (CW + 8) / 2; f = CH + 3; st = [0, 1, 0, -1][k % 4] if act == 'walk' else 0; b = (k % 2); R, R2 = {'tapir': (DARK, WHITE), 'panda': (ORANGE, CREAM), 'hornbill': (DARK, YEL), 'frog': (LIME, YEL)}[kind]; sd = d in ('left', 'right'); y = f - b
    if kind == 'panda': e.tube([(x - 6 if sd else x + 6, y - 12), (x + (-14 if sd else 14), y - 14), (x + (-16 if sd else 16), y - 24)], 4, ORANGE, .5, stripe=(CREAM, 8, 0))
    [e.ball(x + s * 5, f - 2 - (2 if st == s else 0), 5, 3, R if kind != 'hornbill' else YEL, .5, spec=0) for s in (-1, 1)]; e.ball(x, y - 14, 11, 12, R, .54); e.ball(x + (3 if sd else 0), y - 13, 7.4, 9, R2, .64, spec=0) if d != 'up' else e.ball(x, y - 14, 10.6, 7, R2, .62, spec=0) if kind == 'tapir' else None
    if kind == 'tapir' and d != 'up': W = None
    up = act == 'cheer'; [e.tube([(x + s * 9, y - 20), (x + s * 14, y - (16 if not up else 28) + st * s * 2), (x + s * 14, y - (11 if not up else 35) + st * s * 2)], 3.2, R, .56 if s < 0 else .46) for s in (-1, 1)]; hy = y - 34; e.ball(x, hy, 13, 11.5, R, .56); [e.ball(x + s * 10, hy - 9, 4, 4, R2 if kind == 'panda' else R, .56) for s in (-1, 1)] if kind in ('tapir', 'panda') else None
    if kind == 'frog': [(e.ball(x + s * 7, hy - 10, 5, 5, R, .6), e.ball(x + s * 7, hy - 10, 3.2, 3.4, WHITE, .86, spec=0) if d != 'up' else None) for s in (-1, 1)]; e.poly([(x - 5, hy - 12), (x - 6, hy - 19), (x - 2, hy - 16), (x, hy - 20), (x + 2, hy - 16), (x + 6, hy - 19), (x + 5, hy - 12)], GOLD, .64)
    if d != 'up':
        o = 4 if sd else 0
        if kind == 'panda': [e.ball(x + o + s * 6, hy + 1, 4, 5, CREAM, .66, spec=0, line=0) for s in (-1, 1)]; e.ball(x + o, hy + 5, 5, 4, CREAM, .7, spec=0, line=0); e.ball(x + o, hy + 3, 2, 1.4, DARK, .2, line=0, spec=0)
        if kind == 'tapir': e.tube([(x + o, hy + 1), (x + o + 1, hy + 7), (x + o + 2, hy + 10)], lambda u: 4.6 - 1.6 * u, DARK, .6); e.ball(x + o + 2, hy + 10, 2, 1.4, PINK, .6, spec=0)
        if kind == 'hornbill': e.tube([(x + o + 1, hy + 1), (x + o + 9, hy + 2), (x + o + 15, hy + 7)], lambda u: 4 - 2.6 * u, YEL, .6); e.tube([(x + o, hy - 6), (x + o + 9, hy - 7)], lambda u: 3 - .6 * u, ORANGE, .58)
        ex = [(x + o + s * (5 if kind != 'frog' else 7), hy - 2 if kind != 'frog' else hy - 10) for s in (-1, 1)]; [e.dots([(a, c), (a + 1, c), (a, c + 1), (a + 1, c + 1)], '1c1424' if kind in ('panda', 'frog') else 'fffdf4') for a, c in ex]; [e.dots([(a + 1, c + 1)], '1c1424') for a, c in ex] if kind in ('tapir', 'hornbill') else [e.dots([(a, c)], 'ffffff') for a, c in ex]
        if kind == 'frog': e.tube([(x + o - 8, hy + 3), (x + o, hy + 6), (x + o + 8, hy + 3)], .8, GREEN, .2, line=0); [e.ball(x + o + s * 9, hy + 2, 2, 1.4, PINK, .6, line=0, spec=0) for s in (-1, 1)]
    e.box(x - 8, y - 24, x + 8, y - 21, RED, .56)
    if d == 'left': e.c, e.a = e.c[:, ::-1].copy(), e.a[:, ::-1].copy()
    return e
def sheet_of(draw): I = [[draw(d, k, a).image() for k, a in ((0, 'walk'), (1, 'walk'), (2, 'walk'), (3, 'walk'), (0, 'stand'), (1, 'cheer'))] for d in ('down', 'left', 'right', 'up')]; w, h = I[0][0].size; S = Image.new('RGBA', (w * 6, h * 4)); [S.paste(i, (c * w, r * h)) for r, row in enumerate(I) for c, i in enumerate(row)]; return S
def strip(P_, t=0):  # everybody in a row, each in another direction of the walk
    k = int(t * 8) % 4; e = Fair(len(P_) * 32 + 8, CH + 6); [e.put(guest(p, 'down', k + i), 20 + i * 32, CH + 4) for i, p in enumerate(P_)]; return e
def crowd1(t=0): return strip(FOLK[:16], t)
def crowd2(t=0): return strip(FOLK[16:], t)
def walkers(t=0):
    k = int(t * 8) % 4; e = Fair(16 * 32, CH * 3 + 8); [e.put(guest(FOLK[i + r * 11], ['left', 'right', 'up'][r] if r < 3 else 'down', k + i), 20 + i * 32, CH * (r + 1) + 2) for r in range(3) for i in range(10)]; [e.put(mascot(m, 'down', k), 350 + i * 42, CH + 6) for i, m in enumerate(('tapir', 'panda', 'hornbill', 'frog'))]; [e.put(mascot(m, 'right', k), 350 + i * 42, CH * 2 + 10) for i, m in enumerate(('tapir', 'panda', 'hornbill', 'frog'))]; [e.put(guest(p, 'down', k), 346 + i * 28, CH * 3 + 4) for i, p in enumerate(STAFF)]; return e
