"""The people as they walk about: jointed cut-outs, drawn from the front and from behind, always facing right.

Every figure shares one frame, 400 by 520, with the feet at (200, 490) and room above for hats. Parts are drawn in that frame,
then cropped; the game turns arms and legs about their pivots. POSE is how each one stands when nobody is looking.
"""
import json
import sys
from PIL import Image
from ink import *
from portraits import turned

W, H = 480, 600
LEFT, TOP = 40, 80
RIM = "#2fd6c4"


class Doll:
    def __init__(self, seed=1, size=1.0, hip=340, shoulder=226, near=(150, 0), far=(252, 0), legs=(178, 224), neck=(204, 206)):
        self.seed, self.size = seed, size
        self.parts = {}
        self.pivot = {"LegL": (legs[0], hip), "LegR": (legs[1], hip), "ArmR": (near[0], shoulder + near[1]), "ArmL": (far[0], shoulder + far[1]), "Head": neck, "Body": (200, hip)}

    def part(self, view, name, draw, contour=5):
        p = Pad(W, H, 2, self.seed + len(self.parts))
        p.c.translate(200 + LEFT, 490 + TOP)
        p.c.scale(self.size, self.size)
        p.c.translate(-200, -490)
        if name == "Head":
            p.c.translate(0, 9)
        draw(p)
        self.parts[view + name] = p.finish(contour, RIM, 4.5, grain=0.03)

    def pin(self, name):
        x, y = self.pivot[name]
        return 200 + LEFT + (x - 200) * self.size, 490 + TOP + (y - 490) * self.size


def leg(x, hip, cloth, boot, w=44, ankle=34, far=False, bootlen=58, top=None):
    """Trouser leg into a boot too big for it."""
    def draw(p):
        y = 452
        p.shape([(x - w / 2, hip - 14, 1), (x + w / 2, hip - 14, 1), (x + ankle / 2 + 3, y, 1), (x - ankle / 2, y, 1)], shade(cloth, 0.35) if far else cloth, ink=5,
                extra=lambda: p.blot([(x - w, hip - 20), (x - w * 0.12, hip - 20), (x - ankle * 0.05, y - 30), (x - ankle * 0.2, y + 10), (x - w, y + 10)]))
        t = top or boot
        b = shade(boot, 0.35) if far else boot
        p.shape([(x - ankle / 2 - 5, y - 22, 1), (x + ankle / 2 + 6, y - 24, 1), (x + ankle / 2 + 7, y + 6), (x + bootlen - 20, y + 18), (x + bootlen - 14, y + 37, 1), (x - ankle / 2 - 6, y + 38, 1)], b, ink=5,
                hi=[(light(t, 0.4), [(x + 8, y - 20, 1), (x + ankle / 2 + 4, y - 22, 1), (x + ankle / 2 + 3, y + 4), (x + bootlen - 24, y + 20, 1), (x + 12, y + 10)])],
                extra=lambda: p.blot([(x - 40, y - 30), (x - 6, y - 26), (x - 4, y + 14), (x + 6, y + 40), (x - 40, y + 40)]))
    return draw


def arm(x, y, sleeve, skin, w=40, length=122, cuff=None, far=False, bare=0.0, hand=1.0, bend=0.34):
    """A sleeve, a bend at the elbow, and a hand cut in four strokes. bare: how much forearm shows."""
    elbow = y + length * 0.46

    def b(pts):
        return [(q[0] + bend * max(0.0, q[1] - elbow),) + tuple(q[1:]) for q in pts]

    def draw(p):
        s = shade(sleeve, 0.35) if far else sleeve
        k = shade(skin, 0.35) if far else skin
        end = y + length * (1 - bare * 0.50)
        hy = y + length
        if bare:
            p.shape(b([(x - w * 0.34, end - 14, 1), (x + w * 0.36, end - 14, 1), (x + w * 0.44, end + length * 0.2), (x + w * 0.30, hy + 4, 1), (x - w * 0.24, hy + 4, 1), (x - w * 0.40, end + length * 0.16)]), k, ink=5, extra=lambda: p.blot(b([(x - w, end - 20), (x - w * 0.02, end - 20), (x - w * 0.04, hy + 10), (x - w, hy + 10)])))
        h = hand * 17
        p.shape(b([(x - h * 0.9, hy - 4, 1), (x + h * 0.9, hy - 4, 1), (x + h * 1.35, hy + h * 0.8), (x + h * 0.9, hy + h * 1.9, 1), (x - h * 0.3, hy + h * 2.1, 1), (x - h * 1.1, hy + h)]), k, ink=5,
                extra=lambda: p.blot(b([(x - h * 2, hy - 10), (x - h * 0.2, hy - 6), (x - h * 0.3, hy + h * 2.4), (x - h * 2, hy + h * 2.4)])))
        p.line(b([(x + h * 0.1, hy + h * 1.1), (x + h * 0.9, hy + h * 1.2)]), 3.5, (0.2, 0.4))
        p.shape(b([(x - w * 0.50, y - 12), (x, y - 24), (x + w * 0.50, y - 10), (x + w * 0.50, elbow - 4, 1), (x + w * 0.52, end, 1), (x - w * 0.46, end, 1), (x - w * 0.62, elbow + 4, 1)]), s, ink=5.5,
                hi=[(light(s, 0.3), b([(x + w * 0.18, y - 12, 1), (x + w * 0.46, y - 2, 1), (x + w * 0.44, elbow - 6, 1), (x + w * 0.22, y + length * 0.28, 1)]))],
                extra=lambda: (p.blot(b([(x - w, y - 30), (x - w * 0.16, y - 26), (x - w * 0.22, elbow), (x - w * 0.10, end + 6), (x - w, end + 6)])), p.teeth(b([(x - w * 0.18, y), (x - w * 0.22, elbow), (x - w * 0.12, end)]), (0.96, -0.3), 4, w * 0.42, seed=3)))
        p.line([(x + w * 0.44, elbow - 2), (x + w * 0.16, elbow + 7)], 4.5, (0.6, 0))
        if cuff:
            p.shape(b([(x - w * 0.56, end - 14, 1), (x + w * 0.60, end - 14, 1), (x + w * 0.60, end + 6, 1), (x - w * 0.56, end + 6, 1)]), shade(cuff, 0.35) if far else cuff, ink=5, extra=lambda: p.blot(b([(x - w, end - 20), (x - w * 0.1, end - 20), (x - w * 0.1, end + 10), (x - w, end + 10)])))
    return draw


