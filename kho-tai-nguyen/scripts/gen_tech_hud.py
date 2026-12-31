# -*- coding: utf-8 -*-
"""Sinh 4 mau slide 'tech-hud' cho slidep + thanh HUD svg.
Hinh nen (tech-hud-bg.png) va qua cau (tech-hud-orb.png) la ANH RASTER that
(khong ve lai bang khoi vector) - dat o ../styles/tech-hud/assets/.
Chay: python gen_tech_hud.py
"""
import base64, io, math, os, random, re

W, H = 1280, 720
BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.join(BASE, '..')
ASSETS = os.path.join(KHO, 'styles', 'tech-hud', 'assets')
SLIDE_OUT = os.path.join(KHO, '..', 'canva-presentation', 'references', 'mau-slide')

random.seed(5)

def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith('.0') else s

# ---------- mang luoi diem noi (vector, cho trang noi dung) ----------
def network():
    pts = [(random.uniform(10, W - 10), random.uniform(10, H - 60)) for _ in range(46)]
    out = []
    for i, (x, y) in enumerate(pts):
        d = sorted(((math.hypot(x - px, y - py), j) for j, (px, py) in enumerate(pts) if j != i))[:2]
        for dist, j in d:
            if dist < 300:
                px, py = pts[j]
                out.append(f"<line x1='{n(x)}' y1='{n(y)}' x2='{n(px)}' y2='{n(py)}' stroke='#1f5570' strokeWidth={{1.2}} opacity={{0.34}} />")
    for i, (x, y) in enumerate(pts):
        r = 2.0 if i % 5 else 3.2
        col = '#7fe6f5' if i % 7 == 0 else '#3a94ad'
        out.append(f"<circle cx='{n(x)}' cy='{n(y)}' r='{r}' fill='{col}' opacity={{0.6}} />")
    return ''.join(out)

# ---------- thanh HUD duoi (vector) ----------
def hud(y=32, col='#2fd3e6'):
    g = []
    for sgn in (1, -1):
        def X(x):
            return x if sgn == 1 else W - x
        for k in range(4):
            x0 = 6 + k * 16
            g.append(f"<path d='M {X(x0)},{y+10} L {X(x0+8)},{y-10} L {X(x0+16)},{y-10} L {X(x0+8)},{y+10} Z' fill='{col}' opacity={{0.85}} />")
        g.append(f"<path d='M {X(76)},{y-10} L {X(76)},{y+2} L {X(96)},{y+2} L {X(96)},{y-10} L {X(430)},{y-10}' fill='none' stroke='{col}' strokeWidth={{2.4}} opacity={{0.9}} />")
        g.append(f"<path d='M {X(110)},{y+8} L {X(360)},{y+8}' fill='none' stroke='{col}' strokeWidth={{1.6}} opacity={{0.55}} />")
        for (nx, ny, rr) in [(250, y - 10, 4.5), (360, y - 10, 4.5), (420, y - 10, 6)]:
            g.append(f"<circle cx='{X(nx)}' cy='{ny}' r='{rr}' fill='{col}' opacity={{0.95}} />")
    return ''.join(g)

def hud_block():
    return ("  <Box style={{ position: 'absolute', left: 0, top: 656, width: 1280, height: 64 }}>\n"
            "    <svg width={1280} height={64} viewBox='0 0 1280 64'>" + hud(32) + "</svg>\n  </Box>\n")

# ---------- anh raster -> data URI ----------
def data_uri(path, size, fmt='PNG', quality=88):
    from PIL import Image
    im = Image.open(path)
    im = im.convert('RGBA' if fmt == 'PNG' else 'RGB')
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    buf = io.BytesIO()
    if fmt == 'PNG':
        im.save(buf, 'PNG', optimize=True)
    else:
        im.save(buf, 'JPEG', quality=quality, optimize=True, subsampling=0)
    b = base64.b64encode(buf.getvalue()).decode()
    return f"data:image/{'png' if fmt == 'PNG' else 'jpeg'};base64,{b}"

