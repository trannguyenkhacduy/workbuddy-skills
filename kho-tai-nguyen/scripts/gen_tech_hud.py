# -*- coding: utf-8 -*-
"""Sinh 4 mau slide phong cach 'tech-hud' (Dem xanh cong nghe) cho slidep.
Xuat ra cung thu muc: tech-hud-*.slide va tech-hud-cover.svg (de raster kiem tra).
"""
import math, random, os, re

W, H = 1280, 720
BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.join(BASE, '..')
ASSETS = os.path.join(KHO, 'styles', 'tech-hud', 'assets')
SLIDE_OUT = os.path.join(KHO, '..', 'canva-presentation', 'references', 'mau-slide')
random.seed(5)

def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith('.0') else s

# ---------- mang luoi diem noi (constellation) ----------
def network():
    pts = []
    for i in range(46):
        x = random.uniform(10, W - 10)
        y = random.uniform(10, H - 60)
        pts.append((x, y))
    out = []
    # noi moi diem voi 2 diem gan nhat
    for i, (x, y) in enumerate(pts):
        d = sorted(((math.hypot(x - px, y - py), j) for j, (px, py) in enumerate(pts) if j != i))[:2]
        for dist, j in d:
            if dist < 300:
                px, py = pts[j]
                out.append(f"<line x1='{n(x)}' y1='{n(y)}' x2='{n(px)}' y2='{n(py)}' stroke='#1f5570' strokeWidth={{1.2}} opacity={{0.38}} />")
    for i, (x, y) in enumerate(pts):
        r = 2.0 if i % 5 else 3.2
        col = '#7fe6f5' if i % 7 == 0 else '#3a94ad'
        out.append(f"<circle cx='{n(x)}' cy='{n(y)}' r='{r}' fill='{col}' opacity={{0.7}} />")
    return ''.join(out)

