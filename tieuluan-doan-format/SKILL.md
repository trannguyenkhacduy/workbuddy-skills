---
name: tieuluan-doan-format
description: Chuẩn trình bày và văn phong cho tiểu luận, đồ án môn học, báo cáo thực tập tiếng Việt — khổ A4, lề 2,54 cm, Times New Roman 13, chương đánh số tự động "CHƯƠNG n.", bảng và hình có chú thích, mục lục, trang bìa có logo trường. Dùng khi cần viết mới, dựng trang bìa, tạo template, chuẩn hoá định dạng hoặc kiểm tra một file .docx thuộc loại tiểu luận/đồ án/báo cáo, hoặc khi cần viết nội dung theo văn phong học thuật vô nhân xưng của báo cáo kỹ thuật tiếng Việt.
agent_created: true
---

# Chuẩn tiểu luận / đồ án ngành

> **Luật chống mùi AI dùng chung:** phần chữ tự viết (dẫn nhập, kết luận, thuyết minh) đối chiếu `../ai-tell-audit/references/luat-vang-cho-video.md` — cấm khung câu *Không chỉ... mà còn*, *Tuy nhiên*, *Tóm lại*, *Thứ nhất/Thứ hai*, cấm kết bài đạo lý; mỗi mục phải có chi tiết kiểm chứng được. (Văn phong học thuật vô nhân xưng vẫn giữ theo skill này; luật vàng áp cho nhịp câu, khung câu và chi tiết.)

Bộ quy chuẩn này được đo trực tiếp từ một đồ án đã hoàn thiện
(`assets/mau-tham-chieu.docx`), không phải suy đoán từ thói quen chung. Mục tiêu:
mọi tài liệu tạo ra sau này trông như cùng một người, cùng một máy in, cùng một
lần nộp.

## Đọc gì trước khi làm

| Việc cần làm | Đọc |
|---|---|
| Dựng trang bìa, trang nhận xét, phân công, mục lục | `references/02-trang-bia-va-phan-dau.md` |
| Đặt lề, phông, tiêu đề, danh sách, tài liệu tham khảo | `references/01-quy-chuan-trinh-bay.md` |
| Chèn bảng, hình, khối mã, chú thích | `references/03-bang-hinh-khoi-ma.md` |
| Viết nội dung, sửa giọng văn | `references/04-van-phong.md` |
| Cần code cụ thể để ghi vào file | `references/05-cong-thuc-code.md` |

Không đọc hết cả năm file cho một việc nhỏ — chọn đúng file theo bảng trên.

## Số đo cốt lõi

| Hạng mục | Giá trị |
|---|---|
| Trang | A4 dọc, lề đều 2,54 cm, vùng chữ rộng 15,9 cm |
| Thân bài (chữ thường) | Times New Roman **13 pt**, căn đều, thụt đầu dòng 1 cm, giãn dòng 1,3, cách sau 6 pt |
| Chương (`Heading 1`) | số tự động `CHƯƠNG n.`, **20 pt** đậm, căn giữa, ngắt trang trước |
| Mục (`Heading 2`) | số tự động `n.m.`, **18 pt** đậm; tiểu mục `Heading 3` (`n.m.k.`) **16 pt** đậm nghiêng |
| Mục lục | **Dùng chức năng tạo mục lục sẵn có của Word** (field `TOC` bắt `Heading 1–3`, có hyperlink và số trang tự động); tuyệt đối không gõ tay dòng mục lục hay số trang |
| Chú thích | `Caption`: 12 pt đậm nghiêng, căn giữa; bảng ở **trên**, hình ở **dưới** |
| Bảng | style `Table Grid`, hàng tiêu đề đậm căn giữa, không tô nền, cột đặt bằng cm |
| Mã / công thức | Consolas 13 pt, thụt 0,6 cm, giãn dòng 1,0 |
| Tài liệu tham khảo | IEEE `[n]`, treo lề 1 cm, 13 pt |
| Số trang | giữa footer, field PAGE |

## Quy trình

1. **Xác định loại việc**: tạo mới, dựng bìa/template, hay áp chuẩn lên file có sẵn.
2. **Chọn đường thực thi**:
   - Tạo mới hoàn toàn → dựng từ `assets/template.docx` (đã có style, numbering,
     footer, bìa) rồi thêm nội dung; không dựng lại style từ đầu.
   - File đã có nội dung nhưng sai định dạng → mở file, đặt lại theo số đo, dùng
     `p.copy_format_from(đoạn_chuẩn)` với đoạn chuẩn lấy từ `assets/mau-tham-chieu.docx`.
   - Chỉ cần nội dung, không cần file → viết theo `references/04-van-phong.md`, vẫn
     trình bày đúng cấu trúc chương mục ở `references/01`.