def coat(pts, col, seed=3, teeth_w=40, then=None, lit=True):
    """A torso shape with its dark side cut in. pts run clockwise from the near shoulder."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0

    def draw(p):
        def inside():
            e = [(x0 + w * 0.34, y0 - 4), (x0 + w * 0.25, y0 + h * 0.4), (x0 + w * 0.28, y1 + 8)]
            if lit:
                p.blot([(x1 - w * 0.22, y0 + 4, 1), (x1, y0 + 16, 1), (x1, y0 + h * 0.62, 1), (x1 - w * 0.14, y0 + h * 0.42, 1)], light(col, 0.3))
            p.blot([(x0 - 9, y0 - 9)] + e + [(x0 - 9, y1 + 9)])
            p.teeth(e, (0.97, -0.24), 5, teeth_w, seed=seed)
            if then:
                then(p)
        p.shape(pts, col, sh=[[(x0 - 9, y0 - 9), (x0 + w * 0.52, y0 - 9), (x0 + w * 0.42, y0 + h * 0.5), (x0 + w * 0.48, y1 + 9), (x0 - 9, y1 + 9)]], ink=6, extra=inside)
    return draw


def apron(x0, x1, y0, hem, col, flare=14, strap=None):
    def draw(p):
        m = x0 + (x1 - x0) * 0.24
        p.shape([(x0, y0, 1), (x1, y0 - 2, 1), (x1 + flare, hem, 1), (x0 - flare * 0.6, hem + 4, 1)], col, ink=4.5, sh=[[(x0 - 30, y0 - 9), (m + 16, y0 - 9), (m + 6, hem + 9), (x0 - 30, hem + 9)]],
                extra=lambda: (p.blot([(x0 - 30, y0 - 9), (m, y0 - 9), (m - 10, hem + 9), (x0 - 30, hem + 9)]), p.line([(x1 - 14, y0 + 50), (x1 - 6, hem)], 4, (0, 0.5))))
        for a in ([(x0 + 3, y0 + 2), (x0 + 2, y0 - 26)], [(x1 - 3, y0), (x1 - 4, y0 - 26)]):
            p.line(a, 12, (1, 1))
            p.line(a, 6, (1, 1), strap or col)
    return draw


def face(p, skin, pts=None, eyes=((196, 138), (234, 136)), brow=(0, 0), mouth="line", nose=None, size=1.0, whites=True, dark=0.42):
    """The small face: dark side, brows, two eyes, a wedge of nose, one line of mouth."""
    pts = pts or [(150, 96), (150, 140), (160, 176, 1), (192, 204), (224, 202, 1), (246, 176), (254, 148, 1), (248, 126), (252, 104, 1), (236, 76), (180, 70)]
    xs = [q[0] for q in pts]
    x0, w = min(xs), max(xs) - min(xs)
    warm = light(skin, 0.38)
    p.shape(pts, skin, sh=[[(x0 - 9, 60), (x0 + w * dark, 60), (x0 + w * (dark - 0.06), 130), (x0 + w * dark, 180), (x0 + w * 0.6, 215), (x0 - 9, 215)]], ink=5.5,
            extra=lambda: (p.blot([(x0 - 9, 60), (x0 + w * 0.22, 60), (x0 + w * 0.17, 130), (x0 + w * 0.24, 180), (x0 + w * 0.46, 215), (x0 - 9, 215)]), p.teeth([(x0 + w * 0.2, 100), (x0 + w * 0.17, 140), (x0 + w * 0.26, 180)], (0.97, 0.2), 4, 17, seed=5),
                           p.blot([(x0 + w * 0.80, 146, 1), (x0 + w * 1.02, 146, 1), (x0 + w * 0.90, 178, 1), (x0 + w * 0.76, 168)], warm)))
    n = nose or [(222, 124), (232, 124, 1), (252, 158, 1), (240, 167), (220, 164)]
    p.shape(n, skin, hi=[(warm, [(n[1][0], n[1][1] + 4, 1), (n[2][0] - 2, n[2][1] - 2, 1), (n[2][0] - 11, n[2][1] - 4, 1)])], ink=0)
    p.line([n[1], ((n[1][0] + n[2][0]) / 2 + 1, (n[1][1] + n[2][1]) / 2), (n[2][0], n[2][1], 1), n[3], n[4]], 5, (0.2, 0.3))
    for i, (x, y) in enumerate(eyes):
        r = (8.5 if i == 0 else 7) * size
        if whites:
            p.blot([(x - r * 1.25, y + 1), (x - r * 0.3, y - r * 0.75), (x + r * 0.9, y - r * 0.6), (x + r * 1.15, y + r * 0.2), (x, y + r * 0.8)], "#fbeed2")
            p.dot(x + r * 0.35, y, r * 0.55, INK, r * 0.66)
        else:
            p.dot(x, y, r * 0.55, INK, r * 0.8)
        p.line([(x - r * 1.5, y + 1), (x - r * 0.3, y - r * 0.95), (x + r * 1.3, y - r * 0.5)], 5, (0.3, 0.4))
        t = brow[i]
        p.blot([(x - r * 1.9, y - 12 + t * 0.4, 1), (x - r * 0.2, y - 20 - abs(t) * 0.2, 1), (x + r * 1.8, y - 15 - t * 0.4, 1), (x, y - 13)])
    if mouth == "line":
        p.line([(204, 184), (222, 185), (236, 181)], 5, (0.1, 0.3))
    elif mouth == "smile":
        p.line([(198, 180), (216, 189), (240, 176)], 5.5, (0.2, 0.2))
    elif mouth == "grin":
        p.shape([(194, 176, 1), (218, 182), (242, 171, 1), (234, 192), (212, 197)], "#fff6e4", ink=4)
    elif mouth == "down":
        p.line([(202, 188), (220, 182), (238, 186)], 5.5, (0.2, 0.2))


def ear(p, x, y, skin):
    p.shape([(x + 8, y - 14), (x - 7, y - 15), (x - 9, y + 4), (x + 4, y + 16), (x + 12, y + 12)], skin, ink=4.5, extra=lambda: p.blot([(x + 10, y - 8), (x, y - 6), (x + 2, y + 10), (x + 14, y + 12)]))


def scalp(p, pts, col, hi=None, seed=4):
    """Hair or cloth over the skull, with its own dark side."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    e = [(x0 + w * 0.34, y1 + 4), (x0 + w * 0.20, y0 + h * 0.5), (x0 + w * 0.40, y0 - 4)]
    p.shape(pts, col, ink=5.5, sh=[[(x0 - 9, y1 + 9), (x0 + w * 0.55, y1 + 9), (x0 + w * 0.42, y0 + h * 0.5), (x0 + w * 0.58, y0 - 9), (x0 - 9, y0 - 9)]],
            hi=[(hi or light(col, 0.35), [(x1 - w * 0.34, y0 + h * 0.06, 1), (x1 - w * 0.10, y0 + h * 0.22, 1), (x1 - w * 0.02, y0 + h * 0.5, 1), (x1 - w * 0.18, y0 + h * 0.42, 1)])],
            extra=lambda: (p.blot([(x0 - 9, y1 + 9)] + e + [(x0 - 9, y0 - 9)]), p.teeth(e, (0.92, -0.3), 5, w * 0.24, seed=seed)))


def stub(p, skin):
    if FLAT:
        p.blot([(184, 186, 1), (226, 186, 1), (232, 226, 1), (180, 226, 1)], shade(skin, 0.6))
        return
    p.blot([(184, 186, 1), (226, 186, 1), (232, 226, 1), (180, 226, 1)])


# -- the people ---------------------------------------------------------------

def newcomer():
    d = Doll(3, 0.97)
    skin, hair, blue, grey, boot, red = "#b5713f", "#3a2448", "#2b53a6", "#6a6484", "#d8c8b0", "#cf2a1e"
    for v in "FB":
        d.part(v, "LegR", leg(222, 340, grey, boot, far=True)); d.part(v, "LegL", leg(180, 340, grey, boot))
        d.part(v, "ArmL", arm(248, 232, blue, skin, 36, 112, far=True)); d.part(v, "ArmR", arm(154, 232, blue, skin, 38, 112))
    body = [(150, 222), (176, 204, 1), (232, 202, 1), (258, 222), (262, 300, 1), (270, 368, 1), (206, 376, 1), (142, 366, 1), (150, 296, 1)]

    def straps(p):
        p.line([(214, 214), (218, 290), (214, 380)], 8, (1, 1)); p.line([(214, 214), (218, 290), (214, 380)], 3.5, (1, 1), "#7ff4ff")
        for a in ([(178, 206), (176, 250), (160, 300)], [(244, 206), (250, 250), (260, 296)]):
            p.line(a, 15, (1, 1)); p.line(a, 8, (1, 1), "#8a4a26")

    def front(p):
        p.shape([(128, 214, 1), (150, 200), (172, 210), (172, 290), (140, 300, 1), (124, 260)], red, ink=5, extra=lambda: p.blot([(110, 200), (146, 206), (140, 310), (110, 310)]))
        coat(body, blue, then=straps)(p)

    def back(p):
        coat(body, blue)(p)
        p.shape([(160, 226, 1), (244, 222, 1), (256, 250), (252, 330, 1), (160, 336, 1), (152, 270)], "#c98a2e", ink=6, hi=[("#f4c25a", [(216, 232, 1), (240, 232, 1), (246, 290, 1), (226, 276, 1)])], extra=lambda: (p.blot([(140, 220), (182, 220), (176, 340), (140, 340)]), p.teeth([(180, 230), (174, 280), (178, 336)], (0.97, -0.2), 4, 24), p.line([(150, 276), (200, 282), (256, 272)], 6, (0.8, 0.8))))
        p.shape([(138, 214, 1), (150, 192), (256, 186), (270, 206, 1), (262, 230), (150, 236)], red, ink=6, hi=[("#ff6a48", [(210, 194, 1), (256, 192, 1), (262, 206, 1), (214, 210, 1)])], extra=lambda: p.blot([(130, 180), (170, 190), (168, 240), (130, 240)]))

    def head(p):
        stub(p, skin)
        face(p, skin, brow=(3, -2), mouth="line")
        scalp(p, [(144, 168, 1), (132, 130), (142, 92, 1), (168, 62), (212, 54, 1), (246, 70), (264, 100, 1), (266, 132, 1), (250, 108, 1), (244, 134, 1), (226, 104, 1), (212, 144, 1), (198, 106, 1), (180, 142, 1), (170, 112, 1), (162, 156, 1)], hair, "#7a4f8e")
        p.shape([(158, 206, 1), (172, 186, 1), (206, 210), (240, 190, 1), (254, 208, 1), (238, 236), (204, 244, 1), (170, 232)], blue, ink=5, extra=lambda: p.blot([(150, 180), (182, 200), (186, 250), (150, 240)]))

    def behind(p):
        stub(p, skin)
        scalp(p, [(146, 176, 1), (130, 130), (142, 88, 1), (172, 60), (214, 54, 1), (250, 74), (266, 112, 1), (262, 160, 1), (246, 150, 1), (240, 184, 1), (222, 166, 1), (206, 192, 1), (190, 168, 1), (172, 188, 1), (164, 160, 1)], hair, "#7a4f8e")
        p.shape([(156, 210, 1), (170, 190), (206, 198), (244, 190), (256, 210, 1), (206, 226)], blue, ink=5, extra=lambda: p.blot([(146, 180), (182, 190), (182, 240), (146, 240)]))
    d.part("F", "Body", front); d.part("B", "Body", back); d.part("F", "Head", head); d.part("B", "Head", behind)
    return d


