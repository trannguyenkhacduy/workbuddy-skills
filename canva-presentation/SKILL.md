---
name: canva-presentation
description: Thiết kế thuyết trình theo phong cách Canva Education (bento, bold geometric, pastel handdrawn, notebook, retro, editorial, clean academic, colorful illustrative, minh hoạ đêm Đông Á, tech HUD) rồi tự động xuất ra .pptx bằng pipeline slidep. Bố cục, palette hex và thứ tự slide học từ các style được dùng nhiều nhất trong kho template Canva Education; mọi chữ ≥ 24 pt, font tiếng Việt an toàn, có script kiểm tra sau khi xuất. Dùng khi người dùng nhờ "làm slide kiểu Canva", "thuyết trình giống Canva", "slide đẹp như Canva", "thiết kế presentation Canva", "slide học tập", "slide bảo vệ", "xuất pptx kiểu Canva".
agent_created: true
---

# Canva Presentation — slide kiểu Canva, xuất thẳng ra .pptx

## Mục đích

Làm bộ slide đẹp theo ngôn ngữ thị giác của Canva Education (khối màu, bo góc, chữ lớn, bento, thẻ số liệu) nhưng xuất thành file `.pptx` thật, mở được bằng PowerPoint, chữ tiếng Việt không lỗi dấu, mọi cỡ chữ ≥ 24 pt.

Hai nguyên tắc không nhân nhượng:

- **Không in tên phong cách lên slide** (không có dòng "Style: Bento", "Palette Pastel"...). Đó là chỉ dẫn cho người làm, không phải nội dung cho người xem.
- **Tiêu đề nêu ý, không dán nhãn rỗng**: "Vì sao túi ni lông rẻ hơn chi phí thu gom" tốt hơn "Tổng quan". Theo `../ai-tell-audit/references/luat-vang-cho-video.md`.

## Kho phong cách (chọn 1, không trộn)

Chi tiết palette hex, font, bán kính bo, đồ hoạ trang trí: `references/phong-cach-canva.md`.

Tài nguyên dùng lại được ở phần mềm khác (palette `.gpl/.css/.json`, hình SVG/PNG, `.pptx` mẫu): `../kho-tai-nguyen/` — xem `../kho-tai-nguyen/README.md`.

| Mã | Phong cách | Dùng khi | Nét nhận diện |
|---|---|---|---|
| `bento` | Bento / Shape Theory | Tổng quan nhiều mục, recap, project board | Ô chữ nhật bo góc không đều, mỗi ô một ý, xen ô đặc và ô trắng |
| `bold-geo` | Bold Geometric | Nhóm học sinh, bảo vệ, báo cáo có luận điểm mạnh | Chữ cực lớn, góc vuông, mảng màu tương phản, nền kem |
| `pastel` | Pastel Handdrawn | Lớp nhỏ, thuyết trình nhẹ, câu lạc bộ | Nền off-white, 3 màu pastel, bo tròn lớn, hình tròn/khối mềm |
| `notebook` | Notebook / Lined | Ghi chú, hướng dẫn học, tổng hợp kiến thức | Nền giấy có dòng kẻ, gáy đỏ, dải highlighter sau từ khoá |
| `retro` | Retro / Vintage | Lịch sử, văn học, trò chơi ôn tập | Kem – nâu – cam đất, viền dày, chữ serif đậm |
| `editorial` | Editorial / Opt-Out | Bảo vệ luận văn, báo cáo nghiên cứu, chủ đề "nghiêm" | Serif tiêu đề, nền off-white, đường kẻ mảnh, cột chữ hẹp |
| `clean` | Clean Minimal Academic | Báo cáo môn học, seminar, số liệu | Trắng/xám nhạt, 1 màu nhấn, nhiều khoảng trắng, không trang trí thừa |
| `colorful` | Colorful Illustrative | Tiểu học, workshop, nội dung cộng đồng | Nền trắng, 4–5 màu tươi, bo tròn, badge/sticker |
| `dem-dong-a` | Minh hoạ đêm Đông Á | Bìa lễ hội, văn hoá, lịch sử, chủ đề phương Đông | Nền trời đêm teal, chủ thể công trình giữa trang, tiền cảnh sóng/mây phủ chân, 1 điểm sáng đối trọng, vật bay chéo, nét cong + vân mảnh — xem `references/phong-cach-dem-dong-a.md` |
| `tech-hud` | Đêm xanh công nghệ (HUD) | Chủ đề công nghệ, AI, khoa học, khởi nghiệp, báo cáo số liệu hiện đại | Nền navy gần đen, 1 quả cầu/đối tượng phát sáng giữa trang, tiêu đề in hoa khổng lồ đè lên, thanh trên + HUD dưới đối xứng, nhấn cyan — xem `references/phong-cach-tech-hud.md` |

Chọn theo **người nghe và bối cảnh**, không theo sở thích: lớp nhỏ → `pastel`/`colorful`; bảo vệ/luận văn → `editorial`/`clean`; báo cáo nhóm có luận điểm → `bold-geo`; tổng hợp nhiều mục → `bento`.

