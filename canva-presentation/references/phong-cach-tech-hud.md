# `tech-hud` — Đêm xanh công nghệ (quầng sáng – quả cầu phát sáng – HUD)

Phân tích template Canva thật: **"Black Blue Futuristic Technology Presentation"** (Hemerastd's team), link `canva.com/templates/EAGfa8OvyS8/`, presentation 16:9. Ảnh xem trước lấy qua `og:image` (400×225) và ảnh chụp trang template; thấy được **trang bìa + 4 trang nội dung** — phân tích dựa trên 5 trang đó. Mục đích: tách công thức để dựng lại với chủ đề, ảnh, màu khác.

## 1. Giải mã bố cục: 7 lớp

| Lớp (dưới → trên) | Thành phần | Vị trí / kích thước | Vai trò |
|---|---|---|---|
| 1. Nền | Navy gần đen `#060d19` → `#0a1c30`, có quầng radial teal `#0d5873` loé sau chủ thể | Toàn khung | Nền tối tuyệt đối để mọi thứ khác phát sáng |
| 2. Mạng lưới | Điểm nối + đường mảnh xanh `#1f5570`, mờ ~0.35 | Rải khắp nền, thưa | Chi tiết "hệ thống", không bao giờ tranh chữ |
| 3. Chủ thể phát sáng | Quả cầu (orb) xanh dương → cyan, viền sáng, **vòng vỡ** trắng xám `#d3dadc`, bụi sáng — **ảnh raster** (PNG), không vẽ lại bằng khối vector | Bìa: giữa trang, ~28% bề ngang; trang nội dung: thu nhỏ ở góc | **Điểm sáng duy nhất** — mắt vào đây trước |
| 4. Tiêu đề khổng lồ | 1 từ in hoa, giãn chữ, trắng `#ffffff`, đè lên chủ thể | Bìa: giữa dọc, rộng ~70% trang | Thông điệp chính, đóng vai trò hình ảnh |
| 5. Thanh trên | Brand trái (cyan nhạt) + menu phải (mục đầu bọc `‹ ›` màu cyan) + hamburger 3 vạch | Cách mép trên ~5% | Đóng khung kiểu giao diện phần mềm |
| 6. Khối chữ phụ | Phụ đề 2 dòng xám xanh trái; CTA chữ cyan + nút tròn play phải | 2 góc dưới, ngang tầm nhau | Cân bằng hai bên, chỉ dẫn hành động |
| 7. Thanh HUD | Đường kẻ cyan mảnh + **vạch cheo** ở hai đầu + nút tròn/diamond | Sát mép dưới, đối xứng trái–phải, chừa khoảng trống giữa | "Khung máy" — tín hiệu kỹ thuật, đóng đáy trang |

Trang nội dung giữ nguyên lớp 1, 2, 5, 7 và chỉ đổi phần giữa: **chữ trái – ảnh phải** (2 thẻ ảnh bo góc 14) hoặc **ảnh trái – chữ phải**; tiêu đề 2 dòng 56, dưới là 2 cột tiểu mục cyan + đoạn xám.

## 2. Bảng màu lấy mẫu

| Vai trò | Hex | Tỷ lệ ước lượng |
|---|---|---|
| Nền đen navy | `#060d19`, `#0a1c30`, `#0d233b` | ~80% |
| Quầng teal | `#0d5873`, `#167186`, `#1c7384` | ~6% |
| Quả cầu (lõi → viền) | `#06296a` → `#0a4a94` → `#0c7fb2` → `#22c6e0` → `#9df6ff` | ~7% |
| Vòng vỡ / bụi sáng | `#d3dadc`, `#c7dde2`, `#f3f5f6` | ~2% |
| Trắng chữ | `#ffffff`, `#f2fbfd` | ~3% |
| Xám xanh chữ phụ | `#a9b9c4`, `#c9d6de` | ~2% |
| Cyan nhấn (CTA, HUD, tiểu mục) | `#3fe0ec`, `#2fd3e6` | ~2% |

**Quy tắc màu:** 85–90% tối (navy/đen) – 8–10% cyan/teal – 2–3% trắng. Chỉ **một** vật phát sáng mỗi trang; cyan chỉ dùng cho chi tiết nhỏ (menu đang chọn, tiểu mục, HUD, CTA) — không bao giờ tô nền khối lớn bằng cyan.

## 3. Vì sao nhìn đẹp (6 lý do để giữ khi đổi chủ đề)

1. **Một điểm sáng duy nhất**: quả cầu giữa nền đen → mắt bị hút vào ngay, không cạnh tranh.
2. **Tiêu đề đè lên chủ thể**: chữ trắng khổng lồ cắt ngang quả cầu → chiều sâu và cảm giác táo bạo, không phải "chữ dán trên nền".
3. **Khung trên + khung dưới**: topbar và HUD biến trang thành một "màn hình hệ thống" → chủ đề công nghệ hiện ra mà không cần giải thích.
4. **Chi tiết kỹ thuật đủ mờ**: mạng lưới, vạch cheo, nút tròn đều nhỏ, tối → tạo chất mà không rối.
5. **Tương phản cực mạnh**: trắng trên đen, cyan trên đen — đọc được ở khoảng cách xa, in ra vẫn rõ.
6. **Nhất quán tuyệt đối**: mọi trang nội dung dùng lại đúng topbar + HUD, chỉ đổi bố cục chữ/ảnh → cả bộ slide như một sản phẩm.

## 4. Bảng "ô cần thay" khi đổi chủ đề

| Ô (slot) | Ví dụ gốc | Thay bằng |
|---|---|---|
| Nền | Navy đen | Đen navy, xanh than, tím than, nâu đen — luôn gần đen |
| Quầng sáng | Teal `#0d5873` | Cùng họ với màu nhấn: teal, tím, xanh lá, cam |
| Chủ thể phát sáng | Quả cầu + vòng vỡ | Hành tinh, lõi năng lượng, chip, bóng đèn, tế bào, quả địa cầu, đồng hồ |
| Mạng lưới | Điểm nối | Mạch điện, đường dữ liệu, chòm sao, bản đồ đô thị |
| Tiêu đề khổng lồ | 1 từ in hoa, giãn chữ | 1–2 từ khoá, in hoa, dài ≤ 10 ký tự |
| Thanh trên | Brand + menu + hamburger | Tên báo cáo/nhóm + 2–3 mục; báo cáo lớp học có thể bỏ hamburger |
| HUD dưới | Đường + vạch cheo + nút | Đường kẻ kỹ thuật, thước đo, vạch chia — giữ đối xứng |
| Màu nhấn | Cyan `#3fe0ec` | Xanh lá neon, cam neon, tím neon, vàng điện — **một** màu |
| Ảnh | Thẻ bo góc 14px | Ảnh chụp/đồ hoạ tông lạnh, cùng bo góc; 2 thẻ lệch nhau |

**Ba ví dụ đổi chủ đề:**

- **Y tế – "Y HỌC SỐ"**: nền `#04140f`; quầng xanh lục `#0f6b4f`; chủ thể là tế bào/nhịp tim phát sáng; nhấn `#4dffb0`; mạng lưới thành mạch máu mảnh.
- **Tài chính – "DÒNG TIỀN"**: nền `#0b0f1c`; quầng vàng kim `#7a5a12`; chủ thể là đồng xu/biểu đồ tròn phát sáng; nhấn `#f6c453`; HUD thành vạch chia trục số.
- **Giáo dục – "HỌC TẬP SỐ"**: nền tím than `#140e26`; quầng tím `#4b2c8a`; chủ thể là quả địa cầu; nhấn `#b48cff`; mạng lưới thành chòm sao.

## 5. Dùng trong bộ slide thuyết trình

- **Bìa**: tiêu đề 120–132, 1 từ in hoa, `letterSpacing` 8–10, canh giữa, đè lên quả cầu. Phụ đề 32 trái; CTA 32 phải + nút tròn 40.
- **Trang nội dung**: tiêu đề 56 (2 dòng), tiểu mục 32 in hoa cyan, thân 32 xám `#a9b9c4`, `lineHeight` 1.32. Ảnh đặt trong thẻ bo góc 14, không viền.
- **Trang chuyển mục**: tiêu đề 96 canh giữa + 1 dòng phụ 32, quả cầu thu nhỏ phía sau.
- Giữ topbar + HUD trên mọi trang (kể cả trang nội dung); brand 32, menu 32 — không nhỏ hơn sàn 32.
- Không đặt thân bài lên quả cầu; không dùng 2 vật phát sáng trên cùng một trang.
- **Bắt buộc** `fontFamily: 'Arial', eaFontFamily: 'Arial'` trên `<Slide style>` (chữ Việt hai dấu — xem `quy-tac-ky-thuat.md` mục 3).

## 6. Bản dựng lại bằng slidep (đã chạy thử: `page append` 4/4, lint 0 diagnostics, `check_pptx.py` ĐẠT — 24–99 pt, chỉ Arial)

**Toàn bộ hình là ảnh raster thật — không còn khối vector nào trong slide** (kể cả mạng lưới và thanh HUD, cả hai đã nằm sẵn trong ảnh nền):

| Tệp trong `../kho-tai-nguyen/styles/tech-hud/assets/` | Dùng cho |
|---|---|
| `tech-hud-bg.png` (1920×1080) | Nền bìa: quầng + mạng lưới + quả cầu + vòng vỡ + bụi sáng + thanh HUD dưới |
| `tech-hud-content-bg.png` (1920×1080) | Nền trang nội dung: navy + mạng lưới mờ + quầng teal góc phải trên + HUD dưới |
| `tech-hud-orb.png` (640×640, nền trong suốt) | Quả cầu đặt ở góc/giữa trang nội dung |
| `tech-hud-img-city.png` (1920×1080) | Ảnh thẻ "đô thị số" — thành phố thông minh về đêm, tông navy/cyan |
| `tech-hud-img-device.png` (1920×1080) | Ảnh thẻ "thiết bị" — tablet + đồng hồ thông minh, giao diện HUD cyan |
| `tech-hud-img-community.png` (1600×1600) | Ảnh thẻ "minh hoạ chủ đề" — học sinh với tablet và hình chiếu số |
| `tech-hud-hud.svg` / `.png` | Thanh HUD tách riêng (nét thẳng) khi cần ghép vào tệp khác |

Nguồn ảnh: ảnh gốc của template nằm sau trang Canva chặn tải nên không trích xuất được; các ảnh nền/quả cầu được **sinh bằng mô hình tạo ảnh** (image-to-image) từ ảnh tham chiếu của template (cắt từ ảnh xem trước), sau đó cắt/làm mờ viền bằng PIL. Ba ảnh thẻ nội dung sinh bằng mô hình tạo ảnh theo mô tả (cùng bảng màu navy–teal–cyan, không có chữ), rồi `gen_tech_hud.py` cắt đúng khung thẻ (524×250, 524×190, 470×460), bo góc 14 px, lấp nền bằng màu nền tại vị trí thẻ. Muốn đổi màu quầng/chủ thể thì sinh ảnh mới.

Trong `.slide`, ảnh nhúng data URI (`<Image src='data:image/…' />`) để tệp mẫu tự chứa:

```jsx
<Image src='data:image/jpeg;base64,…' style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }} />
```

Bốn tệp dùng ngay trong `references/mau-slide/`:

| Tệp | Nội dung |
|---|---|
| `tech-hud-cover.slide` | Nền bìa + topbar + tiêu đề 132 + phụ đề + CTA |
| `tech-hud-content.slide` | Nền nội dung + quả cầu góc phải trên + tiêu đề + 2 cột chữ trái + 2 thẻ ảnh phải |
| `tech-hud-split.slide` | Nền nội dung + quả cầu góc trái dưới + ảnh trái + tiêu đề/tiểu mục/đoạn phải |
| `tech-hud-section.slide` | Nền nội dung + quả cầu giữa trang + tiêu đề 96 + dòng phụ 32 |

```bash
slidep page append "<file>.pptx" --dsl-file "<skill>/references/mau-slide/tech-hud-cover.slide"
```

Giới hạn: template gốc dùng font display kỹ thuật (nét vuông, cắt góc); slidep chỉ có Arial / Times New Roman nên bản dựng thay bằng **Arial 900 + `letterSpacing` 8–10**.

## 7. Lưu ý khi dùng lại

- **Giữ 3 thứ**: nền gần đen + 1 điểm sáng duy nhất, khung trên–dưới (topbar + HUD), tương phản trắng/cyan trên tối. Đổi quá 2 là mất chất.
- **Không đổi sang nền sáng** và không tăng số vật phát sáng.
- **Ảnh thật**: chọn ảnh tông lạnh, nền tối hoặc đã cắt nền; bo góc 14px; tránh ảnh sáng trắng vì sẽ phá "đêm".
- **Không vẽ lại hình bằng khối vector**: dùng `tech-hud-bg.png`, `tech-hud-content-bg.png`, `tech-hud-orb.png` và 3 ảnh thẻ `tech-hud-img-*.png`; cần màu khác thì sinh ảnh mới.
- **Giữ tỷ lệ**: quả cầu bìa ~28% bề ngang; tiêu đề rộng 70–80% trang; HUD cách đáy ~8%; topbar cách đỉnh ~5%.