def baker():
    d = Doll(5, 1.0, near=(140, 0), far=(266, 0), legs=(176, 232))
    skin, wrap, top, skirt, cream = "#97502c", "#f38a1c", "#96307c", "#5a2350", "#f8e6c0"
    for v in "FB":
        d.part(v, "LegR", leg(232, 360, "#3c2640", "#7a4a2a", 36, 30, True)); d.part(v, "LegL", leg(178, 360, "#3c2640", "#7a4a2a", 36, 30))
        d.part(v, "ArmL", arm(266, 232, top, skin, 42, 112, far=True, bare=0.9)); d.part(v, "ArmR", arm(140, 232, top, skin, 46, 112, bare=0.9))
    body = [(136, 226), (166, 204, 1), (242, 202, 1), (272, 226), (278, 300), (296, 412, 1), (210, 424, 1), (114, 412, 1), (134, 300)]
    d.part("F", "Body", lambda p: (coat(body, top)(p), apron(166, 250, 246, 400, cream, 26)(p)))
    d.part("B", "Body", lambda p: coat(body, top, then=lambda q: (q.line([(130, 306), (206, 314), (282, 302)], 14, (1, 1)), q.line([(130, 306), (206, 314), (282, 302)], 7, (1, 1), cream), q.shape([(206, 312, 1), (180, 340, 1), (196, 348, 1)], cream, ink=4), q.shape([(210, 312, 1), (226, 350, 1), (238, 336, 1)], cream, ink=4)))(p))

    def tails(p):
        p.shape([(148, 92), (118, 78, 1), (92, 92, 1), (104, 106), (88, 130, 1), (124, 122), (150, 116)], wrap, ink=5, extra=lambda: p.blot([(150, 104), (110, 108), (80, 134), (130, 136), (156, 122)]))

    def cloth(p):
        scalp(p, [(144, 112, 1), (134, 82), (156, 44, 1), (200, 30), (244, 44, 1), (264, 84), (258, 110, 1), (204, 96)], wrap, "#ffc650")
        p.shape([(142, 114, 1), (142, 96, 1), (200, 82), (260, 98, 1), (256, 116, 1), (204, 100)], "#cf2a1e", ink=4.5, extra=lambda: p.blot([(130, 120), (166, 110), (166, 88), (130, 90)]))
    wide = [(146, 96), (144, 142), (156, 180, 1), (192, 208), (226, 206, 1), (252, 178), (260, 148, 1), (252, 126), (256, 104, 1), (236, 76), (180, 70)]
    d.part("F", "Head", lambda p: (tails(p), stub(p, skin), ear(p, 146, 146, skin), face(p, skin, wide, brow=(-7, 2), mouth="smile"), cloth(p), p.dot(146, 172, 10), p.dot(146, 172, 6.5, "#ffc43c"), p.dot(146, 172, 3)))
    d.part("B", "Head", lambda p: (stub(p, skin), p.shape([(150, 90), (148, 150), (170, 196), (210, 204), (246, 186), (258, 140), (250, 90)], skin, ink=5, extra=lambda: p.blot([(140, 90), (200, 90), (190, 210), (140, 210)])), cloth(p), tails(p), p.dot(252, 172, 9), p.dot(252, 172, 5.5, "#ffc43c")))
    return d


def carpenter():
    d = Doll(7, 1.03, near=(146, 0), far=(256, 0))
    skin, hair, green, jean, boot = "#d99a6a", "#c4501f", "#3c7a3a", "#3a4a86", "#9a5a2a"
    for v in "FB":
        d.part(v, "LegR", leg(226, 336, jean, boot, 44, 34, True)); d.part(v, "LegL", leg(178, 336, jean, boot, 46, 36))
        d.part(v, "ArmL", arm(256, 232, green, skin, 36, 116, far=True, bare=1.0)); d.part(v, "ArmR", arm(146, 232, green, skin, 38, 116, bare=1.0))
    body = [(142, 222), (172, 204, 1), (236, 202, 1), (262, 222), (256, 300, 1), (262, 352, 1), (204, 360, 1), (146, 352, 1), (150, 300, 1)]

    def belt(p):
        p.line([(140, 332), (204, 340), (266, 330)], 17, (1, 1)); p.line([(140, 332), (204, 340), (266, 330)], 10, (1, 1), "#a8632c"); p.dot(222, 336, 8); p.dot(222, 336, 5, "#ffc43c")
    d.part("F", "Body", lambda p: (coat(body, green, then=belt)(p), p.shape([(146, 330, 1), (176, 334, 1), (174, 372, 1), (144, 366, 1)], "#a8632c", ink=5, extra=lambda: p.blot([(140, 320), (158, 324), (156, 376), (140, 376)])), p.line([(166, 334), (170, 312)], 9, (1, 1)), p.line([(166, 334), (170, 312)], 4, (1, 1), "#e8eef4")))
    d.part("B", "Body", lambda p: coat(body, green, then=belt)(p))

    def plait(p, x, y):
        for i in range(5):
            r = 15 - i * 1.4
            p.shape([(x - r, y, 1), (x, y - r * 0.8), (x + r, y, 1), (x, y + r, 1)], hair, ink=4, extra=lambda: p.blot([(x - r * 1.3, y - r), (x - r * 0.2, y - r), (x - r * 0.2, y + r), (x - r * 1.3, y + r)])); y += 17
        p.shape([(x - 9, y - 6, 1), (x + 9, y - 6, 1), (x + 12, y + 18, 1), (x, y + 12), (x - 12, y + 18, 1)], "#cf2a1e", ink=4)

    def front(p):
        stub(p, skin); ear(p, 152, 146, skin)
        face(p, skin, [(150, 96), (152, 150), (158, 182, 1), (190, 206, 1), (226, 206, 1), (246, 180, 1), (254, 148, 1), (248, 126), (252, 104, 1), (236, 76), (180, 70)], brow=(4, -4), mouth="down")
        scalp(p, [(146, 138, 1), (136, 104), (152, 66, 1), (196, 46), (238, 58, 1), (262, 92), (260, 122, 1), (240, 92), (206, 90, 1), (176, 104), (160, 138, 1)], hair, "#f58a3c")
        p.line([(150, 124), (214, 104)], 12, (1, 0.6)); p.line([(152, 123), (212, 105)], 6, (1, 0.6), "#f6bc2e"); plait(p, 146, 186)

    def behind(p):
        stub(p, skin); scalp(p, [(150, 184, 1), (134, 130), (148, 72, 1), (194, 46), (240, 58, 1), (266, 104), (256, 176, 1), (206, 200)], hair, "#f58a3c")
        p.line([(206, 54), (204, 110), (206, 180)], 6, (0.4, 0.4)); plait(p, 206, 196)
    d.part("F", "Head", front); d.part("B", "Head", behind)
    return d


