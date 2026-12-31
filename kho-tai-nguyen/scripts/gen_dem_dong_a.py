# -*- coding: utf-8 -*-
"""Sinh ban dung lai phang (SVG -> JSX cho slidep) cua thiet ke 'Dem Dong A'.
Chay: python gen_art.py  -> in ra /tmp/svgtest/art.svg va art.jsx
"""
import math, random, os
BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.join(BASE, '..')
ASSETS = os.path.join(KHO, 'styles', 'dem-dong-a', 'assets')
SLIDE_OUT = os.path.join(KHO, '..', 'canva-presentation', 'references', 'mau-slide')

W, H = 1280, 720
random.seed(11)
out = []

def add(s):
    out.append(s)

def n(v):
    """so gon"""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith('.0') else s

# ---------------- 1. SAO ----------------
stars = []
for i in range(120):
    x = random.uniform(4, W - 4)
    t = random.random() ** 1.45          # don o nua tren
    y = 20 + t * 520
    r = random.choice([1.1, 1.3, 1.6, 1.9, 2.4, 3.0, 3.8])
    o = random.uniform(0.28, 0.9)
    col = random.choice(['#e9e2c4', '#e9e2c4', '#e9e2c4', '#cfd9e6'])
    stars.append(f"<circle cx='{n(x)}' cy='{n(y)}' r='{r}' fill='{col}' opacity={{{o:.2f}}} />")
add('<g>' + ''.join(stars) + '</g>')

# ---------------- 2. TRANG ---------------
def inter(c1, r1, c2, r2):
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    xm, ym = c1[0] + a * dx / d, c1[1] + a * dy / d
    return ((xm + h * dy / d, ym - h * dx / d), (xm - h * dy / d, ym + h * dx / d))

c1, r1 = (186, 168), 98
c2, r2 = (226, 158), 86
p1, p2 = inter(c1, r1, c2, r2)
add(f"<circle cx='{c1[0]}' cy='{c1[1]}' r='132' fill='none' stroke='#fff4a8' strokeWidth={{1.5}} opacity={{0.10}} />")
add(f"<circle cx='{c1[0]}' cy='{c1[1]}' r='160' fill='none' stroke='#fff4a8' strokeWidth={{1}} opacity={{0.05}} />")
add(f"<path d='M {n(p1[0])},{n(p1[1])} A {r1},{r1} 0 1 0 {n(p2[0])},{n(p2[1])} A {r2},{r2} 0 0 1 {n(p1[0])},{n(p1[1])} Z' fill='#fff4a8' />")

# ---------------- 3. CANH HOA ------------
def flower(cx, cy, s=1.0):
    parts = []
    for k in range(5):
        a = math.radians(-90 + k * 72)
        px, py = cx + math.cos(a) * 13 * s, cy + math.sin(a) * 13 * s
        parts.append(f"<circle cx='{n(px)}' cy='{n(py)}' r='{n(12.5*s)}' fill='#f18fb6' />")
    parts.append(f"<circle cx='{n(cx)}' cy='{n(cy)}' r='{n(7.5*s)}' fill='#f6a9c6' />")
    parts.append(f"<circle cx='{n(cx)}' cy='{n(cy)}' r='{n(4.2*s)}' fill='#f2c94c' />")
    parts.append(f"<circle cx='{n(cx)}' cy='{n(cy)}' r='{n(1.8*s)}' fill='#c4527a' />")
    return ''.join(parts)

def bud(cx, cy, s=1.0):
    return (f"<circle cx='{n(cx)}' cy='{n(cy)}' r='{n(8*s)}' fill='#ef6f9c' />"
            f"<circle cx='{n(cx-2*s)}' cy='{n(cy-2*s)}' r='{n(3.4*s)}' fill='#f7a9c4' />")

def petal(cx, cy, rot=0, s=1.0, op=0.95):
    return (f"<g transform='translate({n(cx)},{n(cy)}) rotate({rot}) scale({s})'>"
            f"<path d='M 0,-9 C 9,-9 11,0 6,8 C 2,12 -3,10 -5,3 C -7,-2 -5,-9 0,-9 Z' fill='#f28fb4' opacity={{{op}}} /></g>")

def leaf(x, y, rot=0, s=1.0, col='#6d8a55'):
    return (f"<g transform='translate({n(x)},{n(y)}) rotate({rot}) scale({s})'>"
            f"<path d='M 0,0 Q 18,-15 40,-2 Q 20,12 0,0 Z' fill='{col}' /></g>")

