# Quy chuẩn trình bày (số đo lấy từ bản gốc)

Mọi giá trị dưới đây đo trực tiếp từ `assets/mau-tham-chieu.docx`. Khi cần đặt lại
định dạng, dùng đúng các giá trị này thay vì tự chọn.

## 1. Trang và vùng chữ

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| Khổ giấy | A4 dọc, 21 × 29,7 cm | 7 560 310 × 10 692 130 EMU |
| Lề trên / dưới | 2,54 cm | đều nhau |
| Lề trái / phải | 2,54 cm | đều nhau |
| Vùng chữ | rộng 15,9 cm | mọi bảng và ảnh full-width bám đúng mốc này |
| Khoảng cách header / footer | 1,25 cm | header để trống |
| Số trang | giữa footer, chỉ số Ả Rập, field PAGE | không đánh số ở bìa nếu tách section |
| Số section | 1 | đổi số trang giữa các phần thì tách section mới |

## 2. Thân bài

Định dạng này đặt trực tiếp trên từng đoạn (style `Normal` không mang định dạng),
nên khi tạo đoạn mới phải đặt lại đủ bộ:

| Thuộc tính | Giá trị |
|---|---|
| Phông | Times New Roman, 13 pt |
| Căn | đều hai bên (justify) |
| Thụt đầu dòng | 1,0 cm (≈ 2 ký tự) |
| Giãn dòng | 1,3 (multiple) |
| Cách đoạn trước / sau | 0 / 6 pt |
| Màu | đen tuyệt đối `000000` |

Đoạn thân bài dài 2–5 câu. Không xuống dòng bằng Enter giữa một đoạn.

## 3. Tiêu đề chương mục

Đánh số **tự động** bằng multilevel list gắn vào style, không gõ tay số:

| Cấp | Style | Số tự động | Cỡ chữ tiêu đề | Kiểu | Cách trên / dưới |
|---|---|---|---|---|---|
| Chương | Heading 1 | `CHƯƠNG %1.` (in hoa, đậm **20 pt**) | **20 pt** | đậm, căn giữa, **ngắt trang trước** | 18 / 4 pt |
| Mục | Heading 2 | `%1.%2.` (đậm **18 pt**) | **18 pt** | đậm, căn trái, số treo lề | 8 / 4 pt |
| Tiểu mục | Heading 3 | `%1.%2.%3.` (đậm nghiêng **16 pt**) | **16 pt** | đậm + nghiêng | 8 / 4 pt |

- Thang cỡ chữ bắt buộc của tài liệu: **chữ thường (thân bài) Times New Roman 13 pt**,
  **đề mục giảm dần 20 → 18 → 16 pt** (cỡ chữ nhãn số tự động cũng phải bằng cỡ chữ tiêu đề).
- Tiêu đề luôn đen `000000`, không dùng màu xanh của theme mặc định.
- `Heading 1` bật keep-with-next và keep-lines để tiêu đề không mồ côi cuối trang.
- Nội dung tiêu đề viết HOA toàn bộ cho cấp chương, viết hoa chữ đầu cho cấp mục.
- Không đặt dấu chấm cuối tiêu đề.

**Lỗi của bản gốc cần tránh:** `TÀI LIỆU THAM KHẢO` và các `PHỤ LỤC` đang dùng
Heading 1 nên bị đánh số thành `CHƯƠNG 6`, `CHƯƠNG 7`… Cách xử lý: giữ style
Heading 1 để vẫn vào mục lục, rồi tắt đánh số cho riêng đoạn đó
(Word: Home → Numbering → None). Nếu chấp nhận đánh số thì phải đổi chữ "CHƯƠNG"
thành "PHẦN" cho khớp nghĩa.

## 4. Danh sách

| Loại | Quy cách |
|---|---|
| Gạch đầu dòng | style `List Bullet`, 13 pt, treo lề: trái 0,85 cm / dòng đầu 0,42 cm; bullet cấp 2 thụt 1,27 cm |
| Bước đánh số | gõ tay `1. `, treo lề trái 0,95 cm, dòng đầu −0,55 cm, giãn dòng 1,35, cách sau 3 pt |
| Kết thúc dòng | có dấu chấm cuối mỗi mục |
| Độ dài | một ý một dòng, tối đa 2 dòng |

Dùng gạch đầu dòng khi liệt kê đặc điểm; dùng số thứ tự khi có trình tự thao tác.
Không trộn hai loại trong cùng một danh sách.

## 5. Tài liệu tham khảo

| Thuộc tính | Giá trị |
|---|---|
| Kiểu trích dẫn | IEEE, đánh số `[1]`, `[2]` theo thứ tự xuất hiện |
| Treo lề | trái 1,0 cm, dòng đầu −1,0 cm |
| Cỡ chữ | 13 pt |
| Giãn dòng | 1,1 |
| Cách sau | 3 pt |

Mỗi mục nêu: tác giả, tên tài liệu, nguồn, năm, liên kết. Trong thân bài trích
bằng số trong ngoặc vuông, đặt ngay sau ý được dẫn.

## 6. Phần đầu báo cáo (thứ tự bắt buộc)

1. Trang bìa — xem `02-trang-bia-va-phan-dau.md`
2. Nhận xét của giảng viên (bảng 8 × 2, chữ 11,5 pt + khối chữ ký)
3. Bảng phân công nhiệm vụ (bảng 4 × 5)
4. MỤC LỤC — mục lục tạo bằng **chức năng Table of Contents có sẵn của Word** (field TOC bắt Heading 1–3, có số trang và hyperlink tự động)
5. DANH MỤC TỪ VIẾT TẮT — bảng 3 cột: Từ viết tắt / Tiếng Anh / Giải thích
6. DANH MỤC HÌNH VẼ — field Table of Figures
7. DANH MỤC BẢNG BIỂU — field Table of Figures

Tiêu đề các mục 4–7 dùng đoạn thường 16 pt đậm căn giữa, **không** dùng Heading 1,
để chúng không tự lọt vào mục lục.

## 7. Cấu trúc thân báo cáo

```
CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI
  1.1. Tên đề tài            1.4. Mục tiêu và phạm vi
  1.2. Lý do chọn đề tài     1.5. Bố cục báo cáo
  1.3. Khảo sát ứng dụng tương tự
CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ
CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG
CHƯƠNG 4. TRIỂN KHAI VÀ KIỂM THỬ
CHƯƠNG 5. ĐÁNH GIÁ KẾT QUẢ   (đối chiếu mục tiêu → hạn chế → kết luận → hướng phát triển)
TÀI LIỆU THAM KHẢO
PHỤ LỤC A. Liên kết mã nguồn và yêu cầu hệ thống
PHỤ LỤC B. Hướng dẫn cài đặt
PHỤ LỤC C. Hướng dẫn sử dụng
PHỤ LỤC D. Nhật ký tiến độ
PHỤ LỤC E. Xử lý sự cố thường gặp
```

Năm chương thân bài, mỗi chương 4–7 mục cấp 2. Chương 1 mở bằng tên đề tài và lý do
chọn đề tài; chương 5 luôn khép bằng kết luận và hướng phát triển.
