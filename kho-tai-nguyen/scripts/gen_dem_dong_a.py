# -*- coding: utf-8 -*-
"""Sinh 2 mau slide 'dem-dong-a' cho slidep TU ANH RASTER THAT.
Anh: ../styles/dem-dong-a/assets/dem-dong-a-art.png (1920x1080, sinh bang mo hinh
tao anh tu anh thiet ke Canva goc) - khong ve lai bang khoi vector.
Chay: python gen_dem_dong_a.py
"""
import base64, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.join(BASE, '..')
ASSETS = os.path.join(KHO, 'styles', 'dem-dong-a', 'assets')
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

ART = data_uri(os.path.join(ASSETS, 'dem-dong-a-art.png'), (1280, 720), 'JPEG', 90)
BG = "background: '#042a3e', position: 'relative', fontFamily: 'Arial', eaFontFamily: 'Arial'"

def slide(blocks):
    return ("<Slide style={{ padding: 0, " + BG + " }}>\n" + blocks + "</Slide>\n")

if __name__ == '__main__':
    os.makedirs(SLIDE_OUT, exist_ok=True)
    img = f"  <Image src='{ART}' style={{{{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}}} />\n"

    # 1. HINH THUAN (nen/hinh nen)
    open(os.path.join(SLIDE_OUT, 'dem-dong-a-art.slide'), 'w', encoding='utf-8').write(slide(img))

    # 2. BIA: hinh + dai toi duoi + khoi chu
    cover = img
    cover += ("  <Box style={{ position: 'absolute', left: 0, top: 380, width: 1280, height: 340, background: 'linear-gradient(180deg, rgba(4,42,62,0) 0%, rgba(4,42,62,0.88) 46%, #042a3e 100%)' }} />\n")
    cover += ("  <Box style={{ position: 'absolute', left: 64, top: 418, width: 900, flexDirection: 'column' }}>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 700, letterSpacing: 4, color: '#f2a35e', lineHeight: 1.2 }}>CHUYÊN ĐỀ VĂN HOÁ</Text>\n"
              "    <Text style={{ fontSize: 96, fontWeight: 900, letterSpacing: 2, color: '#f3ecd2', lineHeight: 1.05, marginTop: 8 }}>ĐÊM TRĂNG</Text>\n"
              "    <Text style={{ fontSize: 32, fontWeight: 400, color: '#a9d0dc', lineHeight: 1.2, marginTop: 10 }}>Lễ hội trăng rằm phương Đông</Text>\n"
              "  </Box>\n")
    open(os.path.join(SLIDE_OUT, 'dem-dong-a-cover.slide'), 'w', encoding='utf-8').write(slide(cover))
    for f in ('dem-dong-a-art.slide', 'dem-dong-a-cover.slide'):
        print(f, os.path.getsize(os.path.join(SLIDE_OUT, f)))