br = []
# than chinh (tu mep trai di len)
br.append("<path d='M -8,428 C 34,392 56,332 64,286 C 70,240 62,170 76,108 C 82,80 86,64 94,46' fill='none' stroke='#6b4038' strokeWidth={11} strokeLinecap='round' />")
br.append("<path d='M -8,428 C 34,392 56,332 64,286 C 70,240 62,170 76,108 C 82,80 86,64 94,46' fill='none' stroke='#8a5444' strokeWidth={4} strokeLinecap='round' opacity={0.8} />")
# canh phu
br.append("<path d='M 60,300 C 92,286 118,280 150,286' fill='none' stroke='#6b4038' strokeWidth={6} strokeLinecap='round' />")
br.append("<path d='M 62,238 C 88,224 104,214 118,196' fill='none' stroke='#6b4038' strokeWidth={5} strokeLinecap='round' />")
br.append("<path d='M 66,190 C 44,176 30,164 18,150' fill='none' stroke='#6b4038' strokeWidth={5} strokeLinecap='round' />")
br.append("<path d='M 70,150 C 96,142 110,130 120,116' fill='none' stroke='#6b4038' strokeWidth={4} strokeLinecap='round' />")
br.append("<path d='M 56,330 C 76,346 88,362 96,382' fill='none' stroke='#6b4038' strokeWidth={5} strokeLinecap='round' />")
# la
br.append(leaf(150, 286, -24, 1.05, '#6d8a55'))
br.append(leaf(112, 200, -52, 0.95, '#5e7f55'))
br.append(leaf(20, 152, 168, 0.95, '#6d8a55'))
br.append(leaf(120, 116, -32, 0.85, '#5e7f55'))
br.append(leaf(96, 380, 62, 0.9, '#6d8a55'))
br.append(leaf(88, 70, -68, 0.8, '#6d8a55'))
# hoa no
for (fx, fy, fs) in [(37, 134, 1.0), (21, 219, 1.05), (48, 272, 1.0), (86, 278, 0.95), (70, 350, 1.0), (96, 384, 0.9)]:
    br.append(flower(fx, fy, fs))
# nu
for (bx, by) in [(48, 112), (62, 180), (98, 274), (128, 282), (142, 318)]:
    br.append(bud(bx, by, 0.95))
# canh hoa roi
for (px, py, pr, ps) in [(187, 482, -18, 1.0), (190, 546, 24, 0.95), (266, 584, -40, 0.85)]:
    br.append(petal(px, py, pr, ps))
add('<g>' + ''.join(br) + '</g>')

# ---------------- 4. LAU ---------------
pv = []

def zig(x0, x1, y, amp=9, step=22, col='#efe3bd', w=2.2, bow=0):
    d = f"M {n(x0)},{n(y)}"
    x = x0
    up = True
    while x < x1:
        nx = min(x + step, x1)
        yy = y - amp if up else y
        d += f" L {n((x+nx)/2)},{n(yy)}"
        up = not up
        x = nx
    d += f" L {n(x1)},{n(y)}"
    return f"<path d='{d}' fill='none' stroke='{col}' strokeWidth={{{w}}} strokeLinejoin='round' />"

