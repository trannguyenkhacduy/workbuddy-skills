#!/usr/bin/env python3
"""Chuan bi anh chung cu (anh chup man hinh TRUOC / SAU khi sua) cho deck monochrom.

Chuc nang:
- Chuyen anh sang grayscale de tuyet doi monochrom (dung --keep-color neu nguoi dung bat buoc).
- Ve khung khoanh vung "cho A" sac net (vien den ngoai + vien trang trong de noi tren moi nen).
- Tao ban phong to (zoom crop) vung cho A de nguoi nghe doc duoc chu nho tren slide.
- In ra JSON chua duong dan file output, kich thuoc va toa do hotspot theo % (de HTML dat khung tuong tac dung vi tri).

Vi du:
  python prep_evidence_image.py shot1.png --out-before before_a.png --out-zoom before_a_zoom.png --box 320,180,420,210 --hotspot-json hs.json
"""
import argparse
import json
import os

from PIL import Image, ImageDraw, ImageOps


def parse_box(s):
    parts = [int(x.strip()) for x in s.split(",")]
    if len(parts) != 4:
        raise ValueError("--box phai co dang x,y,w,h (vi du 320,180,420,210)")
    x, y, w, h = parts
    if w <= 0 or h <= 0:
        raise ValueError("w va h cua --box phai lon hon 0")
    return x, y, w, h


def draw_box(im, rect, outer_w=5):
    x0, y0, x1, y1 = rect
    draw = ImageDraw.Draw(im)
    # Outer white halo then thick black frame so the marker stands out on any grayscale tone
    halo = outer_w + 4
    draw.rectangle([x0 - halo // 2, y0 - halo // 2, x1 + halo // 2, y1 + halo // 2], outline=(255, 255, 255), width=halo)
    draw.rectangle([x0, y0, x1, y1], outline=(0, 0, 0), width=outer_w)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", help="Anh chup goc (png/jpg/webp)")
    ap.add_argument("--out-before", required=True, help="Duong dan anh output co khung khoanh")
    ap.add_argument("--out-zoom", default="", help="Duong dan anh phong to vung cho A (neu co --box)")
    ap.add_argument("--box", default="", help="Toa do cho A theo pixel: x,y,w,h (tren anh goc)")
    ap.add_argument("--pad", type=int, default=48, help="Le rong them xung quanh vung zoom (px)")
    ap.add_argument("--keep-color", action="store_true", help="Giữ mau goc neu bat buoc (mac dinh grayscale)")
    ap.add_argument("--max-width", type=int, default=1800, help="Gioi han chieu rong anh output")
    ap.add_argument("--hotspot-json", default="", help="Luu metadata hotspot (%) vao file JSON nay")
    args = ap.parse_args()

    im = Image.open(args.input)
    im = ImageOps.exif_transpose(im).convert("RGB")
    orig_w, orig_h = im.size

    if not args.keep_color:
        im = ImageOps.grayscale(im).convert("RGB")

    box = parse_box(args.box) if args.box else None
    if box:
        x, y, w, h = box
        x0 = max(0, min(orig_w - 1, x))
        y0 = max(0, min(orig_h - 1, y))
        x1 = max(x0 + 1, min(orig_w, x + w))
        y1 = max(y0 + 1, min(orig_h, y + h))
        draw_box(im, (x0, y0, x1, y1))
    else:
        x0 = y0 = x1 = y1 = None

    # Resize main image preserving aspect ratio
    if im.width > args.max_width:
        ratio = args.max_width / im.width
        im = im.resize((args.max_width, int(im.height * ratio)), Image.Resampling.LANCZOS)

    out_before = os.path.abspath(args.out_before)
    os.makedirs(os.path.dirname(out_before), exist_ok=True)
    im.save(out_before)

    zoom_path = ""
    if box and args.out_zoom:
        # Crop from original (clean, without the black border drawn on the main image) for crisp zoom
        clean = Image.open(args.input)
        clean = ImageOps.exif_transpose(clean).convert("RGB")
        if not args.keep_color:
            clean = ImageOps.grayscale(clean).convert("RGB")
        zx0 = max(0, x0 - args.pad)
        zy0 = max(0, y0 - args.pad)
        zx1 = min(orig_w, x1 + args.pad)
        zy1 = min(orig_h, y1 + args.pad)
        crop = clean.crop((zx0, zy0, zx1, zy1))
        # Inner box coordinates inside zoom crop (relative to padded crop)
        draw_box(crop, (x0 - zx0, y0 - zy0, x1 - zx0, y1 - zy0), outer_w=4)
        # Upscale small crops so text is legible on a 720p slide
        if crop.width < 1000:
            scale = min(3.0, 1000 / crop.width)
            crop = crop.resize((int(crop.width * scale), int(crop.height * scale)), Image.Resampling.LANCZOS)
        crop = ImageOps.expand(crop, border=2, fill=(0, 0, 0))
        zoom_path = os.path.abspath(args.out_zoom)
        os.makedirs(os.path.dirname(zoom_path), exist_ok=True)
        crop.save(zoom_path)

    meta = {
        "before_image": out_before,
        "zoom_image": zoom_path,
        "original_size": [orig_w, orig_h],
        "hotspot_percent": (
            {
                "x": round(x0 / orig_w * 100, 2),
                "y": round(y0 / orig_h * 100, 2),
                "w": round((x1 - x0) / orig_w * 100, 2),
                "h": round((y1 - y0) / orig_h * 100, 2),
            }
            if box
            else None
        ),
        "grayscale": not args.keep_color,
    }
    if args.hotspot_json:
        with open(os.path.abspath(args.hotspot_json), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