def smith():
    d = Doll(11, 1.10, near=(116, 4), far=(290, 4), legs=(172, 242), neck=(206, 212))
    skin, beard, cream, hide, dark = "#7c4426", "#2a1830", "#ead9b4", "#a8541f", "#4a3350"
    for v in "FB":
        d.part(v, "LegR", leg(242, 348, dark, "#5a3222", 58, 42, True, 62)); d.part(v, "LegL", leg(172, 348, dark, "#5a3222", 60, 44, False, 62))
        d.part(v, "ArmL", arm(290, 234, cream, skin, 56, 126, far=True, bare=1.0, hand=1.35)); d.part(v, "ArmR", arm(116, 234, cream, skin, 60, 126, bare=1.0, hand=1.35))
    body = [(104, 232), (150, 198, 1), (262, 196, 1), (304, 230), (288, 310, 1), (284, 380, 1), (206, 390, 1), (126, 380, 1), (122, 310, 1)]
    d.part("F", "Body", lambda p: (coat(body, cream, teeth_w=44)(p), apron(154, 262, 250, 398, hide, 16)(p)))
    d.part("B", "Body", lambda p: coat(body, cream, teeth_w=44, then=lambda q: [(q.line(a, 17, (1, 1)), q.line(a, 9, (1, 1), hide)) for a in ([(150, 200), (200, 260), (270, 340)], [(262, 198), (210, 260), (136, 340)], [(116, 340), (206, 350), (294, 338)])])(p))
    big = [(148, 90), (146, 142), (156, 184, 1), (194, 212), (230, 208, 1), (256, 180), (262, 148, 1), (254, 124), (258, 92, 1), (240, 62, 1), (196, 52), (162, 62)]

    def goggles(p, lenses=True):
        p.line([(146, 84), (200, 70), (258, 82)], 14, (1, 1)); p.line([(146, 84), (200, 70), (258, 82)], 7, (1, 1), "#7a3f1c")
        if not lenses:
            p.shape([(192, 66, 1), (222, 66, 1), (222, 86, 1), (192, 86, 1)], "#d99a3a", ink=4.5)
            return
        for x, r in ((200, 17), (240, 14)):
            p.dot(x, 74, r + 4); p.dot(x, 74, r, "#d99a3a"); p.dot(x, 74, r - 5); p.dot(x, 74, r - 7, "#3fb8b0"); p.blot([(x - 2, 64, 1), (x + 7, 70, 1), (x, 78)], "#b8fff0")

    def front(p):
        stub(p, skin); ear(p, 146, 142, skin); p.dot(146, 142, 11); p.dot(146, 142, 7.5, "#f4ead6")
        face(p, skin, big, brow=(7, -7), mouth="")
        scalp(p, [(144, 156, 1), (170, 172), (200, 166, 1), (222, 176), (246, 168), (262, 162, 1), (262, 196), (246, 246, 1), (230, 236, 1), (214, 268, 1), (196, 240, 1), (172, 246, 1), (164, 222, 1), (148, 200)], beard, "#6a4674")
        p.line([(206, 190), (222, 194), (238, 188)], 5, (0, 0), "#b5654a"); goggles(p)

    def behind(p):
        stub(p, skin); p.shape(big, skin, ink=5.5, hi=[(light(skin, 0.3), [(226, 66, 1), (248, 84, 1), (250, 116, 1), (232, 100, 1)])], extra=lambda: (p.blot([(140, 50), (186, 50), (172, 130), (196, 216), (140, 216)]), p.teeth([(178, 70), (172, 130), (186, 190)], (0.97, 0), 5, 24)))
        ear(p, 148, 142, skin); p.dot(148, 142, 11); p.dot(148, 142, 7.5, "#f4ead6"); goggles(p, False)
        p.line([(186, 176), (214, 182), (246, 174)], 5, (0, 0)); p.line([(190, 192), (216, 197), (240, 190)], 5, (0, 0))
        p.shape([(236, 168, 1), (262, 150, 1), (262, 196), (246, 218, 1), (236, 200)], beard, ink=5)
    d.part("F", "Head", front); d.part("B", "Head", behind)
    return d


def cook():
    d = Doll(13, 0.98, near=(136, 2), far=(268, 2), legs=(180, 228))
    skin, white, teal, dark = "#c5804c", "#f6ead0", "#1f7a78", "#3a3450"
    for v in "FB":
        d.part(v, "LegR", leg(228, 372, dark, "#241a30", 38, 30, True, 50)); d.part(v, "LegL", leg(180, 372, dark, "#241a30", 38, 30, False, 50))
        d.part(v, "ArmL", arm(268, 238, white, skin, 42, 104, far=True)); d.part(v, "ArmR", arm(136, 238, white, skin, 44, 104))
    # a belly he is proud of
    body = [(134, 230), (168, 206, 1), (240, 204, 1), (272, 230), (296, 300), (290, 372, 1), (208, 388), (120, 374, 1), (114, 300)]
    d.part("F", "Body", lambda p: (coat(body, white)(p), apron(160, 262, 268, 392, teal, 16, "#1f7a78")(p), p.shape([(160, 212, 1), (206, 228), (248, 208, 1), (252, 226, 1), (216, 244, 1), (222, 272, 1), (204, 258), (190, 274, 1), (192, 244, 1), (160, 230, 1)], "#cf2a1e", ink=5, extra=lambda: p.blot([(150, 200), (184, 216), (192, 280), (150, 280)]))))
    d.part("B", "Body", lambda p: coat(body, white, then=lambda q: (q.line([(110, 316), (206, 326), (300, 312)], 14, (1, 1)), q.line([(110, 316), (206, 326), (300, 312)], 7, (1, 1), teal), q.shape([(206, 324, 1), (182, 352, 1), (200, 358, 1)], teal, ink=4), q.shape([(210, 324, 1), (226, 360, 1), (238, 346, 1)], teal, ink=4)))(p))

    def toque(p):
        p.shape([(146, 92, 1), (148, 66, 1), (204, 58), (258, 66, 1), (256, 92, 1), (204, 84)], white, ink=5, sh=[("#a07c96", [(140, 50), (200, 50), (196, 100), (140, 100)])], extra=lambda: p.blot([(140, 50), (172, 56), (170, 100), (140, 100)]))
        p.shape([(146, 68, 1), (122, 44), (134, 12, 1), (168, 8), (190, -6, 1), (226, -2), (250, 14, 1), (276, 30), (272, 54), (258, 70, 1), (204, 60)], white, ink=5.5, sh=[("#a07c96", [(110, 80), (190, 66), (184, 30), (200, -10), (110, -10)])], extra=lambda: (p.blot([(110, 80), (162, 70), (152, 34), (168, -10), (110, -10)]), p.teeth([(160, 64), (152, 34), (164, 6)], (0.97, -0.1), 4, 28), p.line([(210, 58), (214, 30), (208, 12)], 4, (0.3, 0), "#7a5878"), p.line([(238, 60), (246, 38), (240, 20)], 4, (0.3, 0), "#7a5878")))

    def front(p):
        stub(p, skin); ear(p, 148, 142, skin)
        face(p, skin, [(148, 90), (146, 142), (156, 182, 1), (192, 208), (228, 206), (252, 178, 1), (258, 148, 1), (250, 126), (254, 100, 1), (236, 76), (180, 70)], eyes=((196, 136), (236, 134)), brow=(-6, 6), mouth="", nose=[(222, 120), (234, 120, 1), (264, 154, 1), (248, 166), (220, 162)])
        p.shape([(236, 170, 1), (206, 172), (176, 184), (158, 172, 1), (164, 194), (200, 196), (234, 184, 1), (262, 192), (282, 168, 1), (262, 176)], "#2c1a2c", ink=4)
        toque(p)
    d.part("F", "Head", front)
    d.part("B", "Head", lambda p: (stub(p, skin), p.shape([(150, 88), (148, 150), (170, 196), (210, 204), (246, 186), (258, 140), (252, 88)], skin, ink=5, extra=lambda: (p.blot([(140, 80), (260, 80), (262, 140, 1), (236, 166, 1), (200, 172, 1), (160, 160, 1), (140, 150)], "#2c1a2c"), p.blot([(140, 90), (186, 90), (180, 210), (140, 210)]))), ear(p, 254, 144, skin), toque(p)))
    return d


def fisher():
    d = Doll(17, 0.98, near=(148, 6), far=(256, 6), legs=(180, 226), neck=(210, 212))
    skin, navy, oil, boot, white = "#a8623a", "#263a6a", "#f2a31c", "#3f8a4a", "#ded6e6"
    for v in "FB":
        d.part(v, "LegR", leg(226, 340, oil, boot, 46, 42, True, 60)); d.part(v, "LegL", leg(180, 340, oil, boot, 48, 44, False, 60))
        d.part(v, "ArmL", arm(254, 238, navy, skin, 40, 110, far=True)); d.part(v, "ArmR", arm(150, 238, navy, skin, 42, 110))
    # shoulders rounded over, as if over a rod
    body = [(138, 244), (164, 212), (224, 204, 1), (260, 226), (260, 300, 1), (262, 366, 1), (206, 374, 1), (146, 366, 1), (144, 300, 1)]
    bib = lambda q, a: q.shape(a, oil, ink=5, sh=[("#b45a2a", [(130, 260), (200, 260), (196, 390), (130, 390)])], extra=lambda: q.blot([(130, 250), (172, 260), (170, 390), (130, 390)]))
    d.part("F", "Body", lambda p: (coat(body, navy)(p), bib(p, [(168, 264, 1), (248, 260, 1), (262, 372, 1), (206, 380, 1), (146, 372, 1), (150, 310, 1)]), [(p.line(a, 13, (1, 1)), p.line(a, 7, (1, 1), oil)) for a in ([(172, 266), (176, 212)], [(244, 262), (242, 212)])]))
    d.part("B", "Body", lambda p: (coat(body, navy)(p), bib(p, [(150, 318, 1), (258, 314, 1), (262, 372, 1), (206, 380, 1), (146, 372, 1)]), [(p.line(a, 13, (1, 1)), p.line(a, 7, (1, 1), oil)) for a in ([(168, 318), (230, 212)], [(244, 316), (186, 212)])]))

    def hat(p):
        scalp(p, [(148, 104, 1), (146, 72), (166, 38, 1), (204, 28), (240, 42, 1), (256, 76), (254, 104, 1)], "#cf2a1e", "#ff6a48")
        p.shape([(142, 118, 1), (144, 90, 1), (202, 86), (260, 88, 1), (262, 114, 1), (202, 112)], "#cf2a1e", ink=5, extra=lambda: (p.blot([(130, 80), (168, 86), (168, 124), (130, 124)]), [p.line([(x, 90), (x, 110)], 4, (0.5, 0.5), "#7a1422") for x in (186, 204, 222, 240)]))

    def front(p):
        p.shape([(160, 220, 1), (166, 194), (240, 194), (252, 220, 1), (206, 238)], navy, ink=5, extra=lambda: p.blot([(150, 180), (186, 190), (186, 240), (150, 240)]))
        ear(p, 154, 146, skin); face(p, skin, eyes=((206, 138), (240, 136)), brow=(2, 0), mouth="", whites=False, nose=[(228, 124), (238, 122, 1), (264, 156, 1), (250, 166), (228, 164)])
        for a in ([(184, 138), (174, 134)], [(184, 142), (174, 146)]):
            p.line(a, 4, (1, 0))
        p.shape([(152, 158, 1), (176, 172), (214, 168), (252, 166, 1), (262, 180, 1), (254, 212), (240, 240, 1), (222, 230, 1), (208, 256, 1), (192, 230, 1), (168, 226, 1), (156, 196)], white, ink=5, sh=[("#7d6a98", [(140, 150), (196, 164), (196, 210), (206, 264), (140, 250)])], extra=lambda: (p.blot([(140, 150), (172, 164), (170, 200), (186, 250), (140, 240)]), p.line([(226, 184), (232, 206), (226, 226)], 4, (0, 0), "#7d6a98")))
        hat(p)
    d.part("F", "Head", front)
    d.part("B", "Head", lambda p: (p.shape([(152, 96), (150, 150), (170, 192), (210, 200), (246, 184), (256, 140), (250, 96)], skin, ink=5, extra=lambda: (p.blot([(140, 110), (262, 110), (256, 150, 1), (230, 176, 1), (204, 168, 1), (170, 176, 1), (140, 150)], white), p.blot([(140, 90), (184, 90), (180, 210), (140, 210)]))), p.shape([(158, 222, 1), (166, 190), (206, 198), (246, 188), (254, 220, 1), (206, 232)], navy, ink=5, extra=lambda: p.blot([(150, 180), (186, 190), (186, 240), (150, 240)])), hat(p)))
    return d


