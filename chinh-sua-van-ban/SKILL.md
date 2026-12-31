---
name: chinh-sua-van-ban
description: Quy tắc chỉnh sửa nhanh văn bản Word tiếng Việt theo yêu cầu ngắn của người dùng — đổi gạch đầu dòng bullet (•) thành tiền tố "- " ở đầu dòng, đưa mọi bảng về bảng trơn kiểu Plain Tables/Table Grid (bỏ màu nền, chỉ còn viền đen mảnh), lọc bỏ các caption kỹ thuật/meta mô tả cách biên soạn tài liệu. Dùng khi người dùng gửi ảnh chụp kèm câu lệnh kiểu "thay các dấu chấm bằng - đầu dòng", "bảng dùng bảng này", "loại các caption kỹ thuật như câu này" cho một file .docx/.doc.
agent_created: true
---

# Chỉnh sửa văn bản Word theo yêu cầu ngắn

Bộ quy tắc này chốt cách hiểu và cách làm cho ba yêu cầu hay gặp khi người dùng
gửi ảnh chụp minh hoạ kèm một file `.docx` tiếng Việt (báo cáo, bài tập, tài liệu
BA/đặc tả). Mục tiêu: hiểu đúng ý người dùng, sửa đúng phạm vi, không tự thêm bớt.

## Đọc gì trước khi làm

| Việc | Đọc |
|---|---|
| Cách hiểu yêu cầu + quy tắc từng loại sửa | file này (mục dưới) |
| Code cụ thể với tencent-docx, các bẫy đã gặp | `references/tencent-docx-recipes.md` |

Luôn đi qua tuyến `workbuddy-docx` → `agents/doc-editor.md` → `references/tencent-docx.md`
như mọi việc sửa Word khác; file này chỉ bổ sung quy tắc nghiệp vụ, không thay tuyến đó.

## Ba loại yêu cầu và cách hiểu

| Câu của người dùng | Hiểu là | Không làm |
|---|---|---|
| "thay các dấu chấm bằng - đầu dòng" (ảnh chụp danh sách có dấu •) | Bỏ định dạng bullet, gõ thẳng `- ` vào đầu đoạn | Không đổi danh sách đánh số 1. 2. 3.; không đổi chữ, cỡ chữ, in đậm |
| "bảng sử dụng là bảng này" (ảnh chụp nhóm Plain Tables, ô lưới kẻ đen) | Mọi bảng về bảng trơn: style `Table Grid`, xoá hết màu nền ô, viền đen mảnh đều các ô | Không đổi nội dung ô, độ rộng cột, không xoá in đậm dòng tiêu đề |
| "loại các caption kỹ thuật như câu này" (ảnh chụp 1 câu mô tả) | Xoá hẳn đoạn/ câu mô tả *cách biên soạn tài liệu*, không mang nội dung nghiệp vụ | Không xoá câu dẫn là yêu cầu thật, không xoá tiêu đề mục |

## Quy tắc chi tiết

### 1. Gạch đầu dòng: bullet → `- `

- Áp dụng cho **mọi** đoạn đang là bullet trong tài liệu (kể cả danh sách ở phần
  mở đầu, không chỉ các mục FR/đặc tả trong ảnh).
- Bỏ định dạng danh sách của đoạn, rồi thêm tiền tố `- ` vào text; cắt khoảng
  trắng thừa đầu dòng cũ để không thành `-  ...`.
- Danh sách đánh số (decimal) giữ nguyên, trừ khi người dùng nói rõ.
- Chữ sau khi đổi vẫn là chữ thường, cùng cỡ, cùng giãn dòng như đoạn gốc.

### 2. Bảng trơn kiểu Plain Tables

- Đích đến là bảng `Table Grid` thuần: viền `single` 0.5pt màu đen/auto ở mọi ô,
  **không có bất kỳ màu nền ô nào**.
- Xoá nền ở tất cả ô có shading: thường gặp hai loại — nền xanh đậm ở dòng tiêu đề
  (ví dụ `17365D`) và nền sọc xám nhạt ở dòng chẵn (ví dụ `F5F8FA`).
- Giữ in đậm dòng tiêu đề, giữ nội dung, độ rộng cột, lề ô, căn chỉnh như cũ.
- Bảng nào đã trơn sẵn thì bỏ qua, không đụng vào.

### 3. Caption kỹ thuật / meta

Xoá các đoạn chỉ nói *về tài liệu*, không nói *về nghiệp vụ*. Dấu hiệu: đứng ngay
dưới tiêu đề phần/mục, 1 đoạn 1–2 câu, thường mở đầu bằng "Các ... dưới đây",
"Phần này ...", "Các nội dung dưới đây ...", và nhắc tới việc chuẩn hoá, biên soạn,
đánh mã, thu thập thông tin. Ví dụ đã gặp và đã xoá:

- "Các câu hỏi dưới đây được chuẩn hóa theo nhóm nghiệp vụ. Câu trả lời phản ánh
  thông tin đã thu thập từ chủ cửa hàng."
- "Phần này chuyển các câu trả lời phỏng vấn thành yêu cầu để DEV phân tích, thiết
  kế và triển khai. Các yêu cầu được đánh mã để thuận tiện theo dõi tiến độ và
  kiểm thử."
- "Các nội dung dưới đây chưa có đủ thông tin để DEV tự quyết định. BA cần thống
  nhất lại với chủ cửa hàng và cập nhật vào tài liệu trước khi chốt thiết kế chi tiết."

**Giữ lại** câu dẫn là yêu cầu thật, ví dụ "Trước khi lập trình hoàn chỉnh, DEV cần
chuẩn bị và thống nhất các đầu ra sau với BA/chủ cửa hàng:" — nó là nội dung, không
phải caption. Nội dung trong ô bảng không phải caption. Khi một câu lưỡng lự giữa
hai loại: giữ lại và báo rõ trong câu trả lời cuối để người dùng quyết.

## Trình tự làm và kiểm chứng

1. Mở file, liệt kê block (`iter_inner_content`) để nắm cấu trúc; đếm số đoạn bullet
   (`p.describe()` có `编号 bullet`) và số bảng có `格底纹` (shading).
2. Sửa text trước (thêm `- `, xoá caption) bằng một `apply_edit_plan`, rồi mới bỏ
   numbering cho các đoạn bullet; mỗi bước `doc.save()`.
3. Xoá nền từng ô bảng, `save()` sau mỗi bảng.
4. Kiểm chứng: số đoạn bắt đầu bằng `- ` bằng đúng số bullet ban đầu; còn 0 đoạn
   `编号 bullet` (trừ danh sách decimal); `describe()` các bảng không còn `格底纹`,
   style vẫn `Table Grid`, viền vẫn còn; đúng 3 caption đã mất, tiêu đề mục còn nguyên.
5. Mở lại file (`present_files`) và tóm tắt số lượng đã sửa, nêu rõ câu nào giữ lại.

## Giới hạn

- Sửa trực tiếp trên file người dùng chỉ định, không tạo bản sao trừ khi được yêu cầu.
- Không đổi nội dung chữ, không chuẩn hoá chính tả, không thêm mục mới ngoài yêu cầu.
- Số liệu trong câu trả lời cuối phải đếm từ tài liệu thật, không ước lượng.
