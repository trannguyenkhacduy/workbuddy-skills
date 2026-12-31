# Kho phong cách Canva Education

Dữ liệu lấy từ các template giáo dục được dùng nhiều trong kho Canva (Education Presentation, 16:9, 1920×1080) và hai báo cáo xu hướng Canva 2025–2026 (Design DNA, "Imperfect by Design"). Canva không công bố bảng xếp hạng theo lượt dùng nên "phổ biến" ở đây là các nhóm style lặp lại nhiều nhất trong kho và khớp xu hướng Canva công bố.

## Quy đổi font (bắt buộc)

Canva dùng font riêng (Poppins, League Spartan, Anton, Playfair...). slidep chỉ có **Arial**, **Times New Roman** và một số font CJK — nên mỗi style quy về 2 font trên, tạo khác biệt bằng **cỡ, độ đậm, viết hoa, letterSpacing**:

| Vai trò | Font dùng | Cách dựng |
|---|---|---|
| Display không chân | `Arial` | `fontWeight: 800/900`, `letterSpacing: -0.5` hoặc `1–2` nếu viết hoa toàn bộ |
| Display có chân | `Times New Roman` | `fontWeight: 700/800`, viết hoa toàn bộ cho nhãn nhỏ |
| Thân bài | `Arial` | `fontWeight: 400/500`, `lineHeight: 1.3–1.4` |
| Số liệu lớn | `Arial` | `fontWeight: 800`, cỡ 96–140 |

Không dùng `Microsoft YaHei`, `方正...`, `腾讯体...` cho chữ Việt (dễ mất dấu). Đặt thêm `eaFontFamily: 'Arial'` (hoặc `'Times New Roman'`) trên `<Slide style>` — xem `quy-tac-ky-thuat.md` mục 3.

## Thứ tự slide chuẩn

**Bài giảng / báo cáo lớp học (10–15 slide):**
1. Bìa (chủ đề, tên nhóm, lớp/ngày) → 2. Mục tiêu / "Hôm nay ta đi qua..." → 3. Mục lục hoặc câu hỏi mở đầu → 4. Khái niệm chính (bento 2×2) → 5. Giải thích kèm sơ đồ → 6. Ví dụ / quy trình từng bước → 7. Thực hành thử (chia đôi: ví dụ | chỗ trống) → 8. So sánh / phân loại → 9. Câu hỏi kiểm tra → 10. Tóm tắt + việc về nhà.

**Bảo vệ / báo cáo nhóm (8–12 slide):**
1. Bìa → 2. Vấn đề và câu hỏi trung tâm → 3. Bối cảnh / số liệu mở đầu → 4. Phương pháp → 5. Kết quả chính (thẻ số liệu) → 6. Phân tích / đối chiếu → 7. Hạn chế → 8. Kết luận + khuyến nghị → 9. Tài liệu tham khảo → 10. Q&A.

---

## 1. `bento` — Bento / Shape Theory

| Vai trò | Hex |
|---|---|
| Nền | `#fdfcfb` |
| Chữ chính | `#3f382f` |
| Nhấn 1 (đỏ gạch) | `#a12c12` |
| Nhấn 2 (vàng gold) | `#f5be57` |
| Nhấn 3 (xanh cobalt) | `#3e57a1` |
| Phụ (olive) | `#7b714a` |
| Ô trung tính | `#e9e6dd` |

- **Bo góc:** 28 (ô lớn), 20 (ô nhỏ). **Không viền**, phân tách bằng khoảng hở 16–18px.
- **Đặc trưng:** ô chữ nhật không đều (1 ô lớn chiếm 55–60% bề ngang, cột còn lại chia 2–3 ô), xen ô đặc màu và ô trắng/xám; mỗi ô một ý, một tiêu đề ngắn + một câu giải thích.
- **Dùng khi:** tổng quan nhiều mục, recap, project board, giới thiệu thành phần.
- **Tránh:** nhồi quá 5 ô một slide; ô nào cũng đặc màu (mất tương phản).

## 2. `bold-geo` — Bold Geometric

| Vai trò | Hex |
|---|---|
| Nền (kem) | `#f8f3e5` |
| Chữ chính (navy) | `#122347` |
| Nhấn 1 (xanh thép) | `#6e9cb3` |
| Nhấn 2 (xanh lime) | `#71d34b` |
| Nhấn 3 (cam) | `#f4a720` |

- **Bo góc:** 0 (góc vuông), chỉ bo tròn cho pill nhãn (999).
- **Đặc trưng:** tiêu đề cực lớn (88–96) đậm, mảng màu đặc chạy sát mép trong vùng an toàn, hình khối tròn lớn làm nền trang trí, tương phản cao.
- **Dùng khi:** báo cáo nhóm có luận điểm mạnh, chủ đề công nghệ/khoa học, bảo vệ.
- **Tránh:** chữ nhỏ trên nền màu sáng; quá 3 mảng màu một slide.