def gardener():
    d = Doll(19, 0.88, near=(150, 4), far=(252, 4), legs=(184, 222))
    skin, hair, cream, bib, wine, straw = "#e0a67c", "#9c8ab4", "#f2e0bc", "#3a7a3c", "#8a2a4a", "#f0b93c"
    for v in "FB":
        d.part(v, "LegR", leg(222, 384, "#4a3a5a", "#3f8a4a", 34, 32, True, 52)); d.part(v, "LegL", leg(184, 384, "#4a3a5a", "#3f8a4a", 34, 32, False, 52))
        d.part(v, "ArmL", arm(252, 236, cream, "#3a7a3c", 38, 108, far=True)); d.part(v, "ArmR", arm(150, 236, cream, "#3a7a3c", 40, 108))
    body = [(144, 228), (172, 206, 1), (234, 204, 1), (260, 228), (256, 300), (288, 430, 1), (206, 444, 1), (120, 430, 1), (150, 300)]

    def skirted(p):
        coat(body, cream)(p)
        p.shape([(150, 304, 1), (256, 300, 1), (290, 434, 1), (206, 448, 1), (118, 434, 1)], wine, ink=6, sh=[[(110, 290), (206, 300), (196, 450), (110, 450)]], hi=[(light(wine, 0.3), [(240, 312, 1), (254, 312, 1), (276, 400, 1), (256, 380, 1)])], extra=lambda: (p.blot([(100, 290), (172, 300), (156, 380), (166, 460), (100, 460)]), p.teeth([(170, 306), (156, 380), (164, 440)], (0.97, -0.2), 5, 34), p.line([(226, 340), (236, 430)], 5, (0, 0.6))))
    d.part("F", "Body", lambda p: (skirted(p), apron(168, 242, 250, 414, bib, 20)(p), p.shape([(184, 330, 1), (232, 328, 1), (236, 364, 1), (184, 368, 1)], light(bib, 0.15), ink=4), p.line([(200, 332), (194, 306)], 7, (1, 1)), p.line([(200, 332), (194, 306)], 3, (1, 1), "#e8eef4")))
    d.part("B", "Body", lambda p: (skirted(p), [(p.line(a, 12, (1, 1)), p.line(a, 6, (1, 1), bib)) for a in ([(150, 304), (206, 310), (256, 300)], [(172, 208), (244, 300)], [(236, 206), (160, 302)])]))

    def hat(p):
        p.shape([(86, 112, 1), (114, 92), (160, 84, 1), (206, 80), (256, 84, 1), (300, 92), (322, 110, 1), (270, 112), (206, 104), (140, 112)], straw, ink=6, sh=[("#a85a2a", [(80, 124), (150, 108), (206, 99), (270, 106), (330, 114), (260, 124)])], extra=lambda: (p.blot([(70, 130), (120, 90), (160, 80), (156, 120)]), p.teeth([(150, 86), (148, 110)], (1, 0), 3, 40)))
        scalp(p, [(150, 92, 1), (152, 52), (174, 30, 1), (208, 26), (242, 36, 1), (260, 60), (264, 90, 1), (206, 84)], straw, "#ffe28a")
        p.shape([(148, 96, 1), (150, 78, 1), (206, 70), (262, 76, 1), (264, 92, 1), (206, 86)], "#cf2a1e", ink=4.5, extra=lambda: p.blot([(140, 100), (174, 92), (174, 70), (140, 74)]))
    curls = lambda p: p.shape([(148, 100), (134, 130, 1), (144, 138), (138, 176, 1), (166, 170), (172, 104)], hair, ink=5, extra=lambda: p.blot([(130, 96), (158, 104), (156, 180), (130, 180)]))

    def front(p):
        stub(p, skin); curls(p); face(p, skin, [(152, 96), (154, 146), (164, 178, 1), (196, 204), (222, 202, 1), (242, 176), (252, 146, 1), (246, 126), (250, 104, 1), (236, 80), (180, 74)], brow=(0, 0), mouth="down", whites=False)
        for x, r in ((196, 15), (234, 12)):
            p.dot(x, 137, r + 3); p.dot(x, 137, r, "#ffc43c"); p.dot(x, 137, r - 4, "#3a2450"); p.blot([(x - 5, 144, 1), (x + 2, 127, 1), (x + 8, 131, 1), (x, 147, 1)], "#fff2c4")
        p.blot([(150, 100, 1), (252, 100, 1), (250, 118, 1), (200, 112), (152, 122, 1)], INK, 0.55); hat(p); p.dot(246, 78, 10); p.dot(246, 78, 7, "#fff3e0"); p.dot(246, 78, 3, "#ffc43c")
    d.part("F", "Head", front)
    d.part("B", "Head", lambda p: (stub(p, skin), p.shape([(146, 96), (138, 150, 1), (152, 184), (176, 178, 1), (204, 194), (232, 180, 1), (254, 186), (264, 146, 1), (256, 96)], hair, ink=5, extra=lambda: (p.blot([(130, 90), (186, 90), (172, 150), (180, 200), (130, 200)]), p.line([(214, 130), (218, 156), (212, 182)], 4, (0, 0)))), hat(p)))
    return d