BG = os.path.join(ASSETS, 'tech-hud-bg.png')
ORB = os.path.join(ASSETS, 'tech-hud-orb.png')
BG_URI = data_uri(BG, (1280, 720), 'JPEG', 90)
ORB_URI = data_uri(ORB, (440, 440), 'PNG')

BG_STYLE = "background: 'radial-gradient(circle at 50% 44%, #0d5873 0%, #0a1c30 46%, #060d19 100%)', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial'"

def img_block(uri, left, top, w, h):
    return (f"  <Image src='{uri}' style={{{{ position: 'absolute', left: {left}, top: {top}, width: {w}, height: {h} }}}} />\n")

def svg_block(inner):
    return ("  <Box style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}>\n"
            "    <svg width={1280} height={720} viewBox='0 0 1280 720'>\n      " + inner + "\n    </svg>\n  </Box>\n")

def topbar(brand='LARANA. INC.', nav=('Trang chủ', 'Giới thiệu', 'Liên hệ')):
    t = []
    t.append("  <Box style={{ position: 'absolute', left: 56, top: 34, width: 360 }}>\n"
             f"    <Text style={{{{ fontSize: 32, fontWeight: 800, letterSpacing: 2, color: '#bff3fb' }}}}>{brand}</Text>\n"
             "  </Box>\n")
    nav_box = "  <Box style={{ position: 'absolute', left: 640, top: 34, width: 530, flexDirection: 'row', justifyContent: 'flex-end', alignItems: 'center', gap: 24 }}>\n"
    nav_box += "    <Text style={{ fontSize: 32, fontWeight: 700, color: '#3fe0ec' }}>‹ " + nav[0] + " ›</Text>\n"
    for item in nav[1:]:
        nav_box += f"    <Text style={{{{ fontSize: 32, fontWeight: 400, color: '#c9d6de' }}}}>{item}</Text>\n"
    nav_box += "  </Box>\n"
    t.append(nav_box)
    t.append("  <Box style={{ position: 'absolute', left: 1196, top: 42, width: 44, height: 34, flexDirection: 'column', justifyContent: 'space-between' }}>\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "    <Box style={{ width: 40, height: 5, background: '#3fe0ec' }} />\n"
             "  </Box>\n")
    return ''.join(t)

def slide(blocks, bg=None):
    return ("<Slide style={{ padding: 0, " + (bg or BG_STYLE) + " }}>\n" + blocks + "</Slide>\n")

def card(x, y, w, h, label, col1='#0e3f5a', col2='#12506e'):
    return (f"  <Box style={{{{ position: 'absolute', left: {x}, top: {y}, width: {w}, height: {h}, borderRadius: 14, background: 'linear-gradient(135deg, {col1} 0%, {col2} 100%)', justifyContent: 'flex-end', padding: 18 }}}}>\n"
            f"    <Text style={{{{ fontSize: 32, fontWeight: 700, color: '#bfe9f2', opacity: 0.9 }}}}>{label}</Text>\n"
            "  </Box>\n")

