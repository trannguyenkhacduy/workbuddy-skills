---
name: kho-tai-nguyen
description: Kho tài nguyên dùng chung của các phong cách đã phân tích (10 palette Canva: bento, bold-geo, pastel, notebook, retro, editorial, clean, colorful, dem-dong-a, tech-hud) — palette .gpl/.css/.json/.txt, hình nền SVG + PNG 1280×720, mẫu .pptx và .slide. Dùng khi người dùng muốn "lấy palette/màu của style X", "dùng lại tài nguyên đã phân tích", "lấy hình nền/nền slide", "tạo file mới theo phong cách đã phân tích" trong Canva, Figma, Photoshop, PowerPoint, Google Slides, Word hay web.
agent_created: true
---

# Kho tài nguyên đã phân tích

Mọi thứ rút ra từ các thiết kế Canva đã phân tích, gom thành tệp **dùng được ngay** ở nhiều phần mềm. Danh mục máy đọc: `index.json`.

## Lấy gì — ở đâu

| Cần | Lấy | Ghi chú |
|---|---|---|
| Palette cho GIMP / Inkscape / Krita | `styles/<mã>/palette.gpl` | Nhập bảng màu (Swatches → Import) |
| Màu cho Canva / Office (dán tay) | `styles/<mã>/palette.txt` | Mỗi dòng 1 hex, kèm tên vai trò ở `palette.json` |
| Biến CSS cho web | `styles/<mã>/palette.css` | `:root { --nen: #...; }` |
| Figma variables / code | `styles/<mã>/palette.json` | `[{ "vai_tro", "hex" }]` |
| Hình nền raster (PNG) | `styles/<mã>/assets/*.png` | Ảnh sinh bằng mô hình tạo ảnh từ ảnh thiết kế gốc: `dem-dong-a-art.png` (1920×1080), `tech-hud-bg.png`, `tech-hud-content-bg.png` (1920×1080), `tech-hud-orb.png` (640×640, tách nền), 3 ảnh thẻ `tech-hud-img-city.png`, `tech-hud-img-device.png` (1920×1080), `tech-hud-img-community.png` (1600×1600) |
| Nét vector phụ | `styles/tech-hud/assets/tech-hud-hud.svg` | Thanh HUD nét thẳng khi cần ghép vào tệp khác |
| Slide mẫu mở ngay | `templates/*.pptx` | `dem-dong-a.pptx` (2 trang), `tech-hud.pptx` (4 trang), `bo-cuc-12.pptx` (12 bố cục) |
| Slide mẫu cho slidep | `../canva-presentation/references/mau-slide/*.slide` | `slidep page append <file>.pptx --dsl-file <path>` |
| Ảnh xem trước bố cục | `styles/<mã>/preview.png` | Ảnh mô phỏng có chữ, không phải ảnh chụp slide |

Chỉ 2 style có hình: `dem-dong-a` (nền đêm Đông Á) và `tech-hud` (nền bìa + nền nội dung + quả cầu tách nền + HUD). **Mọi hình là ảnh raster sinh bằng mô hình tạo ảnh từ ảnh thiết kế gốc** — không vẽ lại bằng khối vector; cần chủ đề/màu khác thì sinh ảnh mới. 8 style còn lại có palette + bố cục trong `../canva-presentation/references/phong-cach-canva.md` và 12 mẫu bố cục trong `templates/bo-cuc-12.pptx`.

## Quy trình khi người dùng nhờ dùng lại tài nguyên

1. Xác định chủ đề + bối cảnh → chọn **một** mã style (bảng trong `README.md`). Không trộn 2 style trong một tệp.
2. Lấy đúng tệp theo bảng trên; giữ nguyên palette, chỉ đổi chữ/ảnh.
3. Giữ tỷ lệ màu của style (60–30–10; riêng `dem-dong-a`, `tech-hud`: 80–85% tối / 10–15% nhấn).
4. Chữ trong slide ≥ 24 pt (32 DSL); font tiếng Việt: Arial, Times New Roman. Dựng bằng slidep thì đặt `fontFamily: 'Arial', eaFontFamily: 'Arial'` trên `<Slide style>`.
5. Tạo tệp mới trong thư mục dự án của người dùng, **không sửa tệp trong kho**.

## Sinh lại kho (khi sửa script hoặc thêm style)

```bash
cd scripts
python gen_dem_dong_a.py     # 2 .slide (đọc sẵn dem-dong-a-art.png)
python gen_tech_hud.py       # 4 .slide (đọc sẵn tech-hud-bg.png, tech-hud-content-bg.png, tech-hud-orb.png, tech-hud-img-city/device/community.png)
python build_kho.py          # palette.* + README từng style + index.json
python make_previews.py      # preview.png (cần PIL + Arial Windows)
python build_templates.py    # 3 tệp pptx (cần slidep; tự chạy check_pptx.py)
```

Thêm style mới: thêm mục vào `PALETTES` trong `build_kho.py` (và `EXTRA` nếu có tài nguyên hình).