3. **Dựng khung trước, viết sau**: bìa → các trang đầu → mục lục → 5 chương →
   tài liệu tham khảo → phụ lục. Mỗi chương sang trang mới.
4. **Viết theo nhịp ba câu** (phát biểu → chứng cứ → hệ quả), mỗi khẳng định kèm số,
   tên thành phần hoặc dẫn nguồn.
5. **Kiểm tra** bằng checklist dưới, đọc lại bằng thư viện chứ không mở file nén.

## Template và tài nguyên

| Tệp | Dùng để |
|---|---|
| `assets/template.docx` | khung dựng sẵn: bìa, nhận xét, phân công, một chương minh hoạ đủ kiểu |
| `assets/mau-tham-chieu.docx` | bản gốc đầy đủ — nguồn copy định dạng và đối chiếu |
| `assets/logo-bdu.jpeg` | logo trường, chèn ở bìa với `width=Cm(5.16)` |
| `scripts/build_template.py` | dựng lại `template.docx` từ bản gốc nếu cần |

Dựng lại template khi cần đổi nội dung mẫu (chạy vài giây):

```bash
"$TENCENT_DOCX_PYTHON" scripts/build_template.py --out assets/template.docx
```

Script cắt phần thân ở mức gói tin để giữ nguyên style, numbering và footer của bản
gốc, sau đó thay dữ liệu thật trên bìa bằng chỗ trống `[…]` và thêm một chương minh
hoạ. Không xoá từng đoạn bằng thư viện — cách đó mất hơn 10 phút cho 280 đoạn.

## Giữ đúng những điểm dễ sai

- **Không gõ tay "CHƯƠNG 1."** — số do multilevel list của style sinh ra; gõ tay sẽ
  thành "CHƯƠNG 1. CHƯƠNG 1.".
- **Heading không dùng màu xanh của theme.** Đặt `color = 000000` cho mọi cấp.
- **`TÀI LIỆU THAM KHẢO` và `PHỤ LỤC` không được đánh số chương.** Bản gốc mắc lỗi
  này (mục lục hiện "CHƯƠNG 6. TÀI LIỆU THAM KHẢO"). Tắt numbering cho riêng các
  đoạn đó, vẫn giữ style Heading 1 để chúng vào mục lục.
- **Bảng không tô màu, không kẻ ba ly.** Viền kín 0,5 pt, nền trắng.
- **Chú thích bảng nằm trên, chú thích hình nằm dưới.** Đặt ngược là lỗi bị trừ điểm
  phổ biến.
- **Một kiểu đánh số cho cả bài.** Bản gốc trộn `Bảng 11` với `Hình 3.1.`; làm mới
  thì dùng `Bảng 3.1` và `Hình 3.1.`.
- **Mục lục là field TOC của Word, không phải chữ gõ tay.** Trong `template.docx` mục lục
  đã được chèn bằng field `TOC` chuẩn của Word (`levels=(1, 3)`), đặt trên trang riêng
  trước Chương 1, kèm `w:updateFields` để Word tự cập nhật số trang khi mở file. Khi thêm
  tiêu đề mới trong Word, bấm chuột phải vào mục lục → **Update Field → Update entire table**
  (hoặc `Ctrl+A` rồi `F9`), hoặc **References → Table of Contents** để chèn mới. Không gõ
  tay mục lục, không gõ dấu chấm dẫn bằng khoảng trắng/dấu `.`.

## Checklist trước khi giao file

- [ ] Bìa đủ 15 dòng theo đúng thứ tự, logo đúng 5,16 × 4,97 cm, đúng tháng/năm
- [ ] Lề 2,54 cm bốn phía, vùng chữ 15,9 cm, mọi bảng và ảnh full-width bám mốc này
- [ ] Thân bài Times New Roman 13 pt, căn đều, thụt 1 cm, giãn 1,3, cách sau 6 pt
- [ ] Đề mục đúng thang cỡ chữ: Heading 1 = 20 pt, Heading 2 = 18 pt, Heading 3 = 16 pt (gồm cả nhãn số tự động)
- [ ] Mỗi chương sang trang mới; số chương tự động, không gõ tay
- [ ] Mọi bảng/hình có chú thích đúng vị trí và được nhắc trong phần thân
- [ ] Mọi từ viết tắt có trong danh mục từ viết tắt
- [ ] Tài liệu tham khảo treo lề, đánh số `[n]`, khớp với chỗ trích trong bài
- [ ] Mục lục là field TOC của Word (bắt Heading 1–3, style `toc 1`–`toc 3`), đã cập nhật số trang, không gõ tay; danh mục hình/bảng đã cập nhật
- [ ] Không còn câu sáo ngữ, không còn "tôi/em/chúng ta", không còn khẳng định thiếu số
