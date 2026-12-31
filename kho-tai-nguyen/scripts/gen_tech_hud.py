# -*- coding: utf-8 -*-
"""Sinh 4 mau slide 'tech-hud' cho slidep TU ANH RASTER THAT.
Anh trong ../styles/tech-hud/assets/:
  tech-hud-bg.png          - nen bia 1920x1080 (quang + mang luoi + qua cau + HUD duoi)
  tech-hud-content-bg.png  - nen trang noi dung 1920x1080 (mang luoi + quang + HUD duoi)
  tech-hud-orb.png         - qua cau tach nen 640x640
  tech-hud-img-city.png    - anh the 'do thi so' 1920x1080 (the trang content)
  tech-hud-img-device.png  - anh the 'thiet bi' 1920x1080 (the trang content)
  tech-hud-img-community.png - anh the 'minh hoa chu de' 1600x1600 (the trang split)
Khong ve lai bang khoi vector; chi dat anh + chu.
Chay: python gen_tech_hud.py
"""
import base64, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.join(BASE, '..')
ASSETS = os.path.join(KHO, 'styles', 'tech-hud', 'assets')
SLIDE_OUT = os.path.join(KHO, '..', 'canva-presentation', 'references', 'mau-slide')

def data_uri(path, size, fmt='PNG', quality=88):
    from PIL import Image
    im = Image.open(path).convert('RGBA' if fmt == 'PNG' else 'RGB')
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    buf = io.BytesIO()
    if fmt == 'PNG':
        im.save(buf, 'PNG', optimize=True)
    else:
        im.save(buf, 'JPEG', quality=quality, optimize=True, subsampling=0)
    return f"data:image/{'png' if fmt == 'PNG' else 'jpeg'};base64,{base64.b64encode(buf.getvalue()).decode()}"

BG_URI = data_uri(os.path.join(ASSETS, 'tech-hud-bg.png'), (1280, 720), 'JPEG', 90)
CBG_URI = data_uri(os.path.join(ASSETS, 'tech-hud-content-bg.png'), (1280, 720), 'JPEG', 90)
ORB_URI = data_uri(os.path.join(ASSETS, 'tech-hud-orb.png'), (440, 440), 'PNG')

BG_STYLE = "background: '#060d19', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial'"

def img_block(uri, left=0, top=0, w=1280, h=720):
    return (f"  <Image src='{uri}' style={{{{ position: 'absolute', left: {left}, top: {top}, width: {w}, height: {h} }}}} />\n")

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

def slide(blocks):
    return ("<Slide style={{ padding: 0, " + BG_STYLE + " }}>\n" + blocks + "</Slide>\n")

def card_uri(path, w, h, bg, centering=(0.5, 0.5), radius=14, scale=2):
    """Cat anh theo dung khung the (ti le that), bo goc tron radius*scale, nen lap bang mau nen."""
    from PIL import Image, ImageDraw, ImageOps
    W, H = w * scale, h * scale
    im = ImageOps.fit(Image.open(path).convert('RGB'), (W, H), Image.LANCZOS, centering=centering)
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=radius * scale, fill=255)
    out = Image.new('RGB', (W, H), bg)
    out.paste(im, (0, 0), mask)
    buf = io.BytesIO()
    out.save(buf, 'JPEG', quality=88, optimize=True, subsampling=0)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

# The anh noi dung (bo goc tron, lap nen mau cua vung the tren tech-hud-content-bg)
CITY_URI = card_uri(os.path.join(ASSETS, 'tech-hud-img-city.png'), 524, 250, '#0a1223', (0.5, 0.55))
DEVICE_URI = card_uri(os.path.join(ASSETS, 'tech-hud-img-device.png'), 524, 190, '#091120', (0.5, 0.55))
COMMUNITY_URI = card_uri(os.path.join(ASSETS, 'tech-hud-img-community.png'), 470, 460, '#0c1225', (0.5, 0.45))

if __name__ == '__main__':
    os.makedirs(SLIDE_OUT, exist_ok=True)

    # 1. COVER: anh nen (da co HUD) + topbar + tieu de + phu de + CTA
    c = [img_block(BG_URI), topbar()]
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
    open(os.path.join(SLIDE_OUT, 'tech-hud-cover.slide'), 'w', encoding='utf-8').write(slide(''.join(c)))

    # 2. CONTENT: nen noi dung + orb goc phai tren + chu trai + 2 the anh phai
    c2 = [img_block(CBG_URI), img_block(ORB_URI, 990, 16, 360, 360), topbar()]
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
    c2.append(img_block(CITY_URI, 700, 128, 524, 250))
    c2.append(img_block(DEVICE_URI, 700, 398, 524, 190))
    open(os.path.join(SLIDE_OUT, 'tech-hud-content.slide'), 'w', encoding='utf-8').write(slide(''.join(c2)))

    # 3. CONTENT: nen noi dung + orb goc trai duoi + anh trai + chu phai
    c3 = [img_block(CBG_URI), img_block(ORB_URI, 30, 300, 380, 380), topbar()]
    c3.append(img_block(COMMUNITY_URI, 56, 128, 470, 460))
    c3.append("  <Box style={{ position: 'absolute', left: 570, top: 136, width: 654 }}>\n"
              "    <Text style={{ fontSize: 56, fontWeight: 900, letterSpacing: 2, color: '#f2fbfd', lineHeight: 1.08 }}>CÔNG NGHỆ<br />VÌ CỘNG ĐỒNG</Text>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 800, letterSpacing: 1, color: '#3fe0ec', marginTop: 24 }}>MỞ RỘNG CƠ HỘI HỌC</Text>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4', lineHeight: 1.32, marginTop: 8 }}>Lớp học trực tuyến đưa giáo viên giỏi tới nơi thiếu người dạy nhất.</Text>\n"
              "  </Box>\n")
    open(os.path.join(SLIDE_OUT, 'tech-hud-split.slide'), 'w', encoding='utf-8').write(slide(''.join(c3)))

    # 4. SECTION: nen noi dung + orb giua + tieu de
    c4 = [img_block(CBG_URI), img_block(ORB_URI, 440, 150, 400, 400), topbar()]
    c4.append("  <Box style={{ position: 'absolute', left: 0, top: 280, width: 1280, alignItems: 'center' }}>\n"
              "    <Text style={{ fontSize: 96, fontWeight: 900, letterSpacing: 8, color: '#ffffff', lineHeight: 1 }}>TƯƠNG LAI SỐ</Text>\n"
              "  </Box>\n")
    c4.append("  <Box style={{ position: 'absolute', left: 0, top: 404, width: 1280, alignItems: 'center' }}>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9b9c4' }}>Ba trụ cột: hạ tầng, dữ liệu, con người</Text>\n"
              "  </Box>\n")
    open(os.path.join(SLIDE_OUT, 'tech-hud-section.slide'), 'w', encoding='utf-8').write(slide(''.join(c4)))

    for f in ('tech-hud-cover.slide', 'tech-hud-content.slide', 'tech-hud-split.slide', 'tech-hud-section.slide'):
        print(f, os.path.getsize(os.path.join(SLIDE_OUT, f)))
