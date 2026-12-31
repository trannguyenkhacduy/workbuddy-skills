# Quy tắc kỹ thuật khi dựng slide Canva bằng slidep

## 1. Canvas, vùng an toàn, chiều cao

- Canvas cố định **1280 × 720** (16:9). Không đổi kích thước.
- `padding` của `<Slide>` là vùng an toàn: 48–64px cho trang nội dung; bìa/trang chuyển mục được phép `padding: 0` nếu bên trong dùng panel tràn viền, nhưng **chữ vẫn phải cách mép ≥ 56px**.
- Công thức: `padding trên + khối tiêu đề + các khối nội dung + gap + padding dưới ≤ 720`.
- Không dùng `flex: 1` cho khối chứa chữ nhiều dòng nếu chưa tính chiều cao thật; ưu tiên chiều cao cố định đã tính sẵn.

## 2. Cỡ chữ: 1 DSL px = 0,75 pt PowerPoint

| Vai trò | `fontSize` DSL | Cỡ PowerPoint |
|---|---|---|
| Sàn tuyệt đối (nhãn, chú thích, chân trang) | 32 | 24 pt |
| Thân bài, gạch đầu dòng | 32–36 | 24–27 pt |
| Tiêu đề slide | 40–48 | 30–36 pt |
| Tiêu đề mục / trang chuyển | 52–60 | 39–45 pt |
| Tiêu đề bìa | 72–96 | 54–72 pt |
| Số liệu lớn | 96–140 | 72–105 pt |

Không có ngoại lệ: nhãn nhỏ, số trang, chú thích ảnh đều phải ≥ 32. Muốn chữ "nhỏ" hơn thì giảm số lượng chữ, không giảm cỡ.

## 3. Font tiếng Việt

- Chỉ dùng **Arial** và **Times New Roman** (hai font trong slidep có đủ dấu tiếng Việt).
- Không dùng `Microsoft YaHei`, `腾讯体`, `方正...`, `黑体`, `书宋` cho chữ Việt.
- **Bắt buộc** đặt trên `<Slide style>`: `fontFamily: 'Arial', eaFontFamily: 'Arial'` (hoặc Times New Roman cho cả hai). slidep tự thêm `<a:ea typeface="Microsoft YaHei">` cạnh font latin; font Đông Á này **thiếu toàn bộ 64 ký tự Việt hai dấu** U+1EA0–U+1EF9 (Ạ Ả Ấ Ầ Ẩ Ẫ Ậ Ắ Ằ Ẳ Ẵ Ặ Ẹ Ẻ Ẽ Ế Ề Ể Ễ Ệ Ỉ Ị Ọ Ỏ Ố Ồ Ổ Ỗ Ộ Ớ Ờ Ở Ỡ Ợ Ụ Ủ Ứ Ừ Ử Ữ Ự Ỳ Ý Ỵ Ỷ Ỹ và bản thường) nên gặp chữ như "của", "đề", "hội", "lễ" là báo `Font Microsoft YaHei lacks characters: …` và **không ghi trang**. Gán `eaFontFamily` thì cả `<a:latin>` lẫn `<a:ea>` đều là Arial → hết lỗi, kể cả khi chỉ đặt ở cấp `<Slide>` (Text con kế thừa).
- Không "lách" bằng cách viết dạng tổ hợp (NFD): slidep vẫn báo thiếu dấu tổ hợp (U+0302, U+0300…).
- Phân cấp bằng `fontWeight` (400/700/800), viết hoa, `letterSpacing`, không bằng cách thêm font lạ.

## 4. Ràng buộc DSL

- Chỉ `display: 'flex'`; không `grid`, không `calc()`, không `import/export`, không React hooks.
- File `.slide` kết thúc bằng biểu thức `<Slide>…</Slide>`.
- Màu: `background` nhận hex, `linear-gradient(...)`; `borderRadius` số px; `boxShadow` chuỗi CSS.
- Hình trang trí dùng `position: 'absolute'` phải **nằm trọn trong canvas** — thò ra ngoài sẽ bị cảnh báo `no-overflow` (không lỗi ghi file nhưng bẩn log; nếu cố ý "bleed" thì chấp nhận cảnh báo).
- Chữ xuống dòng bằng `<br />`; nhấn từng từ bằng `<span style={{...}}>`.

## 5. Lệnh slidep (bản 6.x)

```bash
slidep create "<file>.pptx"                                   # tạo file rỗng
slidep page append "<file>.pptx" --dsl-file slides/01.slide    # thêm trang (chỉ ghi khi đạt kiểm tra)
slidep lint "<file>.pptx" --dsl-file slides/01.slide --page-index 0   # xem cảnh báo chi tiết
slidep page replace "<file>.pptx" --page-index 0 --dsl-file slides/01.slide  # sửa trang
slidep page delete "<file>.pptx" --page-indexes 2,5           # xoá trang thừa
```

- `page-index` đếm từ 0, theo đúng thứ tự đã append.
- `--visual` là kiểm tra bằng ảnh chụp — **không dùng** (luật cấm chụp màn hình của `workbuddy-pptx`).

## 6. Lỗi thường gặp và cách sửa

| Lỗi | Nguyên nhân | Sửa |
|---|---|---|
| `no-overflow` cảnh báo hình trang trí | Hình tròn/khối đặt `right`/`bottom` âm | Kéo hình vào trong: `right: 40`, `bottom: 40`, hoặc giảm kích thước |
| `text-slot-overflow` | Chữ vượt chiều cao khung cố định | Bớt chữ, tăng `height` khung, hoặc tách slide |
| `component-overlap` | Hai khối chồng nhau do `height` cộng `gap` vượt 720 | Giảm `height` khối, giảm `gap`, hoặc bỏ `flex: 1` |
| `child-containment` | Con tràn ra ngoài khối cha | Kiểm tra `width` cố định của con so với cha trừ padding |
| `zero-size-text` | Text không có nội dung hoặc khung 0 | Xoá hoặc thêm chữ |
| Chữ Việt mất dấu | Dùng font CJK | Đổi sang Arial / Times New Roman |
| `Font Microsoft YaHei lacks characters: …` | Thiếu `eaFontFamily` trên `<Slide>` → chữ Việt hai dấu bị kiểm bằng font Đông Á | Thêm `fontFamily: 'Arial', eaFontFamily: 'Arial'` vào style `<Slide>` |

## 7. Kiểm tra sau khi xuất

```bash
python scripts/check_pptx.py "<file>.pptx"
```

Script đọc thẳng file `.pptx` (zip OOXML), báo: số slide, cỡ chữ nhỏ nhất/lớn nhất (pt), danh sách font, số run chữ < 24 pt. Điều kiện đạt: `min_pt ≥ 24`, không có font CJK trong chữ Việt, số slide đúng kế hoạch.

## 8. Cấm

- Không chụp màn hình, không `soffice`/LibreOffice, không Playwright, không đọc ảnh render của slide để tự kiểm tra.
- Không nhúng ảnh giả, không bịa số liệu, không in tên style/phong cách lên slide.