## Quy trình 6 bước

### Bước 1 — Chốt brief (1 lượt hỏi, tối đa 3 câu)

Chủ đề + luận điểm chính, người nghe, số slide (mặc định 10–12), ngôn ngữ, có ảnh/biểu đồ thật không. Thiếu thì tự chọn mặc định hợp lý và nói rõ một dòng, không hỏi dây dưa.

### Bước 2 — Viết `DESIGN.md` trong thư mục dự án

Sao token của phong cách đã chọn thành 6 dòng cố định để mọi slide dùng chung:

```
style: bento
bg: #fdfcfb | ink: #3f382f | accent1: #a12c12 | accent2: #f5be57 | soft: #e9e6dd
font-display: Arial (800, letterSpacing -0.5) | font-body: Arial
radius: 28 | decor: ô màu đặc + ô trắng xen kẽ, không viền
```

### Bước 3 — Lập `deck_plan.json`

Mỗi slide một mục: `{ "n": 1, "layout": "cover-split", "title": "...", "body": [...], "note": "..." }`. Layout lấy từ `references/bo-cuc-slide.md`. Thứ tự slide theo mẫu trong `references/phong-cach-canva.md` (mục "Thứ tự slide").

### Bước 4 — Xuất .pptx (pipeline slidep)

```bash
# 1) tạo file rỗng
slidep create "<project_dir>/<tên>.pptx"
# 2) với từng trang, sau khi viết slides/NN.slide
slidep page append "<project_dir>/<tên>.pptx" --dsl-file "slides/NN.slide"
# 3) nếu có cảnh báo, xem chi tiết rồi sửa đúng trang đó
slidep lint "<project_dir>/<tên>.pptx" --dsl-file "slides/NN.slide" --page-index <N>
slidep page replace "<project_dir>/<tên>.pptx" --page-index <N> --dsl-file "slides/NN.slide"
```

- Tạo file xong gọi `present_files` ngay để người dùng thấy tiến độ.
- `page append` chỉ ghi khi trang đạt kiểm tra; lỗi thì sửa `.slide` rồi chạy lại, không bỏ qua.
- **Cấm tuyệt đối** chụp màn hình / render slide để tự kiểm tra (luật của `workbuddy-pptx`). Kiểm bằng lint và bằng script ở bước 5.
- Cần cú pháp component khác (Chart, Table, Image, Animation, FAIcon): đọc tài liệu trong skill `workbuddy-pptx`, mục `references/dsl/`.

### Bước 5 — Kiểm tra máy trước khi giao

```bash
python "<thư-mục-skill>/scripts/check_pptx.py" "<project_dir>/<tên>.pptx"
```

Script báo: số slide, cỡ chữ nhỏ nhất (pt), danh sách font, số chữ < 24 pt. Không đạt thì sửa `.slide` rồi `page replace`, chạy lại đến khi đạt.

### Bước 6 — Giao

`present_files` file `.pptx` (kèm `cwd` là thư mục dự án). Tóm tắt 3–5 dòng: số slide, phong cách đã chọn, thứ tự nội dung, chỗ nào cần người dùng thay ảnh/số liệu thật.

## Ràng buộc cứng (tóm tắt — chi tiết ở `references/quy-tac-ky-thuat.md`)

1. Canvas 1280×720; chỉ `display: 'flex'`; không `grid`, không `calc()`; file `.slide` kết thúc bằng biểu thức `<Slide>`.
2. `fontSize` DSL ≥ **32** cho mọi chữ (tương đương 24 pt PowerPoint; 1 DSL px = 0,75 pt). Tiêu đề slide 40–48, tiêu đề trang bìa 72–96, số liệu lớn 96–140.
3. Font tiếng Việt: **Arial** (sans) và **Times New Roman** (serif) — hai font duy nhất có đủ dấu tiếng Việt trong slidep. Không dùng font CJK (Microsoft YaHei, 方正...) cho chữ Việt. **Bắt buộc** đặt `fontFamily: 'Arial', eaFontFamily: 'Arial'` trên `<Slide style>`: nếu thiếu, slidep kiểm chữ Việt hai dấu (Ề, Ộ, Ủ, Ạ…) bằng font Đông Á mặc định Microsoft YaHei và báo `Font Microsoft YaHei lacks characters`.
4. Vùng an toàn: `padding` 48–64; tổng chiều cao nội dung ≤ `720 − 2×padding`; hình trang trí tuyệt đối phải nằm trọn trong canvas để không bị cảnh báo tràn.
5. Mỗi slide một thông điệp; mỗi đoạn chữ ≤ 2 dòng, ≤ 12 từ mỗi dòng; không dán đoạn văn lên slide.
6. Không bịa số liệu, không bịa nguồn. Thiếu số thì ghi rõ "số liệu minh hoạ" trong báo cáo ngoài slide.