def roof(cx, ya, ye, hw, ysk, col='#6f86c4', skirt='#6fa3a4', fascia='#f07a4f'):
    r = []
    L, R = cx - hw, cx + hw
    # chop mai
    r.append(f"<path d='M {L},{ye} C {cx-hw*0.58},{ye-10} {cx-hw*0.24},{ya+30} {cx},{ya} C {cx+hw*0.24},{ya+30} {cx+hw*0.58},{ye-10} {R},{ye} L {R-34},{ye+30} Q {cx},{ye+46} {L+34},{ye+30} Z' fill='{col}' stroke='#eee6c4' strokeWidth={{2.6}} />")
    # vet vay ca / duong cong tren mai
    for k in (0.25, 0.5, 0.75):
        x = L + (R - L) * k
        r.append(f"<path d='M {n(x)},{n(ye+26)} Q {n(cx+(x-cx)*0.42)},{n(ye-8)} {cx},{n(ya+4)}' fill='none' stroke='#eee6c4' strokeWidth={{1.4}} opacity={{0.55}} />")
    # dieu mai hai dau (diem cong len)
    r.append(f"<path d='M {L},{ye} q -16,-8 -22,-26 q 12,12 26,12 z' fill='#eee6c4' />")
    r.append(f"<path d='M {R},{ye} q 16,-8 22,-26 q -12,12 -26,12 z' fill='#eee6c4' />")
    # vai teal duoi mai
    r.append(f"<path d='M {L+34},{ye+30} Q {cx},{ye+46} {R-34},{ye+30} L {R-78},{ysk} Q {cx},{ysk+14} {L+78},{ysk} Z' fill='{skirt}' stroke='#e9e0bb' strokeWidth={{2}} />")
    r.append(zig(L + 86, R - 86, ysk - 8, amp=8, step=20, col='#e9e0bb', w=2))
    # dai cam
    r.append(f"<path d='M {L+78},{ysk} Q {cx},{ysk+14} {R-78},{ysk} L {R-104},{ysk+32} Q {cx},{ysk+46} {L+104},{ysk+32} Z' fill='{fascia}' stroke='#f7d9a8' strokeWidth={{2}} />")
    r.append(zig(L + 104, R - 104, ysk + 22, amp=8, step=20, col='#f7d9a8', w=2))
    return ''.join(r)

# than tren cung: qua cau + chom
pv.append("<circle cx='765' cy='26' r='12' fill='#e9e2c4' />")
pv.append("<rect x='751' y='38' width='28' height='10' rx='4' fill='#d9d2b2' />")
pv.append("<rect x='744' y='50' width='42' height='10' rx='4' fill='#e9e2c4' />")
pv.append(roof(765, 62, 148, 236, 196))
# tuong tang 2 (o luoi)
pv.append("<rect x='672' y='236' width='196' height='56' fill='#a9d0dc' stroke='#e9e0bb' strokeWidth={2} />")
for (wx, ww) in [(684, 52), (752, 44), (808, 48)]:
    pv.append(f"<rect x='{wx}' y='242' width='{ww}' height='44' fill='#c6e6e9' stroke='#efd98d' strokeWidth={{2}} />")
    for gx in range(wx + 12, wx + ww, 12):
        pv.append(f"<path d='M {gx},242 L {gx},286' stroke='#efd98d' strokeWidth={{1.2}} />")
    for gy in (256, 270):
        pv.append(f"<path d='M {wx},{gy} L {wx+ww},{gy}' stroke='#efd98d' strokeWidth={{1.2}} />")
# mai 2
pv.append(roof(765, 278, 330, 262, 372))
# tuong tang 1: dai teal + cam
pv.append("<rect x='600' y='398' width='330' height='38' fill='#8fb3c4' stroke='#e9e0bb' strokeWidth={2} />")
pv.append(zig(612, 918, 424, amp=7, step=20, col='#f7d9a8', w=2))
# dam ngang
pv.append("<rect x='590' y='436' width='350' height='16' fill='#8fa6cf' stroke='#e9e0bb' strokeWidth={1.6} />")
# cot
for cxcol in (619, 700, 800, 888):
    pv.append(f"<rect x='{cxcol}' y='452' width='30' height='210' fill='#c3d4d8' stroke='#eee6c4' strokeWidth={{2}} />")
    pv.append(f"<path d='M {cxcol+9},456 L {cxcol+9},656' stroke='#e6dcc0' strokeWidth={{1.2}} opacity={{0.7}} />")
# lan can cam
pv.append("<rect x='625' y='548' width='326' height='12' fill='#f07a4f' />")
pv.append("<rect x='625' y='574' width='326' height='12' fill='#f07a4f' />")
for bx in range(640, 950, 26):
    pv.append(f"<rect x='{bx}' y='548' width='8' height='38' fill='#f07a4f' />")
add('<g>' + ''.join(pv) + '</g>')

