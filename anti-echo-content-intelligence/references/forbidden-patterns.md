# Forbidden Patterns — Anti-Echo

Danh sách mẫu câu cần chặn. Dùng làm bộ lọc thủ công và làm nguồn cho `scripts/check_anti_echo.py`.

## 1. Bảng "không viết / viết thay thế"

| Không đưa vào tài liệu | Viết thay thế |
|---|---|
| Bản trình bày bám sát yêu cầu đề bài | (xóa — không có nội dung) |
| Sáu nội dung theo yêu cầu của đề bài | Mục tiêu – Người dùng – Thiết kế – Chức năng – Triển khai – Kết quả |
| Nội dung được tinh gọn, súc tích | (xóa) |
| Mỗi slide tập trung vào ý chính | (xóa) |
| Không sử dụng các mô tả không cần thiết | (xóa) |
| Phù hợp với buổi báo cáo giáo viên | (xóa — dùng để điều chỉnh văn phong, không hiển thị) |
| Đáp ứng đầy đủ các tiêu chí đã đề ra | (xóa) |
| Bài thuyết trình gồm sáu phần chính | (xóa — để cấu trúc tự thể hiện) |
| Các nội dung được sắp xếp theo trình tự logic | (xóa) |
| Sau đây là những kết quả nổi bật | Đi thẳng vào kết quả |
| Hệ thống được trình bày qua các sơ đồ trực quan | (xóa — hiển thị sơ đồ) |
| Sơ đồ dưới đây mô tả cấu trúc các lớp trong hệ thống | Course → CourseClass → ClassSession |
| Hệ thống có nhiều chức năng quan trọng phục vụ công tác quản lý | Quản lý lớp học và lịch dạy |
| Như chúng ta đã biết / Như đã trình bày ở trên | (xóa hoặc thay bằng liên kết nội dung cụ thể) |
| Trong phần này chúng ta sẽ tìm hiểu | Đi thẳng vào nội dung |
| Tóm lại, bài trình bày đã trình bày được | (xóa — chỉ giữ kết luận có nội dung) |

## 2. Nhóm mẫu câu cấm (tiếng Việt)

**Tự nhận xét về sản phẩm**
- "bám sát yêu cầu", "đáp ứng đầy đủ", "đúng theo đề bài", "theo yêu cầu của đề"
- "được tinh gọn", "súc tích", "ngắn gọn mà đầy đủ"
- "trình bày trực quan, sinh động", "dễ hiểu, dễ nắm bắt"
- "chất lượng", "hoàn thiện", "hoàn hảo"

**Tự mô tả cấu trúc**
- "gồm N phần chính", "được chia thành N phần", "bao gồm các nội dung sau"
- "được sắp xếp theo trình tự", "logic, khoa học"
- "sau đây là", "tiếp theo là", "dưới đây là" + (nội dung ngay sau đó)
- "như đã trình bày", "như đã nêu ở trên", "quay lại phần"

**Nhắc lại quy tắc trình bày**
- "mỗi slide", "mỗi trang", "giới hạn N dòng", "tối đa N chữ"
- "hạn chế mô tả", "ưu tiên sơ đồ", "không dùng số liệu"

**Nhắc đến người nghe / bối cảnh**
- "dành cho giáo viên", "dành cho hội đồng", "phù hợp với buổi báo cáo"
- "kính thưa hội đồng" (khi người dùng nói rõ không phải bảo vệ luận văn)
- "bài báo cáo trong lớp học"

## 3. Nhóm mẫu câu cấm (tiếng Anh)

- "This presentation covers...", "In this section we will...", "As mentioned above..."
- "The following diagram illustrates..." (thay bằng nội dung sơ đồ)
- "concise", "well-structured", "meets all requirements", "fully addresses"
- "Each slide focuses on...", "limited to N lines", "optimized for the audience"

## 4. Xử lý bối cảnh người nghe

Bối cảnh chỉ dùng để điều chỉnh, tuyệt đối không hiển thị:

| Người dùng nói | Điều chỉnh âm thầm |
|---|---|
| "Trình bày trước giáo viên, không phải hội đồng" | Lời chào tự nhiên, không dùng "kính thưa hội đồng", không lên slide câu "bài báo cáo dành cho giáo viên" |
| "Cần dễ nói, không quá hàn lâm" | Câu ngắn, thuật ngữ được giải thích một lần, bớt trích dẫn lý thuyết |
| "Có người thuyết trình và người demo riêng" | Phân chia phần nói rõ ràng, đánh dấu đoạn chuyển sang demo |
| "Không cần phong cách bảo vệ luận văn" | Bỏ mục "tính cấp thiết", "phương pháp nghiên cứu" nếu không có dữ liệu thật |

## 5. Dấu hiệu câu lặp ý

Hai câu bị coi là lặp khi chúng chia sẻ cùng chủ thể + cùng vị ngữ ngữ nghĩa, dù khác từ:

- "Hệ thống quản lý lớp học, học phí và hoạt động đào tạo."
- "Giải pháp hỗ trợ quản lý lớp học, học phí và đào tạo tập trung."

→ Cùng một thông tin. Giữ một câu, câu còn lại phải thay bằng thông tin khác (ví dụ: ai dùng, dùng khi nào, khác gì cách làm cũ).

## 6. Kiểm tra số liệu

Trước khi giữ một con số, trả lời được:
- Con số này chứng minh điều gì?
- Nguồn ở đâu (tài liệu người dùng cung cấp, kết quả chạy thật, log, báo cáo)?
- Nếu xóa, người nghe có mất thông tin quan trọng không?

Ba câu trả lời đều yếu → xóa.
