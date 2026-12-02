# Drawings for every icon on the page (BXI in the customizer). Edit or add an icon here, run it, and paste icons.json into BXI.
"""Boxedables flat game icons: thick dark outline, top shine, darker lower half, white gloss, soft shadow.
Every icon is drawn on a 0..100 grid (viewBox -4 -4 108 108). Run: python3 set.py -> icons.json + sheet.html"""
import json, math, os

INK = '#0B3B38'
_n = [0]
def nid():
    _n[0] += 1; return 'k%d' % _n[0]

def fill(el, attrs):
    return el.replace('/>', ' ' + attrs + '/>', 1)

def part(shape, col, split, gloss=None, inner=3.2):
    """A filled piece: base color, lighter rim along its top edge, darker lower part, optional gloss, inner outline."""
    base, dark, light = col
    i = nid()
    o = '<clipPath id="%s">%s</clipPath>' % (i, shape)
    o += fill(shape, 'fill="%s"' % base)
    o += '<g clip-path="url(#%s)">' % i
    o += fill(shape, 'fill="%s"' % light)
    o += '<g transform="translate(0 3.5)">' + fill(shape, 'fill="%s"' % base) + '</g>'
    o += '<rect x="-10" y="%s" width="130" height="130" fill="%s"/>' % (split, dark)
    o += '</g>'
    if gloss: o += gloss
    o += fill(shape, 'fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"' % (INK, inner))
    return o

def back(*shapes, w=10):
    return ''.join(fill(s, 'fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"' % (INK, INK, w)) for s in shapes)

def gl(x, y, w, h, rot=0, op=0.85):
    r = min(w, h) / 2
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#FFFFFF" opacity="%s" transform="rotate(%s %s %s)"/>' % (x, y, w, h, r, op, rot, x + w / 2, y + h / 2)

def shadow(cx=50, cy=94, rx=30):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="4.5" fill="%s" opacity="0.26"/>' % (cx, cy, rx, INK)

def tube(d, col, ink=15, w=7, hi=True, cap='round'):
    s = '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"/>' % (d, INK, ink, cap)
    s += '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"/>' % (d, col[0], w, cap)
    if hi: s += '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity=".9" transform="translate(-0.8 -1.2)"/>' % (d, col[2], max(1.6, w * 0.28))
    return s

def line(x1, y1, x2, y2, w=3, c=INK, op=1):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"/>' % (x1, y1, x2, y2, c, w, op)

def dot(cx, cy, r, c, stroke=None, sw=3):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (cx, cy, r, c, (' stroke="%s" stroke-width="%s"' % (stroke, sw)) if stroke else '')