# ---------------- 5. CHIM EN ---------------
def bird(x, y, s, rot, wing, wing2, body, belly, accent=None, sprig=True):
    g = [f"<g transform='translate({x},{y}) rotate({rot}) scale({s})'>"]
    g.append(f"<path d='M -8,-8 C 0,-62 26,-98 74,-112 C 62,-72 42,-34 12,-6 Z' fill='{wing}' stroke='#f0e8c8' strokeWidth={{1.5}} />")
    g.append(f"<path d='M 0,4 C 10,44 32,72 72,88 C 46,52 28,20 12,4 Z' fill='{wing2}' stroke='#f0e8c8' strokeWidth={{1.5}} />")
    g.append(f"<path d='M 24,-6 C 58,-14 94,-28 124,-46 C 96,-22 62,-6 28,2 Z' fill='{body}' />")
    g.append(f"<path d='M 26,2 C 56,8 86,20 116,34 C 84,18 54,8 26,8 Z' fill='{body}' />")
    g.append(f"<path d='M -34,-2 C -26,-15 0,-13 20,-6 C 32,-1 36,5 30,11 C 16,20 -8,20 -22,11 C -30,7 -36,4 -34,-2 Z' fill='{body}' />")
    g.append(f"<path d='M -28,6 C -16,15 6,18 22,13 C 12,20 -10,20 -22,13 Z' fill='{belly}' />")
    g.append(f"<circle cx='-34' cy='-4' r='11' fill='{body}' />")
    if accent:
        g.append(f"<circle cx='-32' cy='3' r='5.5' fill='{accent}' />")
    g.append(f"<circle cx='-39' cy='-6' r='2.2' fill='#12233a' />")
    g.append(f"<path d='M -44,-6 L -60,-2 L -44,4 Z' fill='#f2c94c' />")
    if sprig:
        g.append("<path d='M -58,-8 C -66,-22 -76,-30 -90,-36' fill='none' stroke='#8fae5e' strokeWidth={3} strokeLinecap='round' />")
        g.append("<path d='M -72,-26 q -10,-4 -14,-14 q 12,2 14,14 z' fill='#8fae5e' />")
        g.append("<path d='M -80,-30 q 2,-12 -4,-20 q 10,6 4,20 z' fill='#9dbb6a' />")
    g.append('</g>')
    return ''.join(g)

# chim xanh tim (tren trai)
add(bird(492, 122, 0.92, -14, '#8aa5e0', '#5e709d', '#5e709d', '#f1ead2', None, True))
# chim mint (duoi trai, nho)
add(bird(372, 250, 0.66, 4, '#a9dccd', '#8fcfc0', '#8fd0c0', '#f1ead2', None, False))
# chim navy (phai, lon)
add(bird(1128, 196, 1.06, 10, '#2b3a6b', '#1f2a4d', '#1b2748', '#f3ecd6', '#e8543a', True))

# ---------------- 6. SONG ---------------
wv = []

def curl(x, y, s=1.0, flip=1, col='#e9e4cb'):
    """mot moi song xoan"""
    f = f"translate({n(x)},{n(y)}) scale({flip*s},{s})"
    return (f"<g transform='{f}'>"
            f"<path d='M 0,0 C -14,-34 4,-64 34,-66 C 50,-90 90,-92 104,-68 C 118,-46 104,-18 78,-16 C 66,-2 42,2 28,-8 C 16,6 -6,8 0,0 Z' fill='{col}' />"
            f"<path d='M 34,-66 C 52,-52 56,-30 42,-18 C 30,-8 12,-8 4,-18 C 22,-22 34,-40 34,-66 Z' fill='#c2d6e2' />"
            f"</g>")

def lines(pts_list, col='#d9c98f', w=1.6, op=0.85):
    r = []
    for d in pts_list:
        r.append(f"<path d='{d}' fill='none' stroke='{col}' strokeWidth={{{w}}} opacity={{{op}}} strokeLinecap='round' />")
    return ''.join(r)

# --- song trai (lon) ---
wv.append("<path d='M 176,720 C 186,600 222,506 292,432 C 336,386 392,348 452,338 L 566,392 C 632,432 668,520 684,606 L 694,720 Z' fill='#445b8a' />")
wv.append("<path d='M 470,360 C 572,398 652,498 682,620 L 692,720 L 600,720 C 588,600 548,462 470,360 Z' fill='#728ec7' opacity={0.9} />")
wv.append(lines([
    "M 262,700 C 268,596 306,502 380,442",
    "M 322,706 C 330,610 372,516 448,462",
    "M 386,712 C 398,626 442,540 516,486",
    "M 452,718 C 470,640 516,566 586,520",
    "M 530,700 C 556,632 606,580 660,560",
], '#d9c98f', 1.7, 0.8))
# mo song trai
for (cx_, cy_, cs, cf) in [(238, 432, 0.95, 1), (300, 402, 1.0, 1), (372, 380, 1.02, 1), (446, 362, 0.98, 1), (516, 368, 0.9, 1), (574, 396, 0.78, 1)]:
    wv.append(curl(cx_, cy_, cs, cf))