def librarian():
    d = Doll(23, 1.08, near=(160, 0), far=(246, 0), legs=(188, 220))
    skin, hair, plum, gold = "#c98a5c", "#2e1c34", "#6e2a86", "#ffc43c"
    for v in "FB":
        d.part(v, "LegR", leg(220, 390, "#2c2038", "#8a4a2a", 28, 26, True, 48)); d.part(v, "LegL", leg(188, 390, "#2c2038", "#8a4a2a", 28, 26, False, 48))
        d.part(v, "ArmL", arm(246, 230, plum, skin, 32, 124, far=True)); d.part(v, "ArmR", arm(160, 230, plum, skin, 34, 124))
    # one long straight line, neck to hem
    body = [(156, 222), (180, 206, 1), (226, 204, 1), (252, 222), (244, 300, 1), (262, 436, 1), (206, 446, 1), (142, 436, 1), (160, 300, 1)]
    seam = lambda q: (q.line([(212, 214), (214, 320), (220, 450)], 9, (1, 1)), q.line([(212, 214), (214, 320), (220, 450)], 4, (1, 1), gold))
    d.part("F", "Body", lambda p: (coat(body, plum, teeth_w=28, then=seam)(p), p.shape([(172, 206, 1), (184, 196, 1), (212, 222, 1), (192, 240, 1)], "#f2e6cc", ink=4.5), p.shape([(232, 196, 1), (244, 206, 1), (234, 238, 1), (212, 222, 1)], "#f2e6cc", ink=4.5)))
    d.part("B", "Body", lambda p: coat(body, plum, teeth_w=28, then=lambda q: (q.line([(206, 330), (208, 450)], 6, (0, 1)), q.line([(150, 306), (204, 312), (256, 304)], 11, (1, 1)), q.line([(150, 306), (204, 312), (256, 304)], 5, (1, 1), gold)))(p))

    def bun(p):
        p.shape([(178, 62), (172, 30), (194, 8, 1), (222, 10), (240, 34, 1), (232, 62)], hair, ink=5.5, hi=[("#7a4f8e", [(214, 16, 1), (232, 34, 1), (226, 50, 1), (214, 36, 1)])], extra=lambda: p.blot([(160, 0), (196, 4), (190, 70), (160, 70)]))
    pin = lambda p: (p.line([(158, 24), (258, 48)], 11, (1, 0.5)), p.line([(160, 24.5), (254, 47)], 5, (1, 0.5), gold))

    def front(p):
        stub(p, skin); bun(p); ear(p, 158, 142, skin)
        face(p, skin, [(156, 92), (156, 144), (164, 182, 1), (194, 216, 1), (222, 212), (240, 180, 1), (250, 148, 1), (244, 126), (248, 100, 1), (232, 72), (184, 66)], eyes=((196, 132), (232, 130)), brow=(-5, 4), mouth="", nose=[(218, 120), (227, 118, 1), (246, 162, 1), (234, 170), (216, 167)])
        p.line([(202, 188), (218, 188), (234, 183)], 5, (0.2, 0.2), "#8a2c3c")
        for x in (194, 230):
            p.line([(x - 13, 147), (x - 9, 158), (x, 161), (x + 9, 157), (x + 12, 147)], 7, (1, 1)); p.line([(x - 13, 147), (x + 12, 147)], 7, (1, 1)); p.line([(x - 13, 147), (x - 9, 158), (x, 161), (x + 9, 157), (x + 12, 147)], 3, (1, 1), gold); p.line([(x - 13, 147), (x + 12, 147)], 3, (1, 1), gold)
        scalp(p, [(154, 140, 1), (146, 104), (160, 68, 1), (198, 50), (236, 60, 1), (256, 96), (252, 110, 1), (226, 80), (194, 88, 1), (168, 112)], hair, "#7a4f8e"); pin(p)
    d.part("F", "Head", front)
    d.part("B", "Head", lambda p: (stub(p, skin), p.shape([(160, 130), (166, 186), (204, 204), (240, 188), (248, 130)], skin, ink=5, extra=lambda: p.blot([(150, 120), (194, 120), (190, 210), (150, 210)])), scalp(p, [(158, 166, 1), (144, 110), (160, 66, 1), (200, 50), (238, 62, 1), (260, 108), (248, 164, 1), (206, 178)], hair, "#7a4f8e"), bun(p), pin(p)))
    return d


def shopkeeper():
    d = Doll(29, 0.95, near=(150, 0), far=(252, 0))
    skin, hair, cream, blue, navy = "#6a3620", "#c0431c", "#f6ead0", "#2f4f9c", "#33406e"
    for v in "FB":
        d.part(v, "LegR", leg(222, 344, navy, "#cf2a1e", 38, 30, True)); d.part(v, "LegL", leg(182, 344, navy, "#cf2a1e", 38, 30))
        d.part(v, "ArmL", arm(252, 232, cream, skin, 34, 114, far=True, bare=0.7)); d.part(v, "ArmR", arm(150, 232, cream, skin, 36, 114, bare=0.7))
    body = [(148, 222), (174, 204, 1), (232, 202, 1), (258, 222), (252, 300, 1), (256, 362, 1), (204, 370, 1), (150, 362, 1), (154, 300, 1)]
    d.part("F", "Body", lambda p: (coat(body, cream)(p), apron(170, 242, 244, 384, blue, 12)(p), [p.line([(196, y), (238, y - 2)], 4, (0.6, 0.6), "#a8c0f0") for y in (300, 318, 336)], p.shape([(210, 222, 1), (184, 208, 1), (184, 236, 1)], "#cf2a1e", ink=4.5), p.shape([(210, 222, 1), (238, 206, 1), (238, 234, 1)], "#cf2a1e", ink=4.5)))
    d.part("B", "Body", lambda p: coat(body, cream, then=lambda q: [(q.line(a, 13, (1, 1)), q.line(a, 6, (1, 1), blue)) for a in ([(144, 312), (204, 318), (260, 308)], [(174, 204), (240, 310)], [(232, 204), (164, 312)])])(p))
    cloud = [(146, 150, 1), (126, 134), (124, 108, 1), (112, 84), (128, 60, 1), (134, 36), (162, 32, 1), (178, 12), (206, 18, 1), (232, 8), (250, 28, 1), (276, 34), (280, 62, 1), (294, 86), (276, 112, 1), (268, 132)]

    def front(p):
        scalp(p, cloud + [(240, 120)], hair, "#f07a34"); stub(p, skin); ear(p, 152, 146, skin)
        face(p, skin, eyes=((194, 136), (234, 133)), brow=(-7, 3), mouth="grin", size=1.15)
        p.shape([(150, 130, 1), (152, 96), (176, 72), (214, 66), (246, 84), (258, 116, 1), (236, 92, 1), (214, 102, 1), (190, 90, 1), (172, 108, 1)], hair, ink=0); p.line([(152, 130), (172, 108, 1), (190, 90, 1), (214, 102, 1), (236, 92, 1), (258, 116)], 5, (0.4, 0.4))
        for a in ([(180, 56), (192, 44), (206, 50)], [(224, 48), (238, 40), (252, 50)], [(250, 78), (264, 74), (272, 86)]):
            p.line(a, 5, (0, 0))
    d.part("F", "Head", front)
    d.part("B", "Head", lambda p: (stub(p, skin), scalp(p, cloud[:-1] + [(272, 140), (254, 160, 1), (236, 176), (206, 172, 1), (180, 182), (164, 162, 1)], hair, "#f07a34"), [p.line(a, 5, (0, 0)) for a in ([(178, 54), (190, 42), (204, 48)], [(244, 120), (258, 108), (272, 118)], [(226, 38), (238, 32), (250, 40)], [(236, 76), (248, 68), (260, 76)])]))
    return d