def star(cx, cy, R, r, n=5, rot=0):
    pts = []
    for k in range(2 * n):
        a = -math.pi / 2 + k * math.pi / n + math.radians(rot); rr = R if k % 2 == 0 else r
        pts.append('%.1f,%.1f' % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return '<polygon points="%s"/>' % ' '.join(pts)

def C(el, col, sw=3):   # a small flat piece: one color with an outline (for details)
    return fill(el, 'fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"' % (col, INK, sw))

def F(el, col):   # a flat piece with no outline
    return fill(el, 'fill="%s"' % col)

def svg(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 108 108">%s</svg>' % body

R = lambda x, y, w, h, r=4, t='': '<rect x="%s" y="%s" width="%s" height="%s" rx="%s"%s/>' % (x, y, w, h, r, (' transform="%s"' % t) if t else '')
P = lambda d, t='': '<path d="%s"%s/>' % (d, (' transform="%s"' % t) if t else '')
CI = lambda cx, cy, r: '<circle cx="%s" cy="%s" r="%s"/>' % (cx, cy, r)
EL = lambda cx, cy, rx, ry, t='': '<ellipse cx="%s" cy="%s" rx="%s" ry="%s"%s/>' % (cx, cy, rx, ry, (' transform="%s"' % t) if t else '')

GOLD = ('#FFC62E', '#F29A00', '#FFE98A')
TEAL = ('#2FC4B8', '#01948C', '#8DEDE4')
PINK = ('#FF6FA8', '#E0407F', '#FFB3D1')
RED = ('#FF5C6E', '#D9304A', '#FFA9B3')
GREY = ('#D9E1E4', '#A9B6BB', '#FFFFFF')
DARK = ('#3A4A50', '#253238', '#5E7078')
YEL = ('#FFD93A', '#F2A900', '#FFF1A0')
BLUE = ('#4FB3FF', '#1E6FD9', '#B5E0FF')
PURP = ('#9B6BFF', '#6D3FE0', '#CDB5FF')
GREEN = ('#5BE07A', '#1E9E4A', '#B6F5C4')
ORNG = ('#FF9A3D', '#E0650A', '#FFCB99')
WOOD = ('#D99A55', '#A8662A', '#F2C48E')
WHITE = ('#FFFFFF', '#DCE5E8', '#FFFFFF')
SKY = ('#6EC6FF', '#2E8FE0', '#C2E8FF')
MINT = ('#64D6B3', '#2FA886', '#B5F0DD')
BRIGHT = [RED, YEL, GREEN, TEAL, BLUE, PURP, ORNG, PINK]
INSIDE_C = {TEAL[0]: '#0A5F59', YEL[0]: '#9A6A00', PINK[0]: '#9C2A58'}

I = {}
def icon(f):
    I[f.__name__.rstrip('_')] = svg(f()); return f

# ---------- shared drawings ----------
def bxbox(x, y, w, h, col, tag=True, front=True, plate=False):
    """The Boxedables box: an open-top tray seen from above-front, the latch on the front top edge, the white name strip on the front."""
    d = w * 0.2; t = h * 0.44; fw = w - d
    A, Bp, Cp, D = (x, y + t), (x + d, y), (x + w, y), (x + fw, y + t)
    pts = lambda P_: ' '.join('%.1f,%.1f' % p for p in P_)
    top = '<polygon points="%s"/>' % pts((A, Bp, Cp, D))
    side = '<polygon points="%s"/>' % pts((D, Cp, (x + w, y + h - t), (x + fw, y + h)))
    fr = R(x, y + t, fw, h - t, 2.5)
    o = back(top, side, fr)
    o += C(side, col[1], 3)
    o += C(top, col[2], 3)
    # the opening: inner walls, then the floor
    cx, cy = x + w / 2, y + t / 2
    k = 0.78; inner = [(cx + (px - cx) * k, cy + (py - cy) * k) for px, py in (A, Bp, Cp, D)]
    ip = '<polygon points="%s"/>' % pts(inner)
    i_ = nid()
    o += '<clipPath id="%s">%s</clipPath>' % (i_, ip)
    o += fill(ip, 'fill="%s"' % col[1])
    o += '<g clip-path="url(#%s)"><g transform="translate(%.1f %.1f)">%s</g></g>' % (i_, -w * 0.03, t * 0.38, fill(ip, 'fill="%s"' % INSIDE_C.get(col[0], '#0B4A46')))
    o += fill(ip, 'fill="none" stroke="%s" stroke-width="2.6" stroke-linejoin="round"' % INK)
    o += part(fr, col, y + t + (h - t) * 0.72, gl(x + fw * 0.06, y + t + (h - t) * 0.12, fw * 0.28, (h - t) * 0.09))
    if plate:
        o += C(R(x + fw * 0.2, y + t + (h - t) * 0.28, fw * 0.6, (h - t) * 0.42, 3), '#FFFFFF', 2.6)
        o += C(R(x + fw * 0.27, y + t + (h - t) * 0.38, fw * 0.18, (h - t) * 0.22, 1.5), YEL[0], 2) + line(x + fw * 0.5, y + t + (h - t) * 0.44, x + fw * 0.72, y + t + (h - t) * 0.44, 2.4, TEAL[1]) + line(x + fw * 0.5, y + t + (h - t) * 0.56, x + fw * 0.66, y + t + (h - t) * 0.56, 2.4, TEAL[1])
    elif tag:
        o += C(R(x + fw * 0.14, y + t + (h - t) * 0.5, fw * 0.62, (h - t) * 0.16, (h - t) * 0.08), '#FFFFFF', 2.6)
    if front and not plate:   # the latch
        lw = fw * 0.15
        o += C(R(x + fw * 0.2, y + t - (h - t) * 0.08, lw, (h - t) * 0.3, 2), DARK[1], 2.6)
    return o

def bxbox_round(x, y, w, h, col, tag=True, front=True):
    """The rounded Boxedables box: same view as bxbox, but soft corners (front curves into the side, rounded rim)."""
    r = w * 0.085
    X, Y, W, H = x + r, y + r, w - 2 * r, h - 2 * r
    d = W * 0.2; t = H * 0.44; fw = W - d
    pts = lambda P_: ' '.join('%.1f,%.1f' % p for p in P_)
    sil = pts(((X, Y + t), (X + d, Y), (X + W, Y), (X + W, Y + H - t), (X + fw, Y + H), (X, Y + H)))
    rj = lambda c, sw: 'fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"' % (c, c, sw)
    gid, cid, tid = nid(), nid(), nid()
    o = '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"/>' % (sil, INK, INK, 2 * r + 10)
    # body: front color turning softly into the darker side around the rounded corner
    o += '<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="0" x2="%.1f" y2="0"><stop offset="0" stop-color="%s"/><stop offset=".45" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (gid, X + fw - r * 1.6, X + fw + r * 1.4, col[0], col[0], col[1])
    o += '<polygon points="%s" %s/>' % (sil, rj('url(#%s)' % gid, 2 * r))
    o += '<clipPath id="%s"><polygon points="%s" stroke="#000" stroke-width="%.1f" stroke-linejoin="round"/></clipPath>' % (cid, sil, 2 * r)
    o += '<g clip-path="url(#%s)"><rect x="-10" y="%.1f" width="130" height="60" fill="%s" opacity=".45"/></g>' % (cid, Y + t + (H - t) * 0.78 + r, col[1])
    # top rim, clipped to above the front and side top edges
    o += '<clipPath id="%s"><polygon points="%s"/></clipPath>' % (tid, pts(((-10, -10), (120, -10), (120, Y), (X + W, Y), (X + fw, Y + t), (-10, Y + t))))
    o += '<g clip-path="url(#%s)"><polygon points="%s" %s/></g>' % (tid, pts(((X, Y + t), (X + d, Y), (X + W, Y), (X + fw, Y + t))), rj(col[2], 2 * r))
    # the opening
    cx, cy = X + W / 2 + r * 0.1, Y + t / 2
    k = 0.74; inner = pts([(cx + (px - cx) * k, cy + (py - cy) * k) for px, py in ((X, Y + t), (X + d, Y), (X + W, Y), (X + fw, Y + t))])
    i_ = nid()
    o += '<clipPath id="%s"><polygon points="%s" stroke="#000" stroke-width="%.1f" stroke-linejoin="round"/></clipPath>' % (i_, inner, r * 1.2)
    o += '<polygon points="%s" %s/>' % (inner, rj(col[1], r * 1.2))
    o += '<g clip-path="url(#%s)"><polygon points="%s" transform="translate(%.1f %.1f)" %s/></g>' % (i_, inner, -w * 0.03, t * 0.38, rj(INSIDE_C.get(col[0], '#0B4A46'), r * 1.2))
    o += '<polygon points="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" opacity="0"/>' % (inner, INK, r * 1.2 + 2.6)
    o += '<polygon points="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linejoin="round" transform="translate(0 0)"/>' % (pts([(cx + (px - cx) * (k + 0.05), cy + (py - cy) * (k + 0.07)) for px, py in ((X, Y + t), (X + d, Y), (X + W, Y), (X + fw, Y + t))]), INK)
    # rim line along the front top edge, curving round the corner
    o += '<path d="M%.1f %.1f H%.1f Q%.1f %.1f %.1f %.1f L%.1f %.1f" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (
        X - r * 0.6, Y + t + r * 0.15, X + fw - r * 0.4, X + fw + r * 0.9, Y + t + r * 0.15, X + fw + r * 1.3, Y + t - r * 0.75, X + W + r * 0.3, Y + r * 0.2, INK)
    o += gl(X + fw * 0.02, Y + t + r * 0.9, fw * 0.3, (H - t) * 0.08)
    if tag:
        o += C(R(X + fw * 0.12, Y + t + (H - t) * 0.5, fw * 0.62, (H - t) * 0.17, (H - t) * 0.085), '#FFFFFF', 2.6)
    if front:
        o += C(R(X + fw * 0.18, Y + t - (H - t) * 0.06, fw * 0.16, (H - t) * 0.32, 2.5), DARK[1], 2.6)
    return o

def slash():
    return tube('M18 18 L82 82', RED, 15, 8)

def arrow_up(cx, top, w, h, col):
    hw, sw = w / 2, w * 0.22
    d = 'M%s %s L%s %s H%s V%s H%s V%s H%s Z' % (cx, top, cx + hw, top + h * 0.48, cx + sw, top + h, cx - sw, top + h * 0.48, cx - hw)
    s = P(d)
    return back(s) + part(s, col, top + h * 0.72, gl(cx - sw + 2, top + h * 0.5, 4, h * 0.3))

def bookcase(stuff):
    o = shadow(rx=36)
    case = R(12, 8, 76, 82, 6)
    o += back(case) + part(case, WOOD, 70)
    for y in (16, 52):
        o += C(R(20, y, 60, 28, 3), '#7A4A1E', 3)
        o += '<rect x="22" y="%s" width="56" height="7" fill="#5E3814" opacity=".55"/>' % (y + 1.5)
    o += gl(15, 11, 22, 3.5)
    o += stuff
    return o

def curved_arrow(col):   # an arrow curving back to the left (undo / reply)
    body = P('M30 18 L8 40 L30 62 V50 C52 48 70 54 82 78 C84 52 66 30 30 30 Z')
    return back(body) + part(body, col, 52, gl(34, 32, 20, 4, rot=4))

def toy(cx=50, cy=50, s=1.0, col=TEAL):
    """The little character figure: round head with ears, body, arms."""
    t = 'translate(%s %s) scale(%s) translate(-50 -50)' % (cx, cy, s)
    body = R(28, 52, 44, 38, 16); head = CI(50, 36, 25); el = CI(31, 16, 9); er = CI(69, 16, 9)
    al = R(16, 58, 16, 12, 6, 'rotate(-25 24 64)'); ar = R(68, 58, 16, 12, 6, 'rotate(25 76 64)')
    o = '<g transform="%s">' % t
    o += back(el, er, al, ar, body, head)
    o += part(el, col, 18) + part(er, col, 18) + part(al, col, 66) + part(ar, col, 66)
    o += part(body, col, 78) + part(head, col, 44, gl(32, 20, 8, 12, rot=30))
    o += F(EL(50, 42, 14, 10), '#FFFFFF')
    o += dot(42, 33, 3.6, INK) + dot(58, 33, 3.6, INK) + dot(43, 32, 1.2, '#FFFFFF') + dot(59, 32, 1.2, '#FFFFFF')
    o += dot(36, 42, 4, '#FF8FB8') + dot(64, 42, 4, '#FF8FB8')
    o += '<path d="M46 44 Q50 48 54 44" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % INK
    o += '</g>'
    return o

# ---------- the approved five ----------
@icon
def trophy():
    cup = P('M22 14 H78 V22 C78 48 66 60 50 60 C34 60 22 48 22 22 Z'); stem = R(43, 56, 14, 14, 2); base = R(27, 68, 46, 18, 5)
    hl, hr = 'M25 24 C8 22 8 50 34 50', 'M75 24 C92 22 92 50 66 50'
    o = shadow(rx=28)
    o += '<path d="%s" fill="none" stroke="%s" stroke-width="16" stroke-linecap="round"/>' % (hl, INK)
    o += '<path d="%s" fill="none" stroke="%s" stroke-width="16" stroke-linecap="round"/>' % (hr, INK)
    o += back(cup, stem, base)
    o += tube(hl, GOLD, 16, 8.5) + tube(hr, GOLD, 16, 8.5)
    o += part(base, TEAL, 79, gl(32, 72, 14, 4)) + part(stem, GOLD, 64) + part(cup, GOLD, 44, gl(28, 20, 7, 18, rot=-8))
    o += C(star(50, 34, 11, 5), '#FFFFFF')
    return o

@icon
def bucket():
    body = P('M23 36 H77 L71 82 Q70 88 64 88 H36 Q30 88 29 82 Z'); rim = R(18, 28, 64, 13, 6.5)
    paint = P('M23 31 Q50 20 77 31 V36 H64 V52 Q64 58 58.5 58 Q53 58 53 52 V40 H23 Z'); handle = 'M20 34 C20 2 80 2 80 34'
    o = shadow(rx=27)
    o += '<path d="%s" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % (handle, INK)
    o += '<path d="%s" fill="none" stroke="%s" stroke-width="4.5" stroke-linecap="round"/>' % (handle, GREY[1])
    o += back(body, rim, paint)
    o += part(body, TEAL, 70, gl(31, 46, 6, 26, rot=-6)) + part(rim, TEAL, 36) + part(paint, PINK, 46, gl(30, 29, 14, 4))
    return o

@icon
def printer():
    up_l, up_r = R(15, 14, 12, 66, 3), R(73, 14, 12, 66, 3); top = R(11, 10, 78, 13, 5); base = R(9, 72, 82, 16, 5)
    bed = R(26, 64, 48, 9, 3); cube = R(40, 46, 20, 18, 3); head = P('M38 22 H62 V36 Q62 40 58 40 H53 L50 45 L47 40 H42 Q38 40 38 36 Z')
    o = shadow(rx=40) + back(up_l, up_r, top, base, bed, cube, head)
    o += part(up_l, GREY, 60) + part(up_r, GREY, 60) + part(base, DARK, 82, gl(15, 75, 18, 4, op=.35))
    o += part(bed, GOLD, 70) + part(cube, TEAL, 57, gl(43, 49, 5, 8)) + part(top, GREY, 18, gl(16, 13, 22, 3.5)) + part(head, RED, 33, gl(42, 25, 10, 3.5))
    return o

@icon
def stopwatch():
    body = CI(50, 56, 34); stem = R(44, 14, 12, 10, 2); btn = R(38, 6, 24, 10, 4); side = R(72, 20, 14, 10, 3, 'rotate(42 79 25)')
    o = shadow(rx=28) + back(side, stem, btn, body)
    o += part(side, RED, 27) + part(stem, GREY, 20) + part(btn, RED, 12, gl(42, 8, 9, 3)) + part(body, YEL, 70, gl(24, 34, 8, 14, rot=35))
    o += dot(50, 56, 24, '#FFFFFF', INK, 3.2)
    o += '<path d="M28 62 A24 24 0 0 0 72 62 A24 24 0 0 1 28 62 Z" fill="#DCE6EA"/>'
    for (x1, y1, x2, y2) in ((50, 36, 50, 40), (70, 56, 66, 56), (50, 76, 50, 72), (30, 56, 34, 56)): o += line(x1, y1, x2, y2)
    o += line(50, 56, 50, 41, 4) + line(50, 56, 61, 64, 4, RED[1]) + dot(50, 56, 4, INK)
    return o

@icon
def spool():
    fl = CI(48, 50, 38); fil = CI(48, 50, 29); hub = CI(48, 50, 14)
    o = shadow(cx=50, rx=32) + back(fl)
    o += part(fl, GREY, 72, gl(20, 22, 8, 16, rot=40)) + part(fil, YEL, 66)
    for r in (18, 22, 25.5): o += '<circle cx="48" cy="50" r="%s" fill="none" stroke="%s" stroke-width="1.6" opacity=".55"/>' % (r, YEL[1])
    o += '<path d="M30 36 A23 23 0 0 1 48 27" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>'
    o += tube('M77 56 C88 62 92 74 84 86', YEL, 11, 5, hi=False)
    o += part(hub, GREY, 56) + dot(48, 50, 6, DARK[0])
    for a in (0, 120, 240): o += '<circle cx="48" cy="40" r="2.6" fill="%s" transform="rotate(%s 48 50)"/>' % (DARK[0], a)
    return o

# ---------- the rest of the set ----------
@icon
def woodShelf():
    s = ''
    for y in (36, 72):
        for x, c in zip((34, 50, 66), BRIGHT[(y // 36) * 3 - 3:]):
            b = CI(x, y, 7); s += back(b, w=6) + part(b, c, y + 2, gl(x - 4, y - 5, 3, 3))
    return bookcase(s)

@icon
def commShelf():   # Community: two members in front of a shelf of boxes
    o = shadow(rx=40)
    case = R(34, 6, 60, 62, 6)
    o += back(case) + part(case, WOOD, 54)
    for y in (13, 40):
        o += C(R(41, y, 46, 21, 3), '#7A4A1E', 3)
    for i, (x, y) in enumerate(((44, 20), (56, 20), (68, 20), (44, 47), (56, 47), (68, 47))):
        bx = R(x, y, 10, 10, 2.5); o += back(bx, w=5) + part(bx, BRIGHT[(i + 2) % 8], y + 7)
    for cx, col, s_ in ((24, PINK, 0.95), (52, TEAL, 1.05)):
        head = CI(cx, 52 - 4 * s_, 11 * s_); body = P('M%.1f 94 C%.1f 74 %.1f 66 %.1f 66 C%.1f 66 %.1f 74 %.1f 94 Z' % (cx - 19 * s_, cx - 19 * s_, cx - 10 * s_, cx, cx + 10 * s_, cx + 19 * s_, cx + 19 * s_))
        o += back(body, head) + part(body, col, 84, gl(cx - 11 * s_, 72, 3.5, 10)) + part(head, YEL, 52, gl(cx - 6 * s_, 40, 4, 5, rot=30))
    heart = P('M84 30 C70 21 70 7 79 7 C82 7 84 10 84 12 C84 10 86 7 89 7 C98 7 98 21 84 30 Z')
    o += back(heart) + part(heart, RED, 22)
    return o

@icon
def tapKey():
    finger = R(40, 8, 15, 42, 7.5); fist = R(28, 38, 46, 34, 13); thumb = EL(30, 56, 9, 12, 'rotate(-30 30 56)'); cuff = R(30, 70, 42, 16, 5)
    o = shadow(rx=24) + back(finger, thumb, fist, cuff)
    o += part(finger, WHITE, 40, gl(43, 12, 3.5, 14)) + part(thumb, WHITE, 62) + part(fist, WHITE, 60) + part(cuff, TEAL, 80, gl(35, 73, 12, 3.5))
    for k in (50, 54, 60): o += line(k, 48, k, 52, 2.4, '#C9D3D6')
    o += line(28, 10, 34, 16, 4.5, PINK[1]) + line(66, 10, 60, 16, 4.5, PINK[1]) + line(24, 26, 32, 27, 4.5, PINK[1])
    return o

@icon
def clawToy():
    o = shadow(rx=24) + tube('M50 2 V18', GREY, 9, 4, hi=False)
    hub = R(32, 16, 36, 22, 9)
    for d in ('M38 36 C26 46 22 60 32 74', 'M62 36 C74 46 78 60 68 74', 'M50 36 V72'):
        o += tube(d, GREEN, 15, 7.5)
    o += back(hub) + part(hub, YEL, 30, gl(36, 19, 12, 3.5)) + C(R(32, 26, 36, 6, 2), GREEN[0], 2.6)
    for x, y in ((32, 74), (68, 74), (50, 74)): o += dot(x, y, 5.5, GREEN[0], INK, 3)
    o += C(EL(50, 86, 12, 8), PINK[0]) + gl(44, 81, 5, 2.5)
    return o

@icon
def palette():
    tin = R(8, 24, 84, 56, 9); tray = R(15, 31, 70, 42, 5)
    o = shadow(rx=40) + back(tin) + part(tin, BLUE, 68, gl(12, 27, 20, 3.5)) + C(tray, '#F4F6F7', 3)
    cols = [RED, ORNG, YEL, GREEN, TEAL, BLUE, PURP, PINK]
    for i, c in enumerate(cols):
        x, y = 20 + (i % 4) * 16, 36 + (i // 4) * 18
        o += C(R(x, y, 12, 13, 3.5), c[0], 2.6) + '<rect x="%s" y="%s" width="5" height="3" rx="1.5" fill="#FFFFFF" opacity=".8"/>' % (x + 2.5, y + 2.5)
    return o

@icon
def sparkle():
    big = star(44, 56, 38, 12, 4); small = star(80, 18, 15, 5, 4)
    return shadow(cx=44, rx=22) + back(big, small) + part(big, YEL, 66, gl(34, 40, 4, 12, rot=30)) + part(small, PURP, 20)

@icon
def shape():
    return shadow(rx=40) + bxbox(2, 8, 60, 50, TEAL) + bxbox_round(36, 40, 64, 56, YEL)

@icon
def ring():   # keychain hook: the loop on the back of the box, a key ring through it, a key hanging off
    o = shadow(cx=46, rx=40)
    tab = P('M30 46 V24 Q30 12 42 12 Q54 12 54 24 V46 Z')
    o += back(tab) + part(tab, MINT, 34, gl(33, 16, 4, 9)) + dot(42, 25, 5.5, '#0B4A46', INK, 3)
    o += bxbox(4, 36, 70, 58, TEAL, front=False)
    # key ring: comes out of the hole to the right
    o += '<path d="M44 25 A13 13 0 1 1 58 38" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % INK
    o += '<path d="M44 25 A13 13 0 1 1 58 38" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % GOLD[0]
    # the key, hanging from the ring
    k = '<g transform="rotate(-24 72 46)">'
    bow = CI(72, 46, 10); shaft = R(68.5, 52, 7, 34, 3); t1 = R(75, 72, 8, 5, 1.5); t2 = R(75, 79, 6, 5, 1.5)
    k += back(t1, t2, shaft, bow) + part(t1, GOLD, 76) + part(t2, GOLD, 83) + part(shaft, GOLD, 74) + part(bow, GOLD, 50, gl(66, 40, 4, 5, rot=30)) + dot(72, 45, 3.6, '#FFFFFF', INK, 2.6)
    o += k + '</g>'
    return o

@icon
def lock():   # the latch: a roll of black tape with its end hanging down
    outer = P('M50 12 A38 38 0 1 1 49.9 12 Z M50 32 A18 18 0 1 0 50.1 32 Z')
    o = shadow(rx=30)
    o += back(R(70, 50, 14, 40, 3))
    o += back(CI(50, 50, 38))
    o += part(R(70, 50, 14, 40, 3), DARK, 80)
    o += part(CI(50, 50, 38), DARK, 70, gl(22, 26, 7, 14, rot=35, op=.35))
    o += C(CI(50, 50, 22), '#C9A46A', 3) + dot(50, 50, 14, '#E9EEF0', INK, 3)
    o += '<path d="M78 50 V88" stroke="%s" stroke-width="2" opacity=".5"/>' % DARK[2]
    return o

@icon
def letters():
    A = P('M8 84 L28 16 H44 L64 84 H48 L44 70 H28 L24 84 Z M31 58 H41 L36 38 Z')
    b = P('M62 14 H76 V40 C80 36 84 35 88 35 C98 35 100 48 100 60 C100 74 94 86 84 86 C80 86 77 84 75 81 L74 85 H62 Z M76 60 C76 68 78 74 82 74 C86 74 87 68 87 60 C87 52 86 47 82 47 C78 47 76 52 76 60 Z')
    t = 'translate(-4 0) scale(0.96)'
    A = A.replace('/>', ' transform="%s" fill-rule="evenodd"/>' % t); b = b.replace('/>', ' transform="%s" fill-rule="evenodd"/>' % t)
    return shadow(rx=40) + back(A, b) + part(A, WHITE, 66) + part(b, PINK, 66)

@icon
def showcase():
    body = R(16, 26, 68, 62, 4); lid = R(10, 14, 80, 18, 6); win = R(24, 36, 52, 44, 3)
    o = shadow(rx=36) + back(body, lid) + part(body, SKY, 76) + C(win, '#E8F4FF', 3)
    o += C(R(38, 60, 24, 20, 5), PINK[0], 2.6) + dot(45, 68, 1.8, INK) + dot(55, 68, 1.8, INK)
    o += '<path d="M30 42 L44 42 L32 56 Z" fill="#FFFFFF" opacity=".85"/>'
    o += part(lid, MINT, 26, gl(16, 17, 22, 3.5))
    return o

def mystery(x, y, w, h, col=PURP, q=True, lidc=PINK):
    """A closed mystery box with a lid and a big ? on the front (blind box)."""
    d = w * 0.18; t = h * 0.2; fw = w - d
    pts = lambda P_: ' '.join('%.1f,%.1f' % p for p in P_)
    side = '<polygon points="%s"/>' % pts(((x + fw, y + t), (x + w, y + t - d * 0.7), (x + w, y + h - d * 0.7), (x + fw, y + h)))
    fr = R(x, y + t, fw, h - t, 3)
    lidtop = '<polygon points="%s"/>' % pts(((x - w * 0.04, y + t * 0.5), (x + d - w * 0.02, y - d * 0.7 + t * 0.5), (x + w + w * 0.04, y - d * 0.7 + t * 0.5), (x + fw + w * 0.04, y + t * 0.5)))
    lidfr = R(x - w * 0.04, y + t * 0.5, fw + w * 0.08, t * 0.95, 3)
    lidside = '<polygon points="%s"/>' % pts(((x + fw + w * 0.04, y + t * 0.5), (x + w + w * 0.04, y - d * 0.7 + t * 0.5), (x + w + w * 0.04, y - d * 0.7 + t * 1.45), (x + fw + w * 0.04, y + t * 1.45)))
    o = back(side, fr, lidtop, lidfr, lidside)
    o += C(side, col[1], 3) + part(fr, col, y + t + (h - t) * 0.75, gl(x + fw * 0.07, y + t * 1.7, fw * 0.08, (h - t) * 0.4))
    o += C(lidside, lidc[1], 3) + C(lidtop, lidc[2], 3) + part(lidfr, lidc, y + t * 1.2, gl(x + fw * 0.05, y + t * 0.7, fw * 0.3, t * 0.2))
    if q:
        qx, qy, qs = x + fw / 2, y + t * 1.45 + (h - t * 1.45) * 0.5, (h - t * 1.45) / 60.0
        o += '<g transform="translate(%.1f %.1f) scale(%.3f)">' % (qx, qy, qs)
        o += tube('M-11 -10 Q-11 -22 0 -22 Q11 -22 11 -11 Q11 -3 0 1 V7', WHITE, 16, 9, hi=False)
        o += dot(0, 20, 6.5, '#FFFFFF', INK, 4) + '</g>'
    return o

@icon
def carton():   # the blind box icon: a mystery box
    o = shadow(rx=36) + mystery(12, 22, 74, 70)
    o += C(star(86, 14, 11, 4, 4), YEL[0], 2.6) + C(star(10, 30, 7, 2.5, 4), '#FFFFFF', 2.4)
    return o

@icon
def bumps():
    plate = R(10, 10, 80, 80, 10)
    o = shadow(rx=36) + back(plate) + part(plate, GREY, 74, gl(14, 13, 24, 3.5))
    for i in range(3):
        for j in range(3):
            c = TEAL if (i + j) % 2 else YEL; b = CI(26 + i * 24, 26 + j * 24, 8.5)
            o += back(b, w=5) + part(b, c, 29 + j * 24, gl(22 + i * 24, 21 + j * 24, 4, 3))
    return o

@icon
def dots():
    d = CI(50, 50, 40)
    o = shadow(rx=30) + back(d) + part(d, ORNG, 70)
    for x, y, r in ((50, 50, 6.5), (72, 38, 5), (28, 38, 5), (50, 76, 5), (70, 64, 5), (30, 64, 5), (50, 24, 5)): o += dot(x, y, r, '#FFFFFF', INK, 2.4)
    return o + gl(22, 20, 6, 12, rot=40)

@icon
def smile():
    f = CI(50, 50, 40)
    o = shadow(rx=30) + back(f) + part(f, YEL, 68, gl(24, 22, 8, 16, rot=40))
    o += EL(38, 42, 5, 7).replace('/>', ' fill="%s"/>' % INK) + EL(62, 42, 5, 7).replace('/>', ' fill="%s"/>' % INK)
    o += dot(36.5, 39.5, 1.8, '#FFFFFF') + dot(60.5, 39.5, 1.8, '#FFFFFF')
    o += dot(28, 56, 6, '#FF8FB8') + dot(72, 56, 6, '#FF8FB8')
    o += '<path d="M34 58 Q50 76 66 58" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % INK
    return o

@icon
def clipboard():
    board = R(16, 12, 68, 82, 8); paper = R(25, 24, 50, 60, 3); clip = R(34, 4, 32, 16, 5)
    o = shadow(rx=32) + back(board) + part(board, WOOD, 80) + C(paper, '#FFFFFF')
    for y in (38, 50, 62): o += line(33, y, 67, y, 5, TEAL[0])
    o += F(R(33, 70, 22, 5, 2.5), PINK[0])
    o += back(clip) + part(clip, GREY, 14)
    return o

@icon
def upArrow():
    return shadow(rx=22) + arrow_up(50, 8, 66, 80, GREEN)

@icon
def floppy():
    body = P('M14 20 Q14 12 22 12 H72 L88 28 V80 Q88 88 80 88 H22 Q14 88 14 80 Z'); shut = R(30, 12, 40, 26, 3); lab = R(26, 52, 50, 32, 4)
    o = shadow(rx=36) + back(body) + part(body, BLUE, 76, gl(18, 44, 4, 18))
    o += C(shut, GREY[0]) + F(R(56, 16, 8, 16, 2), DARK[0])
    o += C(lab, '#FFFFFF') + line(34, 62, 68, 62, 3, '#C9D3D6') + line(34, 72, 68, 72, 3, '#C9D3D6')
    return o

@icon
def share():
    a = P('M90 40 L58 12 V27 C30 28 12 48 10 84 C22 62 36 55 58 55 V70 Z')
    return shadow(rx=30) + back(a) + part(a, YEL, 54, gl(30, 33, 22, 4, rot=-22))

@icon
def frame():
    fr = R(8, 16, 84, 68, 6); pic = R(19, 27, 62, 46, 2)
    o = shadow(rx=38) + back(fr) + part(fr, GOLD, 72, gl(12, 19, 26, 3.5)) + C(pic, '#5CC3FF')
    o += '<path d="M19 73 V60 Q34 44 50 58 Q62 50 81 62 V73 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (GREEN[0], INK)
    o += dot(66, 40, 7, '#FFE45C', INK, 2.6) + dot(32, 40, 3.5, '#FFFFFF')
    return o

@icon
def shield():
    s = P('M50 6 L86 18 C86 56 72 78 50 94 C28 78 14 56 14 18 Z'); st = star(50, 48, 18, 8)
    return shadow(rx=26) + back(s) + part(s, PURP, 62, gl(22, 22, 5, 22, rot=-6)) + C(st, YEL[0])

@icon
def sun():
    o = shadow(rx=26)
    for k in range(8):
        a = k * 45; r = R(45, 2, 10, 20, 5, 'rotate(%s 50 50)' % a)
        o += back(r, w=7) + part(r, ORNG, 14)
    c = CI(50, 50, 25)
    return o + back(c) + part(c, YEL, 62, gl(34, 34, 6, 10, rot=40))

@icon
def ruler():
    r = R(4, 34, 92, 30, 5, 'rotate(-28 50 50)')
    o = shadow(rx=34) + back(r) + part(r, YEL, 58)
    for i in range(9):
        x = 14 + i * 9; h = 12 if i % 2 == 0 else 7
        o += '<line x1="%s" y1="36" x2="%s" y2="%s" stroke="%s" stroke-width="3" stroke-linecap="round" transform="rotate(-28 50 50)"/>' % (x, x, 36 + h, INK)
    return o

@icon
def liftOut():
    return shadow(rx=36) + bxbox(8, 46, 84, 48, TEAL) + arrow_up(46, 0, 44, 50, GREEN)

@icon
def eye():
    w = P('M6 50 Q50 6 94 50 Q50 94 6 50 Z')
    o = shadow(rx=30) + back(w) + part(w, WHITE, 60)
    o += dot(50, 50, 20, BLUE[0], INK, 3) + '<path d="M30 54 A20 20 0 0 0 70 54 A20 20 0 0 1 30 54 Z" fill="%s"/>' % BLUE[1]
    o += dot(50, 50, 9, INK) + dot(44, 44, 4, '#FFFFFF')
    return o

@icon
def charHead():
    return shadow(rx=26) + toy()

@icon
def hideHead():
    return shadow(rx=26) + toy() + slash()

@icon
def cube():
    return shadow(rx=38) + bxbox(6, 18, 88, 72, TEAL)

@icon
def cubeRound():
    return shadow(rx=38) + bxbox_round(4, 14, 92, 80, TEAL)

@icon
def hideBox():
    return shadow(rx=38) + bxbox(6, 18, 88, 72, TEAL) + slash()

@icon
def logoPlate():   # the box with its logo plate
    return shadow(rx=36) + bxbox(8, 16, 84, 74, TEAL, plate=True)

@icon
def resetCam():
    o = shadow(rx=26)
    o += '<path d="M76 50 A28 28 0 1 1 64 26" fill="none" stroke="%s" stroke-width="20" stroke-linecap="round"/>' % INK
    o += '<path d="M76 50 A28 28 0 1 1 64 26" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % TEAL[0]
    o += '<path d="M76 50 A28 28 0 1 1 64 26" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" opacity=".9" transform="translate(-1 -1.5) scale(.995)"/>' % TEAL[2]
    head = P('M56 8 L84 22 L58 42 Z')
    return o + back(head) + part(head, TEAL, 30)

@icon
def speaker():
    body = R(8, 36, 22, 28, 4); cone = P('M28 36 L54 14 V86 L28 64 Z')
    o = shadow(cx=40, rx=30) + back(body, cone) + part(body, GREY, 56) + part(cone, YEL, 64, gl(34, 34, 3.5, 10))
    o += tube('M66 36 Q74 50 66 64', TEAL, 13, 6, hi=False) + tube('M78 26 Q92 50 78 74', TEAL, 13, 6, hi=False)
    return o

@icon
def notes():
    o = shadow(rx=30)
    beam = P('M34 14 L84 4 V18 L34 28 Z'); s1 = R(29, 18, 9, 60, 3); s2 = R(79, 8, 9, 60, 3)
    h1 = EL(24, 78, 14, 11, 'rotate(-20 24 78)'); h2 = EL(74, 68, 14, 11, 'rotate(-20 74 68)')
    o += back(s1, s2, beam, h1, h2) + part(s1, PURP, 80) + part(s2, PURP, 80) + part(beam, GOLD, 20)
    o += part(h1, PURP, 82, gl(14, 71, 7, 3.5, rot=-20)) + part(h2, PURP, 72, gl(64, 61, 7, 3.5, rot=-20))
    return o

@icon
def bubble():
    b = P('M24 12 H76 Q90 12 90 26 V58 Q90 72 76 72 H44 L22 90 L26 72 H24 Q10 72 10 58 V26 Q10 12 24 12 Z')
    o = shadow(cx=44, rx=30) + back(b) + part(b, WHITE, 60, gl(16, 18, 4, 18))
    for x in (32, 50, 68): o += dot(x, 42, 7, TEAL[0], INK, 2.8)
    return o

@icon
def puzzle():
    p = P('M16 30 H38 C34 14 62 14 58 30 H80 V50 C94 46 94 74 80 70 V90 H16 Z')
    return shadow(rx=34) + back(p) + part(p, GREEN, 74, gl(21, 35, 4, 20))

@icon
def warn():
    t = P('M50 8 Q55 8 58 13 L94 78 Q97 86 88 86 H12 Q3 86 6 78 L42 13 Q45 8 50 8 Z')
    o = shadow(rx=36) + back(t) + part(t, YEL, 70, gl(40, 20, 4, 14, rot=28))
    o += F(R(45, 32, 10, 30, 5), INK) + dot(50, 72, 6, INK)
    return o

@icon
def pin():
    o = shadow(cx=40, rx=20)
    g = '<g transform="rotate(-28 50 50)">'
    g += tube('M50 56 V94', GREY, 8, 3.5, hi=False)
    cap = R(32, 6, 36, 14, 7); bod = P('M40 18 H60 L56 46 H44 Z'); col = R(28, 44, 44, 13, 6.5)
    g += back(cap, bod, col) + part(bod, RED, 34) + part(col, RED, 52, gl(33, 47, 12, 3)) + part(cap, RED, 15, gl(37, 9, 12, 3))
    return o + g + '</g>'

@icon
def info():
    d = CI(50, 50, 40)
    o = shadow(rx=30) + back(d) + part(d, BLUE, 68, gl(24, 22, 8, 16, rot=40))
    return o + C(R(43, 42, 14, 34, 6), '#FFFFFF') + dot(50, 28, 8, '#FFFFFF', INK, 3)

@icon
def laptop():
    scr = R(16, 10, 68, 52, 6); disp = R(23, 17, 54, 38, 3); base = P('M6 66 H94 L88 82 Q87 86 82 86 H18 Q13 86 12 82 Z')
    o = shadow(rx=40) + back(scr, base) + part(scr, DARK, 52) + C(disp, TEAL[0], 2.6)
    o += C(R(40, 27, 20, 18, 3), YEL[0], 2.6) + '<path d="M26 20 L40 20 L28 32 Z" fill="#FFFFFF" opacity=".5"/>'
    o += part(base, GREY, 78) + F(R(40, 68, 20, 5, 2), GREY[1])
    return o

@icon
def copies():
    plate = R(4, 62, 92, 18, 5)
    o = shadow(rx=42) + back(plate) + part(plate, GOLD, 74, gl(8, 65, 24, 3.5))
    for x, c in ((6, YEL), (36, TEAL), (66, PINK)): o += bxbox(x, 30, 28, 34, c, tag=False)
    return o

# ---------- icons that were flat line drawings or emoji ----------
@icon
def tools():
    o = shadow(rx=36)
    for y, x, c in ((24, 64, TEAL), (50, 34, YEL), (76, 58, PINK)):
        tr = R(10, y - 6, 80, 12, 6)
        o += back(tr, w=7) + F(tr, DARK[0])
        k = CI(x, y, 12); o += back(k) + part(k, c, y + 4, gl(x - 7, y - 8, 6, 3.5))
    return o

@icon
def undo():
    return shadow(rx=30) + curved_arrow(TEAL)

@icon
def redo():
    return shadow(rx=30) + '<g transform="translate(100 0) scale(-1 1)">' + curved_arrow(TEAL) + '</g>'

@icon
def reply():
    return shadow(rx=30) + curved_arrow(BLUE)

@icon
def panel():
    win = R(8, 14, 84, 72, 9); side = R(56, 22, 28, 56, 5)
    o = shadow(rx=38) + back(win) + part(win, WHITE, 72, gl(12, 17, 22, 3.5))
    o += C(R(16, 22, 34, 56, 5), '#9FD8FF', 3) + C(side, TEAL[0], 3)
    for y in (32, 44, 56): o += line(62, y, 78, y, 4, '#FFFFFF')
    return o

@icon
def person():
    head = CI(50, 32, 20); body = P('M14 92 C14 64 30 56 50 56 C70 56 86 64 86 92 Z')
    return shadow(rx=34) + back(body, head) + part(body, TEAL, 80, gl(28, 64, 4, 14)) + part(head, YEL, 40, gl(38, 18, 6, 9, rot=30))

@icon
def search():
    o = shadow(cx=56, rx=30)
    o += tube('M64 64 L88 88', DARK, 22, 12, hi=False)
    lens = CI(40, 40, 30)
    o += back(lens) + part(lens, GOLD, 60) + dot(40, 40, 20, '#BFE7FF', INK, 3)
    o += '<path d="M26 36 A15 15 0 0 1 38 25" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
    return o

@icon
def backArrow():
    a = P('M8 50 L46 14 V34 H90 V66 H46 V86 Z')
    return shadow(rx=36) + back(a) + part(a, GREEN, 60, gl(50, 38, 30, 4))

@icon
def dice():
    d2 = R(44, 8, 46, 46, 10, 'rotate(14 67 31)'); d1 = R(10, 34, 54, 54, 12, 'rotate(-10 37 61)')
    o = shadow(rx=36) + back(d2) + part(d2, PINK, 44)
    for x, y in ((58, 22), (76, 40)): o += dot(x, y, 4.5, '#FFFFFF')
    o += back(d1) + part(d1, WHITE, 76, gl(18, 42, 18, 4, rot=-10))
    for x, y in ((24, 48), (37, 61), (50, 74), (50, 48), (24, 74)): o += dot(x, y, 5, PINK[1])
    return o

@icon
def tray():   # the seller tray full of blind boxes
    t = R(4, 64, 92, 24, 6)
    o = shadow(rx=42)
    for x, c, lc in ((7, PURP, PINK), (36, TEAL, YEL), (65, PINK, PURP)):
        o += mystery(x, 18, 28, 50, c, q=False, lidc=lc)
        o += '<text x="%s" y="52" font-family="Arial Black,Arial" font-weight="900" font-size="15" text-anchor="middle" fill="#FFFFFF" stroke="%s" stroke-width="3" paint-order="stroke">?</text>' % (x + 11.5, INK)
    o += back(t) + part(t, TEAL, 80, gl(8, 67, 26, 4))
    return o

@icon
def storage():   # the storage box with its slots
    b = R(6, 22, 88, 62, 8); lid = R(4, 14, 92, 16, 6)
    o = shadow(rx=42) + back(b, lid) + part(b, SKY, 72)
    for x in (14, 54): o += C(R(x, 38, 32, 34, 5), '#0E5F5A', 3) + C(R(x + 8, 50, 16, 22, 5), BRIGHT[x % 7][0], 2.4)
    o += part(lid, MINT, 24, gl(8, 17, 26, 3.5))
    return o

@icon
def upload():
    return shadow(rx=30) + bxbox(16, 40, 68, 54, YEL) + arrow_up(50, 0, 46, 48, GREEN)

@icon
def camera():
    body = R(8, 28, 84, 58, 12); top = R(30, 16, 40, 18, 6); lens = CI(50, 57, 21)
    o = shadow(rx=38) + back(top, body) + part(top, DARK, 30) + part(body, GREY, 74, gl(12, 32, 20, 4))
    o += F(R(12, 44, 76, 10, 0), DARK[0])
    o += back(lens) + part(lens, DARK, 66) + dot(50, 57, 13, BLUE[0], INK, 3) + dot(50, 57, 6, INK) + dot(45, 52, 3.5, '#FFFFFF')
    o += C(R(70, 34, 12, 7, 3), YEL[0], 2.4) + C(R(16, 20, 12, 8, 3), RED[0], 2.4)
    return o

@icon
def party():
    cone = P('M8 92 L30 34 L66 70 Z')
    o = shadow(cx=36, rx=28) + back(cone) + part(cone, PURP, 74)
    o += '<path d="M22 56 L44 78 M15 74 L30 89 M27 44 L54 71" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % YEL[0]
    o += C(cone, 'none')
    o += tube('M38 30 C40 18 50 16 52 6', PINK, 11, 5, hi=False) + tube('M70 62 C82 60 84 50 94 48', TEAL, 11, 5, hi=False)
    for x, y, c, a in ((62, 20, YEL, 20), (80, 30, RED, -30), (76, 10, GREEN, 40), (88, 70, PURP, 10), (56, 40, BLUE, -20)):
        o += C(R(x, y, 9, 6, 2, 'rotate(%s %s %s)' % (a, x + 4.5, y + 3)), c[0], 2.6)
    return o

@icon
def crown():
    c = P('M10 30 L30 50 L50 18 L70 50 L90 30 L82 80 H18 Z'); band = R(16, 72, 68, 16, 4)
    o = shadow(rx=36) + back(c, band) + part(c, GOLD, 62, gl(24, 52, 4, 14)) + part(band, GOLD, 82)
    o += dot(50, 80, 5, RED[0], INK, 2.6) + dot(30, 80, 4, BLUE[0], INK, 2.6) + dot(70, 80, 4, GREEN[0], INK, 2.6)
    for x, y in ((10, 30), (50, 18), (90, 30)): o += dot(x, y, 6, GOLD[0], INK, 3)
    return o

@icon
def medal():
    rl = P('M26 4 H44 L58 44 H40 Z'); rr = P('M56 4 H74 L60 44 H42 Z'); m = CI(50, 62, 28)
    o = shadow(rx=24) + back(rl, rr) + part(rl, BLUE, 30) + part(rr, RED, 30)
    o += back(m) + part(m, GOLD, 74, gl(32, 46, 6, 10, rot=40)) + dot(50, 62, 18, GOLD[1], INK, 2.6) + C(star(50, 63, 12, 5), YEL[2], 2.4)
    return o

@icon
def starBadge():
    s = star(50, 52, 44, 20)
    return shadow(rx=30) + back(s) + part(s, YEL, 66, gl(36, 32, 5, 14, rot=30))

@icon
def flag():
    f = P('M30 10 C50 2 64 20 86 12 V52 C64 60 50 42 30 50 Z')
    o = shadow(cx=30, rx=22) + tube('M24 8 V92', GREY, 14, 7)
    return o + back(f) + part(f, RED, 40, gl(36, 14, 18, 4, rot=-12))

@icon
def trash():
    can = P('M20 32 H80 L74 86 Q73 92 66 92 H34 Q27 92 26 86 Z'); lid = R(12, 20, 76, 14, 6); knob = R(38, 8, 24, 14, 5)
    o = shadow(rx=30) + back(knob, can, lid) + part(knob, GREY, 16) + part(can, GREY, 74, gl(30, 40, 4, 30))
    for x in (40, 50, 60): o += line(x, 44, x, 80, 4, GREY[1])
    return o + part(lid, GREY, 28, gl(16, 23, 26, 3.5))

@icon
def wave():
    o = shadow(cx=46, rx=26) + '<g transform="rotate(-14 50 60)">'
    fingers = [R(26, 22, 12, 40, 6), R(38, 12, 12, 48, 6), R(50, 14, 12, 46, 6), R(62, 24, 12, 38, 6)]
    palm = R(26, 44, 48, 44, 18); thumb = R(14, 46, 12, 30, 6, 'rotate(-34 20 61)')
    o += back(thumb, palm, *fingers)
    for f in fingers: o += part(f, YEL, 52)
    o += part(thumb, YEL, 70) + part(palm, YEL, 76, gl(32, 52, 4, 16))
    o += '</g>'
    o += tube('M82 14 Q90 22 88 34', TEAL, 9, 4, hi=False) + tube('M10 16 Q4 26 8 36', TEAL, 9, 4, hi=False)
    return o

@icon
def padlock():
    o = shadow(rx=28)
    o += '<path d="M30 46 V34 A20 20 0 0 1 70 34 V46" fill="none" stroke="%s" stroke-width="20" stroke-linecap="round"/>' % INK
    o += '<path d="M30 46 V34 A20 20 0 0 1 70 34 V46" fill="none" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % GREY[1]
    o += '<path d="M33 40 V34 A17 17 0 0 1 50 17" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>'
    b = R(16, 42, 68, 50, 10)
    o += back(b) + part(b, GOLD, 78, gl(21, 46, 22, 4))
    o += dot(50, 62, 7, INK) + F(R(46.5, 62, 7, 16, 3.5), INK)
    return o

@icon
def infinity():
    d = 'M50 50 C40 34 14 30 14 50 C14 70 40 66 50 50 C60 34 86 30 86 50 C86 70 60 66 50 50 Z'
    return shadow(rx=36) + tube(d, TEAL, 20, 11)


@icon
def codeTicket():   # a code: a gold ticket with a code printed on it
    t = P('M10 26 H90 V42 A8 8 0 0 0 90 58 V74 H10 V58 A8 8 0 0 0 10 42 Z')
    o = shadow(rx=40) + '<g transform="rotate(-8 50 50)">' + back(t) + part(t, GOLD, 62, gl(16, 30, 24, 3.5))
    o += '<line x1="34" y1="31" x2="34" y2="69" stroke="%s" stroke-width="3" stroke-dasharray="4 4" stroke-linecap="round" opacity=".7"/>' % INK
    o += C(star(22, 50, 8, 3.5), '#FFFFFF', 2.4)
    o += '<text x="63" y="58" font-family="Arial Black,Arial,Helvetica,sans-serif" font-weight="900" font-size="22" text-anchor="middle" fill="%s">BX</text>' % INK
    o += line(46, 64, 80, 64, 3, GOLD[1])
    return o + '</g>'

@icon
def license():   # check a license: the seller's card with a green check
    card = R(6, 18, 78, 54, 7, 'rotate(-8 45 45)')
    o = shadow(rx=40) + back(card) + part(card, TEAL, 60)
    o += '<g transform="rotate(-8 45 45)">' + C(R(13, 32, 64, 32, 4), '#FFFFFF', 2.6) + C(R(14, 22, 22, 6, 3), YEL[0], 2)
    o += line(19, 41, 46, 41, 4, INK) + line(19, 50, 40, 50, 3, '#4A6B86') + line(19, 57, 44, 57, 3, '#4A6B86')
    o += C(R(54, 37, 17, 17, 2), '#FFFFFF', 2.4) + F(R(57, 40, 5, 5, 0.5), INK) + F(R(63, 46, 5, 5, 0.5), INK) + F(R(57, 47, 4, 4, 0.5), INK) + '</g>'
    b = CI(74, 72, 18)
    o += back(b) + part(b, GREEN, 78, gl(64, 60, 5, 7, rot=35))
    o += '<path d="M65 72 L71 78 L83 65" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return o

# ---------- output ----------
if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    json.dump(I, open(os.path.join(out, 'icons.json'), 'w'))
    cells = ''.join('<div class="c"><div class="big">%s</div><div class="sm">%s%s</div><b>%s</b></div>' % (v, v, v, k) for k, v in I.items())
    html = ('<!doctype html><html><head><style>body{margin:0;font-family:Arial,sans-serif;background:#1E8FE0}'
            '.g{display:grid;grid-template-columns:repeat(9,1fr);gap:12px;padding:16px;background:radial-gradient(120% 90% at 50% 8%,#BFEAFF 0%,#5CC3FF 38%,#1E8FE0 72%,#0F5EA8 100%)}'
            '.c{background:linear-gradient(180deg,#FFFFFF,#E3E8E9);border:3px solid #0B3B38;border-radius:16px;box-shadow:0 4px 0 #0B3B38;padding:8px 6px 6px;text-align:center}'
            '.big svg{width:96px;height:96px}.sm{display:flex;justify-content:center;align-items:end;gap:8px}.sm svg:nth-child(1){width:32px;height:32px}.sm svg:nth-child(2){width:20px;height:20px}'
            'b{display:block;font-size:12px;color:#0B3B38;margin-top:4px}</style></head><body><div class="g">@@</div></body></html>').replace('@@', cells)
    open(os.path.join(out, 'sheet.html'), 'w').write(html)
    print(len(I), 'icons')
