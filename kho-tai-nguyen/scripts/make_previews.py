# -*- coding: utf-8 -*-
"""Ghep preview.png (mo phong bo cuc co chu) tu hinh nen da xuat.
Can PIL + font Arial cua Windows. Chay: python make_previews.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.abspath(os.path.join(BASE, '..'))
FONT_B = 'C:/Windows/Fonts/arialbd.ttf'
FONT_R = 'C:/Windows/Fonts/arial.ttf'


def font(size, bold):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


def text(d, x, y, s, size, bold, col, ls=0, anchor='la'):
    f = font(size, bold)
    if ls == 0:
        d.text((x, y), s, font=f, fill=col, anchor=anchor)
        return
    w = sum(d.textlength(c, font=f) for c in s) + ls * (len(s) - 1)
    if anchor in ('ma', 'mt'):
        x -= w / 2
    elif anchor in ('ra', 'rt'):
        x -= w
    for c in s:
        d.text((x, y), c, font=f, fill=col)
        x += d.textlength(c, font=f) + ls


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def preview_dem_dong_a():
    p = os.path.join(KHO, 'styles', 'dem-dong-a')
    im = Image.open(os.path.join(p, 'assets', 'dem-dong-a-art.png')).convert('RGB')
    if im.size != (1280, 720):
        im = im.resize((1280, 720), Image.LANCZOS)
    # dai toi duoi (mo phong gradient 180deg: 0 -> .88 -> 1)
    scrim = Image.new('RGB', (1280, 340), hex2rgb('#042a3e'))
    mask = Image.new('L', (1280, 340))
    px = mask.load()
    for yy in range(340):
        t = yy / 339
        a = 0.0 if t < 0.46 else (t - 0.46) / 0.54 * 1.0
        a = min(1.0, a * 1.0 + (0.88 - 0.0) * 0)  # don gian hoa
        v = int(255 * (0.0 if t < 0.2 else min(1.0, (t - 0.2) / 0.6)))
        for xx in range(1280):
            px[xx, yy] = v
    im.paste(scrim, (0, 380), mask)
    d = ImageDraw.Draw(im)
    text(d, 64, 418, 'CHUYÊN ĐỀ VĂN HOÁ', 32, True, '#f2a35e', 4)
    text(d, 64, 466, 'ĐÊM TRĂNG', 96, True, '#f3ecd2', 2)
    text(d, 64, 577, 'Lễ hội trăng rằm phương Đông', 32, False, '#a9d0dc')
    im.save(os.path.join(p, 'preview.png'))


def preview_tech_hud():
    p = os.path.join(KHO, 'styles', 'tech-hud')
    im = Image.open(os.path.join(p, 'assets', 'tech-hud-bg.png')).convert('RGB')
    if im.size != (1280, 720):
        im = im.resize((1280, 720), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    text(d, 56, 34, 'LARANA. INC.', 32, True, '#bff3fb', 2)
    text(d, 1170, 34, 'Liên hệ', 32, False, '#c9d6de', 0, 'ra')
    text(d, 1170 - 106 - 24, 34, 'Giới thiệu', 32, False, '#c9d6de', 0, 'ra')
    text(d, 1170 - 106 - 24 - 139 - 24, 34, '‹ Trang chủ ›', 32, True, '#3fe0ec', 0, 'ra')
    for i in range(3):
        d.rectangle([1196, 42 + i * 15, 1236, 47 + i * 15], fill='#3fe0ec')
    text(d, 640, 232, 'CÔNG NGHỆ', 132, True, '#ffffff', 10, 'ma')
    text(d, 64, 470, 'Công nghệ kết nối thế giới', 32, False, '#a9b9c4')
    text(d, 64, 513, 'và mở ra cơ hội mới.', 32, False, '#a9b9c4')
    text(d, 1166, 468, 'BẮT ĐẦU TRÌNH BÀY', 32, True, '#3fe0ec', 3, 'ra')
    d.ellipse([1180, 468, 1220, 508], fill='#3fe0ec')
    text(d, 1200, 487, '›', 34, True, '#062033', 0, 'mm')
    im.save(os.path.join(p, 'preview.png'))


if __name__ == '__main__':
    preview_dem_dong_a()
    preview_tech_hud()
    print('preview xong')