# --- song phai ---
wv.append("<path d='M 690,720 C 706,614 770,514 862,470 C 930,436 1020,432 1092,462 C 1150,486 1192,524 1214,566 L 1236,720 Z' fill='#728ec7' />")
wv.append("<path d='M 686,720 C 710,628 774,548 860,506 C 932,470 1016,476 1088,516 C 1146,550 1178,618 1192,720 Z' fill='#3b5b8a' />")
wv.append(lines([
    "M 760,706 C 790,610 860,536 950,500",
    "M 840,714 C 872,630 940,566 1030,540",
    "M 930,716 C 962,650 1020,600 1100,586",
    "M 1020,716 C 1050,672 1100,640 1170,640",
], '#d9c98f', 1.7, 0.8))
for (cx_, cy_, cs, cf) in [(800, 488, 0.95, 1), (868, 460, 1.0, 1), (942, 446, 1.02, 1), (1016, 446, 1.0, 1), (1088, 464, 0.92, 1), (1150, 498, 0.8, 1)]:
    wv.append(curl(cx_, cy_, cs, cf))
wv.append("<path d='M 760,520 C 840,470 940,462 1020,486 C 940,486 850,500 782,548 Z' fill='#c2d6e2' opacity={0.55} />")

# --- song truoc (dam, giua duoi) ---
wv.append("<path d='M 300,720 C 400,650 540,612 700,608 C 860,604 1020,632 1180,700 L 1200,720 Z' fill='#33477f' />")
wv.append(lines([
    "M 380,714 C 470,660 600,632 740,630",
    "M 520,718 C 610,674 740,652 880,656",
    "M 700,718 C 790,684 900,672 1010,682",
], '#d9c98f', 1.6, 0.75))
# bot song goc trai duoi
for (cx_, cy_, cs, cf) in [(110, 716, 0.85, 1), (190, 700, 0.95, 1), (280, 706, 0.9, 1)]:
    wv.append(curl(cx_, cy_, cs, cf))

add('<g>' + ''.join(wv) + '</g>')

# ---------------- 7. CANH HOA ROI TIEN CANH ------------
fg = []
for (px, py, pr, ps) in [(330, 470, 28, 0.8), (352, 540, -22, 0.7)]:
    fg.append(petal(px, py, pr, ps, 0.9))
add('<g>' + ''.join(fg) + '</g>')

svg_inner = '\n      '.join(out)

if __name__ == '__main__':
    import re
    body = svg_inner.replace("strokeWidth=", "stroke-width=")
    body = re.sub(r'=\{([0-9.]+)\}', r'="\1"', body)
    sky = ("<defs><linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
           "<stop offset='0' stop-color='#032639'/><stop offset='0.55' stop-color='#072e43'/>"
           "<stop offset='1' stop-color='#0f3c52'/></linearGradient></defs>"
           "<rect width='1280' height='720' fill='url(#sky)'/>")
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">'
           + sky + body + '</svg>')
    os.makedirs(ASSETS, exist_ok=True)
    open(os.path.join(ASSETS, 'dem-dong-a-art.svg'), 'w', encoding='utf-8').write(svg)
    try:
        import resvg_py
        open(os.path.join(ASSETS, 'dem-dong-a-art.png'), 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
    except Exception as e:
        print('bo qua PNG (can pip install resvg-py):', e)
    # ban .slide cho slidep
    jsx = ("<Slide style={{ padding: 0, background: 'linear-gradient(180deg, #032639 0%, #072e43 55%, #0f3c52 100%)', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial' }}>\n"
           "  <Box style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}>\n"
           "    <svg width={1280} height={720} viewBox='0 0 1280 720'>\n      "
           + svg_inner +
           "\n    </svg>\n  </Box>\n</Slide>\n")
    os.makedirs(SLIDE_OUT, exist_ok=True)
    open(os.path.join(SLIDE_OUT, 'dem-dong-a-art.slide'), 'w', encoding='utf-8').write(jsx)
    print('dem-dong-a: svg', len(svg), 'bytes | png + .slide da xuat')
