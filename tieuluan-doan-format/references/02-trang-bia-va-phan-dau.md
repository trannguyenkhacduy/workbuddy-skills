# Trang bìa và các trang đầu

Ba trang đầu là phần định danh, không đánh số nội dung. Dựng đúng thứ tự dưới đây;
mọi đoạn trên bìa đều giãn dòng 1,3 và cách đoạn sau 0 pt.

## 1. Trang bìa

| # | Nội dung | Cỡ / kiểu | Căn | Vị trí |
|---|---|---|---|---|
| 1 | BỘ GIÁO DỤC VÀ ĐÀO TẠO | 14 pt đậm | giữa | dòng 1 |
| 2 | TRƯỜNG ĐẠI HỌC BÌNH DƯƠNG | 14 pt đậm | giữa | dòng 2 |
| 3 | KHOA CÔNG NGHỆ THÔNG TIN, ROBOT | 14 pt đậm | giữa | dòng 3 |
| 4 | VÀ TRÍ TUỆ NHÂN TẠO | 14 pt đậm | giữa | dòng 4 (nối tiếp tên khoa) |
| 5 | -o0o- | đậm | giữa | dòng phân cách |
| 6 | Logo trường | ảnh 5,16 × 4,97 cm | giữa | ngay dưới `-o0o-` |
| 7 | TIỂU LUẬN MÔN: | 15 pt đậm | giữa | khối tên loại bài |
| 8 | ĐỒ ÁN MÔN HỌC | 16 pt đậm | giữa | tên môn/loại đồ án |
| 9 | TÊN ĐỀ TÀI: | 13 pt đậm | giữa | nhãn |
| 10 | TÊN ĐỀ TÀI VIẾT HOA | 20 pt đậm | giữa | tên đề tài, có thể xuống 2 dòng |
| 11 | Giảng viên hướng dẫn: … | 14 pt | trái, thụt 4,13 cm | khối định danh |
| 12 | Sinh viên thực hiện: | 14 pt | trái, thụt 4,13 cm | |
| 13 | &lt;MSSV&gt; – Họ tên – Lớp | 13 pt đậm | trái, thụt 4,44 cm | một dòng mỗi sinh viên |
| 14 | Ngành: Công nghệ thông tin | 13 pt | giữa | |
| 15 | TP. Hồ Chí Minh, tháng … năm … | 14 pt đậm | giữa | dòng cuối bìa |

Logo nằm trong `assets/logo-bdu.jpeg`. Chèn bằng `doc.add_picture()` với
`width=Cm(5.16)` (chiều cao tự theo tỉ lệ), đặt trong đoạn căn giữa, cách sau 0.

Địa danh và mốc thời gian lấy theo nơi nộp và tháng hoàn thành, không cố định.

## 2. Trang nhận xét của giảng viên

1. Tiêu đề `Nhận xét của giảng viên` — 20 pt đậm, căn giữa.
2. Bảng 8 hàng × 2 cột, style Table Grid, chữ 11,5 pt:
   - cột 1 rộng 10,4 cm — nội dung đánh giá theo từng chương
   - cột 2 rộng 2,8 cm — điểm
   - hàng 1 là tiêu đề: `Nội dung đánh giá` / `Điểm`, đậm, căn giữa
   - các hàng còn lại ghi `Chương 1 – …` … `Chương 5 – …`, tổng kết, nhận xét chung
3. Khối chữ ký đặt dưới bảng, thụt trái 6,67 cm, chữ 12 pt:
   ```
   TP. Hồ Chí Minh, ngày ...... tháng ...... năm 20...
   Giảng viên hướng dẫn        (đậm)
   ```
   Chừa 3–4 dòng trống để ký.

## 3. Trang phân công nhiệm vụ

1. Tiêu đề `BẢNG PHÂN CÔNG NHIỆM VỤ` — 16 pt đậm, căn giữa, cách sau 5 pt.
2. Bảng 1 hàng tiêu đề + n hàng sinh viên, style Table Grid, chữ 13 pt:
   `STT` · `Họ và tên` · `MSSV` · `Công việc phụ trách` · `Mức độ hoàn thành`
   — cột STT / MSSV / mức độ căn giữa, hai cột còn lại căn trái.
3. Tỉ lệ cột gợi ý trên vùng chữ 15,9 cm: 1,2 · 3,6 · 2,4 · 6,9 · 1,8 cm.

## 4. Mục lục và các danh mục

| Mục | Cách tạo |
|---|---|
| MỤC LỤC | **Chức năng Table of Contents có sẵn của Word**: chèn field `TOC` bắt `Heading 1`–`Heading 3` (lệnh field tương đương `TOC \o "1-3" \h \z \u`), có số trang, tab chấm dẫn do Word tự sinh, hyperlink bấm nhảy tới đề mục, các dòng mục lục dùng style `toc 1` / `toc 2` / `toc 3` (Times New Roman 13 pt, màu đen) |
| DANH MỤC TỪ VIẾT TẮT | bảng 3 cột `Từ viết tắt` / `Tiếng Anh` / `Giải thích`, 13 pt, hàng tiêu đề đậm căn giữa |
| DANH MỤC HÌNH VẼ | field Table of Figures bắt theo style `Caption` có nhãn `Hình` |
| DANH MỤC BẢNG BIỂU | field Table of Figures bắt theo style `Caption` có nhãn `Bảng` |

Tiêu đề bốn mục này: đoạn thường hoặc style `TOC Heading` (riêng `MỤC LỤC`), **16 pt**
Times New Roman đậm căn giữa, cách sau 5 pt. Không dùng `Heading 1`–`Heading 3` để chúng
không xuất hiện lặp trong mục lục. Tiêu đề `MỤC LỤC` phải nằm ở trang riêng (ngắt trang
trước), và `CHƯƠNG 1` cũng bắt đầu trang mới sau mục lục.

**Tuyệt đối không gõ tay mục lục** (không tự gõ tên mục + chuỗi dấu chấm + số trang, cũng
không lập bảng giả mục lục). Mục lục phải là field `TOC` thật để khi bấm chuột phải →
**Update Field** (hoặc `Ctrl+A` → `F9`), Word tự cập nhật tiêu đề và số trang. Trong code
`tencent_docx`, dùng `doc.insert_toc(levels=(1, 3), title="MỤC LỤC", before=doan_chuong_1)` —
hàm này ghi field `TOC` chuẩn của Word và tự bật `w:updateFields` để Word làm mới số trang
ngay khi mở file (nếu Word hỏi cập nhật trường khi mở, chọn **Yes**).

## 5. Thứ tự trang

```
1  Bìa
2  Nhận xét của giảng viên
3  Bảng phân công nhiệm vụ
4  Mục lục
5  Danh mục từ viết tắt
6  Danh mục hình vẽ
7  Danh mục bảng biểu
8+ Chương 1 … (mỗi chương sang trang mới)
```