def robot():
    d = Doll(31, 1.0, hip=378, near=(128, 6), far=(276, 6), legs=(176, 232), neck=(204, 214))
    tin, hi, rust, brass, steel, red = "#5fa598", "#a8dcc4", "#b04f22", "#d8932c", "#5a5068", "#cf2a1e"

    def foot(x, far):
        def draw(p):
            c = shade(steel, 0.3) if far else steel
            p.line([(x, 360), (x, 446)], 26, (1, 1)); p.line([(x + 1, 360), (x + 1, 446)], 16, (1, 1), c); [p.line([(x - 10, y), (x + 11, y - 1)], 5, (1, 1)) for y in (392, 408, 424)]
            p.shape([(x - 26, 490, 1), (x - 24, 458, 1), (x + 4, 444), (x + 34, 462), (x + 44, 490, 1)], shade(tin, 0.3) if far else tin, ink=5.5, hi=[(hi, [(x + 8, 450, 1), (x + 30, 464, 1), (x + 36, 480, 1), (x + 16, 468, 1)])], extra=lambda: p.blot([(x - 40, 440), (x - 6, 440), (x - 8, 500), (x - 40, 500)]))
        return draw

    def limb(x, far, staff=False):
        def draw(p):
            c = shade(steel, 0.3) if far else steel
            if staff:
                p.line([(x + 14, 170), (x + 8, 486)], 15, (1, 1)); p.line([(x + 14, 172), (x + 8, 484)], 8, (1, 1), "#a8632c")
                p.shape([(x - 14, 150, 1), (x + 30, 146, 1), (x + 30, 178, 1), (x - 20, 186, 1)], "#b8c4d8", ink=5, hi=[("#f4faff", [(x + 6, 150, 1), (x + 28, 149, 1), (x + 28, 162, 1)])], extra=lambda: p.blot([(x - 30, 140), (x - 6, 146), (x - 10, 190), (x - 30, 190)]))
            p.line([(x, 236), (x - 4, 290), (x + 4, 338)], 25, (1, 1)); p.line([(x + 1, 236), (x - 3, 290), (x + 5, 338)], 15, (1, 1), c); [p.line([(x - 14, y), (x + 10, y - 2)], 5, (1, 1)) for y in (268, 284, 300, 316)]
            p.dot(x, 236, 24); p.dot(x, 236, 19, shade(tin, 0.3) if far else tin); p.blot([(x - 20, 222), (x - 4, 218), (x - 6, 252), (x - 20, 250)]); p.blot([(x + 2, 222, 1), (x + 14, 228, 1), (x + 12, 238)], hi)
            p.shape([(x - 14, 332, 1), (x + 20, 330, 1), (x + 26, 352), (x + 14, 372, 1), (x - 2, 358, 1), (x - 12, 372, 1), (x - 20, 350)], brass, ink=5, extra=lambda: p.blot([(x - 30, 326), (x - 4, 330), (x - 6, 380), (x - 30, 380)]))
        return draw
    for v in "FB":
        d.part(v, "LegR", foot(232, True)); d.part(v, "LegL", foot(176, False)); d.part(v, "ArmL", limb(276, True)); d.part(v, "ArmR", limb(128, False, True))
    body = [(132, 232), (164, 210, 1), (242, 208, 1), (274, 230), (288, 310), (276, 384, 1), (206, 394), (132, 384, 1), (118, 310)]

    def patches(p):
        p.blot([(246, 340, 1), (270, 330), (292, 350, 1), (280, 390), (250, 388, 1)], rust); p.blot([(196, 352), (214, 346), (222, 368, 1), (204, 380)], rust); p.line([(116, 330), (206, 342), (290, 328)], 6, (0.8, 0.8))

    def front(p):
        coat(body, tin, then=patches)(p); p.dot(234, 290, 26); p.dot(234, 290, 21, brass); p.dot(234, 290, 15, "#f6e6c0"); p.line([(234, 292), (224, 280)], 5, (1, 0.2), red)
        p.shape([(152, 232, 1), (156, 208, 1), (206, 222), (254, 206, 1), (260, 228, 1), (206, 248)], red, ink=5.5, hi=[("#ff6a48", [(232, 218, 1), (252, 212, 1), (256, 228, 1), (236, 236, 1)])], extra=lambda: p.blot([(140, 200), (178, 212), (180, 250), (140, 244)]))
        p.shape([(160, 238, 1), (190, 246, 1), (186, 300), (194, 356, 1), (168, 346, 1), (148, 362, 1), (156, 300)], red, ink=5.5, extra=lambda: p.blot([(140, 236), (168, 240), (164, 300), (168, 370), (140, 370)]))

    def back(p):
        coat(body, tin, then=patches)(p); p.shape([(176, 276, 1), (244, 274, 1), (246, 332, 1), (176, 336, 1)], shade(tin, 0.2), ink=5); [p.line([(188, y), (234, y - 1)], 5, (0.8, 0.8)) for y in (290, 304, 318)]
        p.shape([(152, 232, 1), (156, 208, 1), (206, 214), (254, 206, 1), (260, 228, 1), (206, 242)], red, ink=5.5, extra=lambda: p.blot([(140, 200), (178, 206), (180, 250), (140, 244)]))

    def tin_head(p, front):
        p.line([(196, 62), (204, 40), (186, 26), (198, 4)], 11, (1, 1)); p.line([(196, 62), (204, 40), (186, 26), (198, 4)], 4, (1, 1), "#c8a8a0"); p.dot(198, 4, 12); p.dot(199, 3, 8, "#ff4a30")
        p.shape([(122, 122, 1), (114, 138), (116, 164), (126, 176, 1), (144, 170), (144, 128)], brass, ink=5, extra=lambda: p.blot([(106, 116), (130, 122), (128, 180), (106, 180)]))
        def planes():
            p.blot([(120, 50), (168, 60), (158, 120), (166, 210), (120, 214)]); p.teeth([(162, 74), (157, 130), (164, 200)], (0.98, 0), 5, 30, seed=2); p.blot([(232, 66, 1), (262, 80, 1), (270, 100, 1), (246, 92, 1)], hi); p.blot([(244, 180, 1), (270, 168), (284, 186, 1), (262, 210, 1), (242, 208)], rust); p.line([(136, 96), (206, 88), (278, 96)], 6, (0.9, 0.9))
        p.shape([(136, 96, 1), (142, 72, 1), (184, 60), (232, 60), (268, 74, 1), (278, 98, 1), (278, 156), (270, 200, 1), (206, 214), (142, 200, 1), (134, 154)], tin, ink=6, sh=[[(120, 50), (196, 60), (186, 130), (196, 220), (120, 220)]], extra=planes)
        if not front:
            p.shape([(186, 120, 1), (240, 118, 1), (242, 160, 1), (186, 162, 1)], shade(tin, 0.25), ink=5); p.dot(236, 140, 5); return
        for x, y, r in ((190, 136, 27), (244, 134, 21)):
            p.dot(x, y, r + 7); p.dot(x, y, r + 3, brass); p.dot(x, y, r - 1); p.dot(x, y, r - 4, "#ffb81c"); p.blot([(x - r + 5, y - r * 0.5), (x, y - r * 0.9), (x + r * 0.8, y - r * 0.4, 1), (x, y - r * 0.35), (x - r * 0.9, y - r * 0.1, 1)], "#a8481c"); p.dot(x + 4, y + 3, r * 0.30); p.blot([(x + r * 0.25, y - r * 0.3, 1), (x + r * 0.62, y - r * 0.1, 1), (x + r * 0.4, y + r * 0.1)], "#fffbe0")
        p.shape([(152, 116, 1), (158, 94, 1), (194, 92), (220, 108, 1), (216, 118, 1), (190, 104)], "#4a3a52", ink=4.5); p.shape([(228, 114, 1), (230, 102, 1), (252, 86), (280, 90, 1), (280, 104, 1), (254, 100)], "#4a3a52", ink=4.5)
        p.shape([(222, 166, 1), (196, 166), (168, 182), (136, 176, 1), (150, 204), (190, 206), (222, 188, 1), (248, 204), (284, 200), (302, 168, 1), (276, 180), (246, 164)], brass, ink=5.5, hi=[("#ffd468", [(238, 168, 1), (264, 182, 1), (290, 180, 1), (262, 192)])], extra=lambda: p.blot([(130, 170), (164, 186), (180, 212), (130, 212)])); p.line([(210, 176), (186, 186), (168, 200)], 4, (0.5, 0)); p.line([(234, 176), (254, 186), (272, 192)], 4, (0.5, 0)); p.dot(224, 162, 10); p.dot(224, 162, 6.5, "#d8502a")
    d.part("F", "Body", front); d.part("B", "Body", back); d.part("F", "Head", lambda p: tin_head(p, True)); d.part("B", "Head", lambda p: tin_head(p, False))
    return d


def hen():
    d = Doll(41, 1.0, hip=440, legs=(196, 212), neck=(236, 396))
    white, comb, leg_c = "#f6ead0", "#cf2a1e", "#f0a024"
    for n, x in (("LegR", 214), ("LegL", 196)):
        d.part("F", n, lambda p, x=x: (p.line([(x, 436), (x + 2, 478)], 9, (1, 1)), p.line([(x, 436), (x + 2, 478)], 4, (1, 1), leg_c), p.shape([(x - 7, 484, 1), (x + 2, 472, 1), (x + 20, 482, 1), (x + 18, 489, 1), (x - 8, 490, 1)], leg_c, ink=3.5)), 3.5)
    d.part("F", "Body", lambda p: (p.shape([(248, 388), (258, 420), (236, 452, 1), (190, 458), (152, 432, 1), (128, 412, 1), (140, 404, 1), (118, 388, 1), (138, 382, 1), (126, 362, 1), (156, 372), (184, 404), (220, 396)], white, ink=5, sh=[("#a07c96", [(110, 350), (170, 380), (176, 420), (240, 462), (110, 470)])], extra=lambda: p.blot([(110, 380), (146, 404), (160, 436), (200, 464), (110, 470)])),
                                   p.shape([(178, 404, 1), (212, 406), (232, 424, 1), (214, 440, 1), (196, 434, 1), (184, 440, 1), (174, 424)], "#e0cfae", ink=4)), 4)
    d.part("F", "Head", lambda p: (p.shape([(238, 356, 1), (232, 342, 1), (244, 346, 1), (248, 334, 1), (256, 346, 1), (266, 342, 1), (264, 360, 1)], comb, ink=4), p.shape([(228, 402, 1), (232, 364), (252, 352), (270, 366), (268, 386), (258, 404, 1)], white, ink=4.5, extra=lambda: p.blot([(220, 350), (238, 366), (238, 410), (220, 410)])),
                                   p.shape([(268, 368, 1), (290, 376, 1), (268, 382, 1)], leg_c, ink=3.5), p.shape([(262, 384), (270, 388), (266, 402), (258, 396)], comb, ink=3.5), p.dot(258, 370, 4.5), p.dot(259.5, 368.5, 1.5, "#ffffff")), 4)
    return d