## 3. `pastel` — Pastel Handdrawn

| Vai trò | Hex |
|---|---|
| Nền | `#edeeec` |
| Chữ | `#12110e` |
| Pastel 1 (lime) | `#e4efb4` |
| Pastel 2 (lilac) | `#dfb9e3` |
| Pastel 3 (butter) | `#fed760` |
| Nhấn trầm (teal) | `#569195` |

- **Bo góc:** 36–44 (thẻ), pill cho nhãn. **Viền mảnh** 2–3px màu chữ khi cần phân tách.
- **Đặc trưng:** nền xám-kem, 3 màu pastel xen nhau, khối tròn mềm và hình "sticker" (hình tròn, bầu dục, ngôi sao đơn giản) đặt góc trang; chữ tiêu đề đậm nhưng thân thiện, không viết hoa toàn bộ.
- **Dùng khi:** lớp nhỏ, câu lạc bộ, thuyết trình nhẹ, chủ đề giáo dục.
- **Tránh:** dùng cho báo cáo số liệu nghiêm túc; pastel làm chữ mảnh khó đọc — luôn dùng chữ đậm trên nền pastel.

## 4. `notebook` — Notebook / Lined

| Vai trò | Hex |
|---|---|
| Nền giấy | `#e1e6d9` (hoặc `#f7f3ef`) |
| Chữ (mực) | `#281f16` |
| Highlighter | `#fbc424` |
| Nhấn xanh | `#6996f3` |
| Đường kẻ | `#c9d2bd` |

- **Bo góc:** 8–12 (như tờ giấy), thẻ note 16.
- **Đặc trưng:** nền giấy có đường kẻ ngang mảnh (Box cao 1–2px lặp lại), một đường lề dọc màu đỏ nhạt cách trái 90–110px, dải highlighter vàng phía sau từ khoá (Box nền `#fbc424` đặt dưới hoặc bọc chữ), tiêu đề kiểu chữ viết tay → thay bằng Arial đậm hơi nghiêng.
- **Dùng khi:** tổng hợp kiến thức, ghi chú, hướng dẫn từng bước, ôn tập.
- **Tránh:** chữ nhỏ trên nền kẻ; quá 5 dòng kẻ một slide.

## 5. `retro` — Retro / Vintage

| Vai trò | Hex |
|---|---|
| Nền (kem) | `#f5e7d5` |
| Chữ (nâu đậm) | `#3f382f` |
| Nhấn 1 (cam cháy) | `#d07b43` |
| Nhấn 2 (đỏ gạch) | `#972e29` |
| Nhấn 3 (mù tạt) | `#f5aa12` |
| Phụ (taupe) | `#776f66` |

- **Bo góc:** 0–8; viền dày 4–6px màu nâu đậm là nét đặc trưng.
- **Đặc trưng:** tiêu đề **Times New Roman** đậm viết hoa, khung viền dày, dải màu chéo hoặc vòng tròn đồng tâm ở góc, màu đất ấm.
- **Dùng khi:** lịch sử, văn học, trò chơi ôn tập, chủ đề hoài niệm.
- **Tránh:** chủ đề công nghệ/số liệu hiện đại.

## 6. `editorial` — Editorial / Opt-Out (xu hướng 2026)

| Vai trò | Hex |
|---|---|
| Nền | `#fef8e5` |
| Chữ (navy) | `#0d2a4f` |
| Nhấn (vàng) | `#fbd149` |
| Phụ (xanh xám) | `#a6c0d3` |

- **Bo góc:** 0. **Đường kẻ:** 1–2px màu chữ hoặc xanh xám.
- **Đặc trưng:** tiêu đề **Times New Roman** đậm (không viết hoa toàn bộ), dưới là đường kẻ ngang mảnh, thân bài Arial trong cột hẹp (≤ 620px), nhiều khoảng trắng, số trang/nhãn nhỏ kiểu tạp chí (nhưng vẫn ≥ 32 DSL).
- **Dùng khi:** bảo vệ luận văn, báo cáo nghiên cứu, chủ đề cần vẻ "điềm tĩnh, ít màu".
- **Tránh:** nhồi hình trang trí; dùng quá 2 màu nhấn.

## 7. `clean` — Clean Minimal Academic

| Vai trò | Hex |
|---|---|
| Nền | `#f7f7f7` |
| Chữ | `#332d35` |
| Nhấn (indigo) | `#222069` |
| Phụ (xám xanh) | `#9095ad` |
| Nhấn 2 (đất) | `#c38044` |

