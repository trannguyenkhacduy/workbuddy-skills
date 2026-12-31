# Bảng, hình, khối mã

Ba loại đối tượng này dùng chung một luật: có chú thích, có số, và **phải được nhắc
tới trong phần thân** trước hoặc ngay sau khi xuất hiện ("Bảng 3.1 tổng hợp…",
"…như Hình 4.2"). Chú thích không đứng một mình.

## 1. Chú thích (style `Caption`)

| Thuộc tính | Giá trị |
|---|---|
| Phông | Times New Roman 12 pt |
| Kiểu | đậm + nghiêng |
| Căn | giữa |
| Cách trước / sau | 6 / 4 pt |
| Giãn dòng | 1,0 |
| Màu | đen `000000` |

Vị trí:

- **Bảng**: chú thích đặt **trên** bảng, sát bảng.
- **Hình**: chú thích đặt **dưới** hình, sát hình.

Cách đánh số — chọn một kiểu và giữ nguyên cả bài:

| Kiểu | Dạng | Ví dụ |
|---|---|---|
| A (bản gốc dùng cho bảng) | ghép số chương + số thứ tự, không dấu chấm | `Bảng 11`, `Bảng 101` |
| B (bản gốc dùng cho hình) | có dấu chấm giữa chương và số, có dấu chấm cuối | `Hình 3.1. Sơ đồ use case` |

Bản gốc trộn cả hai (bảng kiểu A, hình kiểu B) nên nhìn không đồng bộ. Khi làm mới,
dùng **kiểu B cho cả bảng và hình**: `Bảng 3.1 Mô tả…`, `Hình 3.1. Mô tả…`.

Mô tả trong chú thích là một cụm danh từ, không phải câu, không có dấu chấm cuối
(trừ kiểu B của hình vốn đã có dấu chấm sau số).

## 2. Bảng

| Thuộc tính | Giá trị |
|---|---|
| Style | `Table Grid` — viền đơn 0,5 pt đen kín toàn bộ ô |
| Autofit | tắt; đặt độ rộng từng cột bằng cm, tổng bằng 15,9 cm |
| Chữ | Times New Roman 13 pt (bảng nhận xét dùng 11,5 pt) |
| Hàng tiêu đề | đậm, căn giữa, **không tô nền** |
| Ô thân | căn trái; cột mã, số thứ tự, phiên bản, điểm căn giữa |
| Căn dọc | mặc định (trên), không căn giữa |
| Màu nền | không dùng |
| Sau bảng | một đoạn trống, giãn dòng 0,8, để tách khỏi đoạn văn kế tiếp |

Không dùng bảng không viền, không kẻ ba ly, không tô màu xen kẽ — bản gốc hoàn toàn
trắng đen và viền kín.

Quy ước nội dung ô:

- Một ô một ý, không xuống dòng quá 3 dòng; nếu dài hơn thì tách thành bảng khác.
- Không lặp lại tiêu đề cột trong ô.
- Số liệu trong ô ghi kèm đơn vị ở tiêu đề cột, không lặp đơn vị từng ô.
- Cột cuối thường là `Vai trò`, `Ghi chú` hoặc `Nguồn` để bảng có kết luận.

Các bảng tiêu biểu trong báo cáo: so sánh sản phẩm tương tự (4 tiêu chí), chức năng
đã/chưa thực hiện, công nghệ và phiên bản, yêu cầu chức năng (mã FR-xx), yêu cầu phi
chức năng (NFR-xx), đặc tả use case, mô tả bảng dữ liệu, kịch bản kiểm thử (mã TC-xx),
tổng hợp kết quả, lỗi đã khắc phục, đối chiếu mục tiêu, hạn chế và hướng khắc phục.

Bảng dài hơn một trang: bật lặp hàng tiêu đề (Word: Table Properties → Row →
Repeat as header row) và không để một hàng bị cắt giữa hai trang.

## 3. Hình

| Loại | Kích thước | Ghi chú |
|---|---|---|
| Ảnh chụp màn hình, sơ đồ ngang | rộng 15,9 cm | chiếm trọn vùng chữ |
| Cặp ảnh đặt cạnh nhau | mỗi ảnh rộng 7,26 cm | đặt trong bảng 1 × 2 không viền |
| Ảnh dọc (điện thoại) | rộng 6,56 cm | hai ảnh dọc cũng đặt cạnh nhau |

- Đoạn chứa hình: căn giữa, cách trước 6 pt, cách sau 2 pt, không thụt đầu dòng.
- Một hình một ý; nếu cần hai ảnh để so sánh thì đặt cạnh nhau và ghi rõ `(trái)` /
  `(phải)` trong chú thích.
- Ảnh chụp phải là ảnh thật của sản phẩm, không dùng ảnh mô phỏng hay ảnh minh hoạ
  lấy từ nguồn khác.
- Sơ đồ (use case, kiến trúc, tuần tự, mô hình dữ liệu) vẽ bằng công cụ, xuất ảnh nét,
  nền trắng, chữ trong hình cùng họ phông với thân bài.

## 4. Khối mã và công thức

| Thuộc tính | Giá trị |
|---|---|
| Phông | Consolas |
| Cỡ | 13 pt (sơ đồ cây nhiều nhánh: 9,5 pt) |
| Thụt trái | 0,6 cm, không thụt đầu dòng |
| Giãn dòng | 1,0 |
| Cách trước / sau | 4 / 10 pt |
| Nền / viền | không |

- Mỗi dòng mã là một đoạn riêng, không dùng bảng hay textbox.
- Dòng tối đa khoảng 78 ký tự; dài hơn thì xuống dòng theo cú pháp.
- Công thức viết cùng kiểu Consolas, mỗi công thức một dòng, ký hiệu thống nhất
  toàn bài (`×` cho nhân, `−` cho trừ, dấu phẩy thập phân).
- Không chèn ảnh chụp màn hình code; chép nguyên văn để còn đọc và tìm được.