def goat():
    d = Doll(43, 1.0, hip=424, legs=(160, 246), neck=(252, 372))
    d.pivot.update({"LegBL": (176, 424), "LegBR": (232, 424)})
    coat_c, dark, horn = "#ead8b8", "#5a3a4a", "#b08a5a"

    def hoofed(x, far):
        c = shade(coat_c, 0.35) if far else coat_c
        return lambda p: p.shape([(x - 12, 410, 1), (x + 12, 410, 1), (x + 8, 452), (x + 10, 490, 1), (x - 8, 490, 1), (x - 7, 452)], c, ink=4.5, extra=lambda: (p.blot([(x - 20, 404), (x - 4, 404), (x - 2, 494), (x - 20, 494)]), p.blot([(x - 20, 474, 1), (x + 20, 474, 1), (x + 20, 494, 1), (x - 20, 494, 1)], dark)))
    for n, x, far in (("LegBL", 178, True), ("LegR", 250, True), ("LegL", 160, False), ("LegBR", 232, False)):
        d.part("F", n, hoofed(x, far), 4)
    d.part("F", "Body", lambda p: p.shape([(140, 372), (128, 352, 1), (150, 362), (200, 364), (250, 352, 1), (272, 376), (268, 412), (252, 432, 1), (236, 424, 1), (214, 440, 1), (198, 428, 1), (176, 440, 1), (150, 430), (134, 404)], coat_c, ink=5.5, sh=[("#a07c96", [(110, 340), (170, 370), (180, 410), (270, 426), (260, 450), (110, 450)])],
                                          extra=lambda: (p.blot([(110, 350), (150, 372), (152, 410), (200, 444), (110, 450)]), p.blot([(186, 356), (222, 358), (226, 386, 1), (206, 398), (184, 384)], dark), p.teeth([(148, 372), (152, 410), (180, 438)], (0.96, -0.2), 4, 24))), 4.5)
    d.part("F", "Head", lambda p: (p.shape([(258, 306, 1), (244, 276), (250, 252, 1), (262, 276), (276, 302, 1)], horn, ink=4), p.shape([(242, 384, 1), (246, 330), (262, 304, 1), (284, 306), (318, 338), (322, 356, 1), (304, 366), (284, 362), (276, 388, 1)], coat_c, ink=5, extra=lambda: (p.blot([(230, 300), (256, 312), (256, 392), (230, 392)]), p.blot([(292, 316), (326, 340), (326, 368), (304, 368), (300, 340)], dark))),
                                   p.shape([(262, 318, 1), (232, 322), (218, 338, 1), (244, 340)], shade(coat_c, 0.2), ink=4), p.shape([(296, 364, 1), (312, 364, 1), (302, 392, 1)], coat_c, ink=4), p.blot([(276, 322), (290, 324), (288, 334), (276, 332)], "#ffc43c"), p.line([(276, 328), (290, 329)], 4, (1, 1)), p.line([(274, 318), (292, 321)], 4, (0.5, 0.5))), 4.5)
    return d


METAL = ["#948ea0", "#dc8240", "#bcd0ec", "#ffca3e"]


def tool(kind, tier):
    """Drawn with the grip at (200, 300), reaching forward and down from the hand."""
    m = METAL[tier]
    wood = "#a8632c"
    shine = light(m, 0.55)
    p = Pad(W, H, 2, 51 + tier)
    p.c.translate(200 + LEFT, 300 + TOP)
    tilt = {"rod": -38, "can": 0}.get(kind, 50)
    p.c.rotate(tilt)

    def handle(a, b, w=15):
        p.line([(a, 0), (b, 0)], w, (1, 1)); p.line([(a, 0), (b, 0)], w - 8, (1, 1), wood); p.line([(a + 6, 2.5), (b - 6, 2.5)], 3, (0.5, 0.5), shade(wood, 0.5))
    if kind == "sickle":
        handle(-16, 34)
        p.shape([(30, -8, 1), (62, -34), (104, -32), (132, 2), (124, 46, 1), (112, 14), (88, -8), (62, -8), (40, 8, 1)], m, ink=5, hi=[(shine, [(64, -28, 1), (104, -26, 1), (126, 6, 1), (104, -14)])])
    elif kind == "axe":
        handle(-26, 138)
        p.shape([(104, -14, 1), (136, -14, 1), (138, 10, 1), (152, 46, 1), (122, 54), (92, 46, 1), (104, 10, 1)], m, ink=5, hi=[(shine, [(94, 40, 1), (150, 40, 1), (154, 52, 1), (122, 60), (90, 52, 1)])])
    elif kind == "pick":
        handle(-26, 132)
        p.shape([(112, -56, 1), (134, -24), (140, 0), (134, 26), (110, 62, 1), (118, 24), (120, 0), (118, -24)], m, ink=5, hi=[(shine, [(128, -22, 1), (136, 0), (130, 22, 1), (128, 0)])])
    elif kind == "hoe":
        handle(-34, 146)
        p.shape([(132, -8, 1), (150, -8, 1), (156, 16), (154, 48, 1), (126, 52, 1), (138, 18)], m, ink=5, hi=[(shine, [(128, 42, 1), (154, 38, 1), (156, 50, 1), (126, 54, 1)])])
    elif kind == "rod":
        handle(-30, 24, 17); p.dot(34, 9, 11); p.dot(34, 9, 6.5, m)
        p.line([(24, 0), (130, -6), (232, 10)], 8, (1, 0.5)); p.line([(24, 0), (130, -6), (232, 10)], 3, (1, 0.5), m if tier else wood)
    elif kind == "can":
        # it used to fly. One rotor still turns when it is pleased
        p.line([(-16, 34), (-20, 4), (4, -4), (22, 8), (20, 34)], 12, (1, 1)); p.line([(-16, 34), (-20, 4), (4, -4), (22, 8), (20, 34)], 5, (1, 1), shade(m, 0.3))
        p.shape([(24, 60, 1), (64, 36, 1), (72, 44, 1), (30, 84, 1)], m, ink=5); p.shape([(56, 30, 1), (78, 22, 1), (88, 46, 1), (72, 56, 1)], m, ink=5, hi=[(shine, [(74, 24, 1), (80, 24, 1), (88, 44, 1), (82, 46, 1)])])
        p.shape([(-34, 34, 1), (28, 32, 1), (34, 84, 1), (-36, 86, 1)], m, ink=5.5, sh=[[(-50, 30), (-6, 30), (-8, 90), (-50, 90)]], hi=[(shine, [(12, 38, 1), (24, 38, 1), (28, 66, 1), (16, 62, 1)])], extra=lambda: p.blot([(-50, 26), (-22, 30), (-22, 92), (-50, 92)]))
        p.dot(4, 58, 8); p.dot(4, 58, 4.5, "#6ff2ff")
    return p.finish(4.5, RIM, 3.5, grain=0.03)


# degrees: near arm, far arm, body lean, head, near leg, far leg
POSE = {
    "newcomer": (6, -10, 1, -2, 4, -5), "baker": (16, -18, -2, 3, 3, -4), "carpenter": (10, -12, -1, 1, 6, -7), "smith": (9, -12, 3, 7, 5, -5),
    "cook": (18, -20, -5, -4, 5, -6), "fisher": (2, -6, 7, 4, 3, -4), "gardener": (8, -12, 5, -4, 2, -3), "librarian": (-4, 2, -2, 5, 1, -2),
    "shopkeeper": (20, -24, 4, -6, 5, -7), "robot": (4, -14, 2, -2, 3, -4),
    "hen": (0, 0, 0, 0, 0, 0), "goat": (0, 0, 0, 0, 0, 0),
}
CAST = {"newcomer": newcomer, "baker": baker, "carpenter": carpenter, "smith": smith, "cook": cook, "fisher": fisher, "gardener": gardener, "librarian": librarian, "shopkeeper": shopkeeper, "robot": robot, "hen": hen, "goat": goat}
ORDER = ["ArmL", "LegBL", "LegR", "LegL", "LegBR", "Body", "Head", "ArmR"]


def turn(im, deg, pin):
    return im.rotate(-deg, Image.BICUBIC, center=pin)


def stand(d, view, pose=(0, 0, 0, 0, 0, 0), walk=0.0):
    """Puts the parts together the way the game does, for looking at."""
    a = dict(zip(("ArmR", "ArmL", "Body", "Head", "LegL", "LegR"), pose))
    a["LegL"] += walk; a["LegR"] -= walk; a["ArmR"] -= walk * 0.8; a["ArmL"] += walk * 0.8
    im = Image.new("RGBA", (W, H))
    for n in ORDER:
        if view + n not in d.parts:
            continue
        q = turn(d.parts[view + n], a.get(n, 0), d.pin(n))
        if n in ("ArmL", "ArmR", "Head"):
            q = turn(q, a["Body"], d.pin("Body"))
        im.alpha_composite(q)
    return im


if __name__ == "__main__":
    ids = sys.argv[2:] or list(CAST)
    sheet = Image.new("RGBA", (len(ids) * 260, 2 * 420 + 130), "#b5604e")
    for i, n in enumerate(ids):
        d = CAST[n]()
        for j, v in enumerate("FB"):
            im = stand(d, v, POSE[n], 0 if v == "F" else 24)
            sheet.alpha_composite(im.resize((280, 420), Image.LANCZOS), (max(0, i * 260 - 10), j * 420))
            sheet.alpha_composite(stand(d, v, POSE[n]).resize((87, 130), Image.LANCZOS), (i * 260 + 20 + j * 110, 840))
    sheet.convert("RGB").save(f"{sys.argv[1]}/figures.png")