# ---------- qua cau phat sang ----------
def orb(cx, cy, r):
    g = []
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{n(r*1.9)}' fill='url(#glow)' />")
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='url(#orb)' />")
    # mang xanh tren mat cau (clip trong hinh tron)
    g.append(f"<g clipPath='url(#orbclip)'>")
    g.append(f"<ellipse cx='{n(cx-r*0.35)}' cy='{n(cy-r*0.35)}' rx='{n(r*0.55)}' ry='{n(r*0.34)}' fill='#0a3f8c' opacity={{0.45}} />")
    g.append(f"<ellipse cx='{n(cx+r*0.38)}' cy='{n(cy+r*0.25)}' rx='{n(r*0.5)}' ry='{n(r*0.36)}' fill='#0aa2bd' opacity={{0.4}} />")
    g.append(f"<ellipse cx='{n(cx+r*0.1)}' cy='{n(cy-r*0.55)}' rx='{n(r*0.42)}' ry='{n(r*0.22)}' fill='#0b5aa8' opacity={{0.5}} />")
    g.append(f"<ellipse cx='{n(cx-r*0.5)}' cy='{n(cy+r*0.5)}' rx='{n(r*0.3)}' ry='{n(r*0.2)}' fill='#0fbfd6' opacity={{0.35}} />")
    g.append("</g>")
    # vien sang
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{n(r-1.5)}' fill='none' stroke='#8ff4ff' strokeWidth={{2}} opacity={{0.45}} />")
    # vong trang (manh vo) quanh qua cau
    ring = []
    for (a0, a1, rr, w, op) in [(200, 320, 1.13, 11, 0.95), (20, 60, 1.2, 8, 0.9), (95, 150, 1.1, 10, 0.95), (160, 190, 1.16, 6, 0.8)]:
        x0, y0 = cx + r * rr * math.cos(math.radians(a0)), cy + r * rr * math.sin(math.radians(a0))
        x1, y1 = cx + r * rr * math.cos(math.radians(a1)), cy + r * rr * math.sin(math.radians(a1))
        ring.append(f"<path d='M {n(x0)},{n(y0)} A {n(r*rr)},{n(r*rr)} 0 0 1 {n(x1)},{n(y1)}' fill='none' stroke='#d3dadc' strokeWidth={{{w}}} strokeLinecap='round' opacity={{{op}}} />")
    g.append(''.join(ring))
    # manh vo / bui
    for k in range(9):
        a = math.radians(210 + k * 13)
        rr = r * (1.06 + 0.03 * (k % 3))
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
        rot = int(210 + k * 13)
        g.append(f"<ellipse cx='{n(px)}' cy='{n(py)}' rx='{n(6 + k % 4)}' ry='{n(3 + k % 2)}' fill='#c9d2d5' opacity={{0.9}} transform='rotate({rot} {n(px)} {n(py)})' />")
    for k in range(6):
        a = math.radians(60 + k * 22)
        rr = r * (1.08 + 0.02 * k)
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
        g.append(f"<ellipse cx='{n(px)}' cy='{n(py)}' rx='{n(7 + k % 3)}' ry='{n(4)}' fill='#cfd8da' opacity={{0.85}} transform='rotate({int(60 + k * 22)} {n(px)} {n(py)})' />")
    # bui sang quanh qua cau
    for k in range(14):
        a = random.uniform(0, 2 * math.pi)
        rr = r * random.uniform(1.15, 1.75)
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
        g.append(f"<circle cx='{n(px)}' cy='{n(py)}' r='{random.choice([1.6, 2.2, 3.0])}' fill='#8ff4ff' opacity={{0.55}} />")
    return ''.join(g)

# ---------- thanh HUD duoi ----------
def hud(y=664, col='#2fd3e6'):
    g = []
    for sgn in (1, -1):
        def X(x):  # toa do guong
            return x if sgn == 1 else W - x
        # chevron (vach cheo) o mep
        for k in range(4):
            x0 = 6 + k * 16
            g.append(f"<path d='M {X(x0)}, {y+10} L {X(x0+8)}, {y-10} L {X(x0+16)}, {y-10} L {X(x0+8)}, {y+10} Z' fill='{col}' opacity={{0.85}} />")
        # duong ke
        g.append(f"<path d='M {X(76)},{y-10} L {X(76)},{y+2} L {X(96)},{y+2} L {X(96)},{y-10} L {X(430)},{y-10}' fill='none' stroke='{col}' strokeWidth={{2.4}} opacity={{0.9}} />")
        g.append(f"<path d='M {X(110)},{y+8} L {X(360)},{y+8}' fill='none' stroke='{col}' strokeWidth={{1.6}} opacity={{0.55}} />")
        # nut tron / hinh thoi
        for (nx, ny, rr) in [(250, y - 10, 4.5), (360, y - 10, 4.5), (420, y - 10, 6)]:
            g.append(f"<circle cx='{X(nx)}' cy='{ny}' r='{rr}' fill='{col}' opacity={{0.95}} />")
    return ''.join(g)

# ---------- defs ----------
DEFS = ("<defs>"
        "<radialGradient id='glow' cx='0.5' cy='0.5' r='0.5'>"
        "<stop offset='0' stopColor='#38d8ee' stopOpacity='0.55' />"
        "<stop offset='0.45' stopColor='#0f7d97' stopOpacity='0.3' />"
        "<stop offset='1' stopColor='#0a1220' stopOpacity='0' />"
        "</radialGradient>"
        "<radialGradient id='orb' cx='0.4' cy='0.36' r='0.72'>"
        "<stop offset='0' stopColor='#9df6ff' />"
        "<stop offset='0.22' stopColor='#22c6e0' />"
        "<stop offset='0.52' stopColor='#0c7fb2' />"
        "<stop offset='0.8' stopColor='#0a4a94' />"
        "<stop offset='1' stopColor='#06296a' />"
        "</radialGradient>"
        "</defs>")

def clip(cx, cy, r):
    return f"<defs><clipPath id='orbclip'><circle cx='{cx}' cy='{cy}' r='{r}' /></clipPath></defs>"

def bg_svg(orb_pos=(640, 300, 176), show_hud=True, show_net=True, show_orb=True):
    inner = DEFS + (clip(*orb_pos) if show_orb else '')
    if show_net:
        inner += network()
    if show_orb:
        inner += orb(*orb_pos)
    if show_hud:
        inner += hud()
    return inner

BG_STYLE = "background: 'radial-gradient(circle at 50% 44%, #0d5873 0%, #0a1c30 46%, #060d19 100%)', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial'"

def svg_block(inner):
    return ("  <Box style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}>\n"
            "    <svg width={1280} height={720} viewBox='0 0 1280 720'>\n      " + inner + "\n    </svg>\n  </Box>\n")

# ---------- thanh tren: brand + nav + hamburger ----------
def topbar(brand='LARANA. INC.', nav=('Trang chủ', 'Giới thiệu', 'Liên hệ')):
    t = []
    t.append("  <Box style={{ position: 'absolute', left: 56, top: 34, width: 360 }}>\n"
             f"    <Text style={{{{ fontSize: 32, fontWeight: 800, letterSpacing: 2, color: '#bff3fb' }}}}>{brand}</Text>\n"
             "  </Box>\n")
    # nav: muc dau duoc dong khung bang 2 vach cheo
    nav_box = "  <Box style={{ position: 'absolute', left: 640, top: 34, width: 530, flexDirection: 'row', justifyContent: 'flex-end', alignItems: 'center', gap: 24 }}>\n"
    nav_box += "    <Text style={{ fontSize: 32, fontWeight: 700, color: '#3fe0ec' }}>‹ " + nav[0] + " ›</Text>\n"
    for item in nav[1:]:
        nav_box += f"    <Text style={{{{ fontSize: 32, fontWeight: 400, color: '#c9d6de' }}}}>{item}</Text>\n"
    nav_box += "  </Box>\n"
    t.append(nav_box)
    # hamburger 3 vach
    t.append("  <Box style={{ position: 'absolute', left: 1196, top: 42, width: 44, height: 34, flexDirection: 'column', justifyContent: 'space-between' }}>\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "  </Box>\n")
    return ''.join(t)

def slide(inner_blocks, bg_extra=''):
    return ("<Slide style={{ padding: 0, " + BG_STYLE + " }}>\n" + bg_extra + inner_blocks + "</Slide>\n")

# ---------- 1. COVER ----------
cover = []
cover.append(svg_block(bg_svg((640, 300, 176))))
cover.append(topbar())
cover.append("  <Box style={{ position: 'absolute', left: 0, top: 232, width: 1280, alignItems: 'center' }}>\n"
             "    <Text style={{ fontSize: 132, fontWeight: 900, letterSpacing: 10, color: '#ffffff', lineHeight: 1 }}>CÔNG NGHỆ</Text>\n"
             "  </Box>\n")
cover.append("  <Box style={{ position: 'absolute', left: 64, top: 470, width: 520 }}>\n"
             "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.35 }}>Công nghệ kết nối thế giới<br />và mở ra cơ hội mới.</Text>\n"
             "  </Box>\n")
cover.append("  <Box style={{ position: 'absolute', left: 780, top: 468, width: 440, flexDirection: 'row', justifyContent: 'flex-end', alignItems: 'center', gap: 14 }}>\n"
             "    <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 3, color: '#3fe0ec' }}>BẮT ĐẦU TRÌNH BÀY</Text>\n"
             "    <Box style={{ width: 40, height: 40, borderRadius: 20, background: '#3fe0ec', justifyContent: 'center', alignItems: 'center' }}>\n"
             "      <Text style={{ fontSize: 32, fontWeight: 900, color: '#062033', lineHeight: 1 }}>›</Text>\n"
             "    </Box>\n"
             "  </Box>\n")
open(os.path.join(SLIDE_OUT, 'tech-hud-cover.slide'), 'w', encoding='utf-8').write(slide(''.join(cover)))

# ---------- 2. CONTENT: chu trai + 2 anh phai ----------
c2 = []
c2.append(svg_block(bg_svg((1010, 150, 90), show_hud=True, show_net=True, show_orb=True)))
c2.append(topbar())
c2.append("  <Box style={{ position: 'absolute', left: 56, top: 128, width: 600 }}>\n"
          "    <Text style={{ fontSize: 56, fontWeight: 900, letterSpacing: 2, color: '#f2fbfd', lineHeight: 1.08 }}>THÀNH PHỐ<br />THÔNG MINH</Text>\n"
          "  </Box>\n")
c2.append("  <Box style={{ position: 'absolute', left: 56, top: 300, width: 600, flexDirection: 'row', gap: 28 }}>\n"
          "    <Box style={{ width: 286 }}>\n"
          "      <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 1, color: '#3fe0ec' }}>ĐỜI SỐNG</Text>\n"
          "      <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.32, marginTop: 8 }}>Cảm biến giúp đèn, nước, rác chạy đúng lúc cần.</Text>\n"
          "    </Box>\n"
          "    <Box style={{ width: 286 }}>\n"
          "      <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 1, color: '#3fe0ec' }}>GIẢI TRÍ</Text>\n"
          "      <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.32, marginTop: 8 }}>Không gian số mở ra cách kể chuyện mới.</Text>\n"
          "    </Box>\n"
          "  </Box>\n")
# 2 the anh gia lap
def card(x, y, w, h, label, col1='#0e3f5a', col2='#12506e'):
    return (f"  <Box style={{{{ position: 'absolute', left: {x}, top: {y}, width: {w}, height: {h}, borderRadius: 14, background: 'linear-gradient(135deg, {col1} 0%, {col2} 100%)', justifyContent: 'flex-end', padding: 18 }}}}>\n"
            f"    <Text style={{{{ fontSize: 32, fontWeight: 700, color: '#bfe9f2', opacity: 0.9 }}}}>{label}</Text>\n"
            "  </Box>\n")
c2.append(card(700, 128, 524, 250, 'Ảnh: đô thị số'))
c2.append(card(700, 398, 524, 190, 'Ảnh: thiết bị'))
open(os.path.join(SLIDE_OUT, 'tech-hud-content.slide'), 'w', encoding='utf-8').write(slide(''.join(c2)))

# ---------- 3. CONTENT: anh trai + chu phai ----------
c3 = []
c3.append(svg_block(bg_svg((140, 420, 110), show_hud=True, show_net=True, show_orb=True)))
c3.append(topbar())
c3.append(card(56, 128, 470, 460, 'Ảnh: minh hoạ chủ đề'))
c3.append("  <Box style={{ position: 'absolute', left: 570, top: 136, width: 654 }}>\n"
          "    <Text style={{ fontSize: 56, fontWeight: 900, letterSpacing: 2, color: '#f2fbfd', lineHeight: 1.08 }}>CÔNG NGHỆ<br />VÌ CỘNG ĐỒNG</Text>\n"
          "    <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 1, color: '#3fe0ec', marginTop: 24 }}>MỞ RỘNG CƠ HỘI HỌC</Text>\n"
          "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.32, marginTop: 8 }}>Lớp học trực tuyến đưa giáo viên giỏi tới nơi thiếu người dạy nhất.</Text>\n"
          "  </Box>\n")
open(os.path.join(SLIDE_OUT, 'tech-hud-split.slide'), 'w', encoding='utf-8').write(slide(''.join(c3)))

# ---------- 4. SECTION DIVIDER ----------
c4 = []
c4.append(svg_block(bg_svg((640, 360, 120), show_hud=True, show_net=True, show_orb=True)))
c4.append(topbar())
c4.append("  <Box style={{ position: 'absolute', left: 0, top: 280, width: 1280, alignItems: 'center' }}>\n"
          "    <Text style={{ fontSize: 96, fontWeight: 900, letterSpacing: 8, color: '#ffffff', lineHeight: 1 }}>TƯƠNG LAI SỐ</Text>\n"
          "  </Box>\n")
c4.append("  <Box style={{ position: 'absolute', left: 0, top: 404, width: 1280, alignItems: 'center' }}>\n"
          "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4' }}>Ba trụ cột: hạ tầng, dữ liệu, con người</Text>\n"
          "  </Box>\n")
open(os.path.join(SLIDE_OUT, 'tech-hud-section.slide'), 'w', encoding='utf-8').write(slide(''.join(c4)))

# ---------- xuat svg de raster kiem tra (chi hinh nen cover) ----------
if __name__ == '__main__':
    import re
    os.makedirs(ASSETS, exist_ok=True)
    os.makedirs(SLIDE_OUT, exist_ok=True)

    def plain(svg_body):
        b = svg_body.replace("strokeWidth=", "stroke-width=").replace("clipPath=", "clip-path=")
        b = b.replace("stopColor=", "stop-color=").replace("stopOpacity=", "stop-opacity=")
        return re.sub(r'=\{([0-9.]+)\}', r'="\1"', b)

    sky = ("<defs><radialGradient id='sky' cx='0.5' cy='0.44' r='0.75'>"
           "<stop offset='0' stop-color='#0d5873'/><stop offset='0.46' stop-color='#0a1c30'/><stop offset='1' stop-color='#060d19'/>"
           "</radialGradient></defs><rect width='1280' height='720' fill='url(#sky)'/>")
    files = {}
    files['tech-hud-bg.svg'] = ("<svg xmlns='http://www.w3.org/2000/svg' width='1280' height='720' viewBox='0 0 1280 720'>"
                                + sky + plain(bg_svg((640, 300, 176))) + "</svg>")
    files['tech-hud-orb.svg'] = ("<svg xmlns='http://www.w3.org/2000/svg' width='640' height='640' viewBox='0 0 640 640'>"
                                 + plain(DEFS + clip(320, 320, 150) + orb(320, 320, 150)) + "</svg>")
    files['tech-hud-hud.svg'] = ("<svg xmlns='http://www.w3.org/2000/svg' width='1280' height='64' viewBox='0 0 1280 64'>"
                                 + plain(hud(32)) + "</svg>")
    try:
        import resvg_py
    except Exception:
        resvg_py = None
    for name, svg in files.items():
        open(os.path.join(ASSETS, name), 'w', encoding='utf-8').write(svg)
        if resvg_py:
            open(os.path.join(ASSETS, name.replace('.svg', '.png')), 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
    print('tech-hud assets:', ', '.join(files))