if __name__ == '__main__':
    os.makedirs(ASSETS, exist_ok=True)
    os.makedirs(SLIDE_OUT, exist_ok=True)

    # thanh HUD tach rieng (svg + png)
    hud_svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='1280' height='64' viewBox='0 0 1280 64'>"
               + hud(32) + "</svg>")
    open(os.path.join(ASSETS, 'tech-hud-hud.svg'), 'w', encoding='utf-8').write(hud_svg)
    try:
        import resvg_py
        plain = hud_svg.replace("strokeWidth=", "stroke-width=")
        plain = re.sub(r'=\{([0-9.]+)\}', r'="\1"', plain)
        open(os.path.join(ASSETS, 'tech-hud-hud.png'), 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=plain)))
    except Exception as e:
        print('bo qua hud.png:', e)

    # 1. COVER
    c = []
    c.append(img_block(BG_URI, 0, 0, 1280, 720))
    c.append(topbar())
    c.append("  <Box style={{ position: 'absolute', left: 0, top: 232, width: 1280, alignItems: 'center' }}>\n"
             "    <Text style={{ fontSize: 132, fontWeight: 900, letterSpacing: 10, color: '#ffffff', lineHeight: 1 }}>CÔNG NGHỆ</Text>\n"
             "  </Box>\n")
    c.append("  <Box style={{ position: 'absolute', left: 64, top: 470, width: 520 }}>\n"
             "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.35 }}>Công nghệ kết nối thế giới<br />và mở ra cơ hội mới.</Text>\n"
             "  </Box>\n")
    c.append("  <Box style={{ position: 'absolute', left: 780, top: 468, width: 440, flexDirection: 'row', justifyContent: 'flex-end', alignItems: 'center', gap: 14 }}>\n"
             "    <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 3, color: '#3fe0ec' }}>BẮT ĐẦU TRÌNH BÀY</Text>\n"
             "    <Box style={{ width: 40, height: 40, borderRadius: 20, background: '#3fe0ec', justifyContent: 'center', alignItems: 'center' }}>\n"
             "      <Text style={{ fontSize: 32, fontWeight: 900, color: '#062033', lineHeight: 1 }}>›</Text>\n"
             "    </Box>\n"
             "  </Box>\n")
    c.append(hud_block())
    open(os.path.join(SLIDE_OUT, 'tech-hud-cover.slide'), 'w', encoding='utf-8').write(
        slide(''.join(c), bg="background: '#060d19', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial'"))

    # 2. CONTENT: chu trai + 2 the anh phai
    c2 = [svg_block(network()), img_block(ORB_URI, 990, 16, 360, 360), topbar()]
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
    c2.append(card(700, 128, 524, 250, 'Ảnh: đô thị số'))
    c2.append(card(700, 398, 524, 190, 'Ảnh: thiết bị'))
    c2.append(hud_block())
    open(os.path.join(SLIDE_OUT, 'tech-hud-content.slide'), 'w', encoding='utf-8').write(slide(''.join(c2)))

    # 3. CONTENT: anh trai + chu phai
    c3 = [svg_block(network()), img_block(ORB_URI, 30, 300, 380, 380), topbar()]
    c3.append(card(56, 128, 470, 460, 'Ảnh: minh hoạ chủ đề'))
    c3.append("  <Box style={{ position: 'absolute', left: 570, top: 136, width: 654 }}>\n"
              "    <Text style={{ fontSize: 56, fontWeight: 900, letterSpacing: 2, color: '#f2fbfd', lineHeight: 1.08 }}>CÔNG NGHỆ<br />VÌ CỘNG ĐỒNG</Text>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 1, color: '#3fe0ec', marginTop: 24 }}>MỞ RỘNG CƠ HỘI HỌC</Text>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.32, marginTop: 8 }}>Lớp học trực tuyến đưa giáo viên giỏi tới nơi thiếu người dạy nhất.</Text>\n"
              "  </Box>\n")
    c3.append(hud_block())
    open(os.path.join(SLIDE_OUT, 'tech-hud-split.slide'), 'w', encoding='utf-8').write(slide(''.join(c3)))

    # 4. SECTION DIVIDER
    c4 = [svg_block(network()), img_block(ORB_URI, 440, 150, 400, 400), topbar()]
    c4.append("  <Box style={{ position: 'absolute', left: 0, top: 280, width: 1280, alignItems: 'center' }}>\n"
              "    <Text style={{ fontSize: 96, fontWeight: 900, letterSpacing: 8, color: '#ffffff', lineHeight: 1 }}>TƯƠNG LAI SỐ</Text>\n"
              "  </Box>\n")
    c4.append("  <Box style={{ position: 'absolute', left: 0, top: 404, width: 1280, alignItems: 'center' }}>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4' }}>Ba trụ cột: hạ tầng, dữ liệu, con người</Text>\n"
              "  </Box>\n")
    c4.append(hud_block())
    open(os.path.join(SLIDE_OUT, 'tech-hud-section.slide'), 'w', encoding='utf-8').write(slide(''.join(c4)))

    for f in ('tech-hud-cover.slide', 'tech-hud-content.slide', 'tech-hud-split.slide', 'tech-hud-section.slide'):
        print(f, os.path.getsize(os.path.join(SLIDE_OUT, f)))