- **Bo góc:** 0–4. **Không đổ bóng.**
- **Đặc trưng:** tiêu đề Arial 700 (hoặc Times New Roman nếu muốn học thuật), một đường kẻ nhấn ngắn dưới tiêu đề, 1 màu nhấn duy nhất, còn lại trắng/xám; biểu đồ và bảng là nhân vật chính.
- **Dùng khi:** seminar, báo cáo môn học, thuyết trình số liệu, lớp học nghiêm túc.
- **Tránh:** trang trí thừa; nhiều hơn 2 màu nhấn.

## 8. `colorful` — Colorful Illustrative

| Vai trò | Hex |
|---|---|
| Nền | `#f9fafb` |
| Chữ | `#1e3a5c` |
| Nhấn 1 (xanh dương) | `#1e5c92` |
| Nhấn 2 (vàng) | `#f9ba58` |
| Nhấn 3 (xanh lá) | `#96ac43` |
| Nhấn 4 (hồng) | `#ea639a` |

- **Bo góc:** 24–32; badge/sticker hình tròn cho số thứ tự.
- **Đặc trưng:** nền trắng, mỗi mục một màu trong bảng màu, thẻ bo tròn có badge số, hình minh hoạ đơn giản (hình tròn, ngôi sao, mũi tên).
- **Dùng khi:** tiểu học, workshop cộng đồng, nội dung truyền thông.
- **Tránh:** dùng cho bảo vệ/luận văn; 4 màu cùng lúc trên một slide là giới hạn.

---

## 9. `dem-dong-a` — Minh hoạ đêm Đông Á (lầu – sóng – hoa – én – trăng)

| Vai trò | Hex |
|---|---|
| Trời đêm (nền) | `#042a3e` → `#0f3c52` |
| Xanh chàm (sóng tối, chim) | `#33477f`, `#445b8a` |
| Xanh tím sáng (sóng, mái) | `#6f86c4`, `#728ec7` |
| Teal ngọc (mái, vách) | `#6fa3a4`, `#a8cad5` |
| Kem – vàng (mào sóng, vân, trăng) | `#e9e4cb`, `#fff4a8` |
| Nhấn ấm (diềm mái, lan can) | `#f07a4f` |
| Hoa (nhấn nhỏ) | `#f18fb6` |

- **Đặc trưng:** 7 lớp (trời → sao → trăng → cành hoa → chủ thể giữa → vật bay → tiền cảnh phủ chân), lạnh 80–85% / ấm 15–20%, nét cong chung + vân đồng tâm mảnh.
- **Dùng khi:** bìa lễ hội, văn hoá, lịch sử, chủ đề phương Đông.
- **Tránh:** trang nội dung; nền sáng; quá 3 vật bay.
- Phân tích đầy đủ + 2 tệp `.slide` dựng lại được (đã chạy thử): `phong-cach-dem-dong-a.md`, `mau-slide/dem-dong-a-*.slide`.

---

## 10. `tech-hud` — Đêm xanh công nghệ (quầng sáng – quả cầu – HUD)

| Vai trò | Hex |
|---|---|
| Nền đen navy | `#060d19`, `#0a1c30`, `#0d233b` |
| Quầng teal | `#0d5873`, `#167186` |
| Quả cầu (lõi → viền) | `#06296a` → `#0a4a94` → `#0c7fb2` → `#22c6e0` → `#9df6ff` |
| Vòng vỡ / bụi sáng | `#d3dadc`, `#c7dde2` |
| Chữ chính / chữ phụ | `#ffffff` / `#a9b9c4`, `#c9d6de` |
| Nhấn cyan (CTA, HUD, tiểu mục) | `#3fe0ec`, `#2fd3e6` |

- **Đặc trưng:** nền gần đen + **một** vật phát sáng giữa trang; tiêu đề in hoa khổng lồ (132) đè lên chủ thể; topbar (brand + menu + hamburger) và HUD dưới (đường kẻ + vạch cheo đối xứng) giữ trên mọi trang; nội dung chia chữ | ảnh thẻ bo góc 14.
- **Dùng khi:** công nghệ, AI, khoa học, khởi nghiệp, báo cáo số liệu hiện đại.
- **Tránh:** nền sáng; 2 vật phát sáng cùng trang; tô nền khối lớn bằng cyan; chữ nhỏ hơn 32.
- Phân tích đầy đủ + 4 tệp `.slide` dựng lại được (đã chạy thử): `phong-cach-tech-hud.md`, `mau-slide/tech-hud-*.slide`.

## Quy tắc màu chung

- **60–30–10:** 60% nền, 30% màu nhấn/khối, 10% màu nhấn mạnh nhất.
- Chữ trên nền màu: chỉ dùng trắng `#ffffff` hoặc màu chữ gốc của style; không đặt chữ màu nhấn lên nền nhấn khác tông.
- Không dùng quá 3 màu nhấn một slide (trừ `colorful`).
- Màu nhấn dùng cho **số liệu, từ khoá, khối lớn** — không tô màu từng chữ rời rạc.
