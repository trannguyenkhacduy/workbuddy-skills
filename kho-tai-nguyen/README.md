# Kho tài nguyên đã phân tích

Nơi gom mọi thứ đã phân tích từ các thiết kế Canva thành **tệp dùng được ngay**, không phụ thuộc một phần mềm nào: palette cho GIMP/Inkscape/Krita/CSS/Canva, hình SVG + PNG cho Figma/Photoshop/Illustrator, và `.pptx` mở thẳng trong PowerPoint/Google Slides/Keynote.

Cập nhật lần cuối: 2026-12-31 · Danh mục máy đọc: [`index.json`](index.json)

## 10 phong cách

| Mã | Tên | Dùng khi | Palette | Hình / mẫu |
|---|---|---|---|---|
| `bento` | Bento / Shape Theory | Tổng quan nhiều mục, recap | 7 màu | — |
| `bold-geo` | Bold Geometric | Báo cáo nhóm, luận điểm mạnh | 5 màu | — |
| `pastel` | Pastel Handdrawn | Lớp nhỏ, câu lạc bộ | 6 màu | — |
| `notebook` | Notebook / Lined | Ghi chú, tổng hợp kiến thức | 6 màu | — |
| `retro` | Retro / Vintage | Lịch sử, văn học, ôn tập | 6 màu | — |
| `editorial` | Editorial / Opt-Out | Luận văn, báo cáo nghiên cứu | 4 màu | — |
| `clean` | Clean Minimal Academic | Seminar, báo cáo số liệu | 5 màu | — |
| `colorful` | Colorful Illustrative | Tiểu học, workshop | 6 màu | — |
| `dem-dong-a` | Minh hoạ đêm Đông Á | Bìa lễ hội, văn hoá, lịch sử | 22 màu | PNG 1920×1080 + 2 trang pptx |
| `tech-hud` | Đêm xanh công nghệ (HUD) | Công nghệ, AI, khởi nghiệp | 19 màu | PNG (nền bìa, nền nội dung 1920×1080, quả cầu tách nền, 3 ảnh thẻ nội dung) + HUD + 4 trang pptx |

Phân tích chi tiết (bố cục, lý do đẹp, bảng "ô cần thay"): `../canva-presentation/references/phong-cach-canva.md` cho 8 style đầu, `phong-cach-dem-dong-a.md` và `phong-cach-tech-hud.md` cho hai style có hình.

## Cấu trúc

```
kho-tai-nguyen/
├─ index.json                  # danh mục máy đọc: id, mô tả, palette, assets
├─ styles/<mã>/
│   ├─ README.md               # bảng palette + cách dùng + link phân tích
│   ├─ palette.gpl             # GIMP / Inkscape / Krita
│   ├─ palette.css             # biến CSS :root
│   ├─ palette.txt             # hex trần, dán nhanh vào Canva / Office
│   ├─ palette.json            # [{vai_tro, hex}] cho Figma variables / code
│   ├─ preview.png             # ảnh mô phỏng bố cục có chữ (style có hình)
│   └─ assets/*.png, *.svg     # ảnh raster sinh bằng mô hình tạo ảnh (PNG) + vài nét vector phụ (HUD)
├─ templates/
│   ├─ dem-dong-a.pptx         # 2 trang: hình thuần + bìa có chữ
│   ├─ tech-hud.pptx           # 4 trang: bìa, nội dung 2 cột, nội dung ảnh trái, chuyển mục
│   └─ bo-cuc-12.pptx          # 12 bố cục Canva dùng chung (bìa, bento, timeline, quote…)
└─ scripts/                    # sinh lại toàn bộ kho
```

## Lấy gì cho phần mềm nào

| Phần mềm | Lấy tệp | Cách dùng |
|---|---|---|
| PowerPoint / Google Slides / Keynote | `templates/*.pptx` | Mở → nhân bản trang → thay chữ, thay thẻ ảnh |
| Canva | `styles/<mã>/palette.txt` + `assets/*.svg` | Upload SVG làm hình nền; dán hex vào ô màu (Canva nhận hex trực tiếp) |
| Figma | `assets/*.svg`, `palette.json` | Kéo SVG vào canvas; tạo Variables từ hex trong `palette.json` |
| Photoshop / Illustrator | `assets/*.svg`, `assets/*.png`, `palette.gpl` | Mở SVG (vector) hoặc PNG 1280×720; nạp `.gpl` vào Swatches |
| GIMP / Krita / Inkscape | `palette.gpl` | Bảng màu → Nhập bảng màu → chọn tệp `.gpl` |
| Web / app | `palette.css`, `palette.json`, `assets/*.svg` | `@import` biến CSS; SVG đặt làm `<img>` hoặc nền |
| Word / báo cáo | `preview.png` + `palette.txt` | Chèn ảnh bìa, tô màu theo hex |
| slidep (skill `canva-presentation`) | `../canva-presentation/references/mau-slide/*.slide` | `slidep page append <file>.pptx --dsl-file <đường-dẫn>` |

## Quy tắc khi dùng lại

- **Không trộn hai phong cách trong một tệp.** Chọn 1 mã ở bảng trên rồi bám palette của mã đó.
- Giữ tỷ lệ màu của style: 60–30–10 (nền – khối – nhấn); hai style tối (`dem-dong-a`, `tech-hud`) là 80–85% tối / 10–15% nhấn.
- Mọi chữ trong slide ≥ 24 pt (32 DSL); font tiếng Việt an toàn: **Arial**, **Times New Roman**.
- Dựng lại bằng slidep: nhớ `fontFamily: 'Arial', eaFontFamily: 'Arial'` trên `<Slide style>` (xem `canva-presentation/references/quy-tac-ky-thuat.md` mục 3).
- **Không vẽ lại hình bằng khối vector** — mọi hình nền/chủ thể là ảnh PNG sinh bằng mô hình tạo ảnh từ ảnh thiết kế gốc (`styles/*/assets/*.png`); cần chủ đề/màu khác thì sinh ảnh mới rồi thay tệp.
- `preview.png` là ảnh mô phỏng bố cục (ghép chữ bằng Arial lên hình nền đã xuất), không phải ảnh chụp slide.

## Sinh lại kho

```bash
cd scripts
python gen_dem_dong_a.py     # -> 2 .slide (đọc sẵn dem-dong-a-art.png)
python gen_tech_hud.py       # -> 4 .slide (đọc sẵn tech-hud-bg.png, tech-hud-content-bg.png, tech-hud-orb.png, tech-hud-img-city/device/community.png)
python build_kho.py          # -> palette.* + README.md cho 10 style + index.json
python make_previews.py      # -> styles/*/preview.png (cần PIL + Arial Windows)
```

`templates/*.pptx` dựng lại bằng `python build_templates.py` (gọi slidep + tự chạy `check_pptx.py`). `gen_dem_dong_a.py` / `gen_tech_hud.py` chỉ đọc ảnh PNG có sẵn trong `assets/` (ảnh raster sinh bằng mô hình tạo ảnh — script không tự sinh lại được ảnh).
