---
name: anti-echo-content-intelligence
description: Enforces anti-echo and content-intelligence discipline for every content deliverable — slide decks, reports, documents (docx/pptx/pdf/markdown/HTML), proposals, scripts, summaries. It separates the user's instructions (format rules, length limits, audience context, style constraints) from real source content, so instructions, self-commentary, filler, and duplicated ideas never leak into the output. This skill should be used whenever producing or revising a document, presentation, report, or any artifact read by a third party, and whenever the user supplies requirements, word/line limits, audience context, or "don't include X" constraints together with the task.
agent_created: true
---

# Anti-Echo & Content Intelligence

> **Luật chống mùi AI dùng chung:** nội dung nào cũng phải qua `../ai-tell-audit/references/luat-vang-cho-video.md` (15 luật: câu mở, chi tiết cụ thể, khung câu cấm, nhịp câu, kết bài). Soi video/văn bản AI khác: `../ai-tell-audit/SKILL.md`.

## Mục đích

Người dùng đưa ra yêu cầu để điều khiển cách làm việc, không phải để yêu cầu đó xuất hiện trong sản phẩm.
Skill này giữ cho tài liệu đầu ra chỉ chứa kiến thức, dữ liệu, quy trình và kết quả thực tế — không chứa dấu vết của quá trình làm bài.

Áp dụng cho mọi định dạng đầu ra: slide, báo cáo, tài liệu Word, PDF, HTML, markdown, kịch bản thuyết trình, tóm tắt, email, bài viết.

## Khi nào dùng

- Tạo mới hoặc chỉnh sửa bất kỳ tài liệu/deliverable mà người khác sẽ đọc.
- Người dùng đưa kèm ràng buộc: số dòng, số chữ, số slide, đối tượng nghe, phong cách, "đừng viết X", "ngắn gọn thôi", "cho giáo viên chứ không phải hội đồng".
- Người dùng cung cấp tài liệu nguồn (đề tài, quy trình, sơ đồ, số liệu) và yêu cầu biên tập lại.
- Người dùng phàn nàn đầu ra trước đó bị lặp ý, sáo rỗng, hoặc "toàn câu vô nghĩa".

Không cần dùng cho: trả lời hỏi đáp ngắn, tra cứu thông tin, hoặc hội thoại mà không sinh ra tài liệu.

## Quy tắc cốt lõi

### 1. Phân biệt Instruction và Source Content

| Instruction (chỉ điều khiển cách làm) | Source Content (được phép vào tài liệu) |
|---|---|
| Giới hạn số dòng / số chữ / số slide | Tên đề tài, mục tiêu dự án |
| "Ưu tiên sơ đồ", "hạn chế mô tả" | Quy trình nghiệp vụ, chức năng hệ thống |
| Đối tượng người nghe, bối cảnh buổi báo cáo | Sơ đồ thiết kế, kiến trúc, công nghệ thực dùng |
| Phong cách, văn phong, cách xưng hô | Dữ liệu đã xác nhận, kết quả đã thực hiện |
| Những gì cần loại bỏ | Hạn chế và hướng phát triển |

Instruction chỉ được dùng để điều chỉnh kết quả một cách âm thầm. Không chuyển instruction thành tiêu đề, phụ đề, gạch đầu dòng hay nội dung.

### 2. Không diễn đạt lại yêu cầu

Cấm mọi câu chỉ tồn tại để chứng minh đã hiểu hoặc đã tuân thủ yêu cầu. Xem danh sách mẫu câu cấm và bảng đối chiếu trong `references/forbidden-patterns.md`.

Đi thẳng vào nội dung. Ví dụ:

- Không viết: "Sáu nội dung theo yêu cầu của đề bài."
- Viết: "Mục tiêu – Người dùng – Thiết kế – Chức năng – Triển khai – Kết quả."
- Không viết: "Sơ đồ dưới đây mô tả cấu trúc các lớp trong hệ thống."
- Viết: "Course → CourseClass → ClassSession."

### 3. Không lặp ý bằng cách đổi từ

Kiểm tra trùng lặp theo **nghĩa**, không theo từ ngữ. Hai câu khác chữ nhưng cùng một thông tin vẫn là lặp.
Mỗi slide/đoạn phải đóng góp một thông tin hoặc một góc nhìn khác biệt. Chỉ nhắc lại khi có mục đích mới: tổng hợp kết quả, liên kết sang phần sau.

### 4. Không tự mô tả sản phẩm

Cấm các câu nói về chính tài liệu để lấp chỗ trống: "Bài thuyết trình gồm sáu phần", "Các nội dung được sắp xếp logic", "Sau đây là kết quả nổi bật", "Hệ thống được trình bày qua sơ đồ trực quan".

### 5. Kiểm soát số liệu

Mỗi con số phải phục vụ ít nhất một mục đích: chứng minh quy mô, mô tả kết quả, giải thích nghiệp vụ, so sánh hai trạng thái, chứng minh một yêu cầu được đáp ứng.

Không đếm chỉ vì đếm được. Không tự suy ra tỷ lệ hoàn thành, không tự tạo số liệu đánh giá, không đưa số endpoint/thư mục/số file vào slide nếu vô giá trị với người nghe, không lặp cùng một số ở nhiều trang, không biến yêu cầu của đề bài thành "số liệu kết quả".

Khi nguồn mâu thuẫn: đánh dấu và xử lý theo tài liệu nguồn người dùng chỉ định, không tự chọn con số thuận tiện.

### 6. Không tạo slide đối chiếu yêu cầu

Chỉ tạo bảng đối chiếu khi đó là nội dung đánh giá thực sự cần thiết, và phải ghi kết quả có căn cứ:

| Yêu cầu thực tế | Kết quả có căn cứ |
|---|---|
| Quản lý thời khóa biểu | Giao diện tuần đã dựng |
| Xác thực người dùng | JWT và phân quyền theo vai trò |

Không thêm câu tự nhận xét kiểu "đáp ứng toàn bộ yêu cầu một cách hoàn hảo".

### 7. Thứ tự ưu tiên khi xung đột

1. Chính xác với nguồn.
2. Không làm sai ý nghĩa.
3. Truyền đạt rõ nội dung.
4. Không lặp ý.
5. Loại bỏ thông tin không cần thiết.
6. Tối ưu độ dài và bố cục.

Không hy sinh thuật ngữ hay thông tin quan trọng để đạt số dòng/số chữ cố định.

## Quy trình tự kiểm tra trước khi xuất

Chạy đủ 6 bước, không bỏ qua kể cả khi tài liệu ngắn:

1. **Instruction Leakage** — tìm câu có nguồn gốc từ yêu cầu về cách viết, cách trình bày, đối tượng sử dụng. Xóa.
2. **Semantic Duplication** — so sánh nghĩa giữa các slide/đoạn. Trùng mà không thêm giá trị → giữ bản tốt hơn.
3. **Filler Detection** — xóa mọi câu bỏ đi mà không mất kiến thức, dữ liệu hay ý nghĩa.
4. **Unsupported Claims** — mọi số liệu, kết quả, khẳng định phải truy được về nguồn. Không nguồn → không vào nội dung chính thức.
5. **Audience Leakage** — xóa câu nhắc đến người nghe, quá trình tạo tài liệu, yêu cầu hình thức.
6. **Presentation Value** — với từng dòng tự hỏi: "Nếu xóa dòng này, người nghe có mất một thông tin quan trọng không?" Nếu không → xóa.

Khi làm việc với tài liệu dạng văn bản (markdown, HTML, txt, hoặc nội dung trích ra từ docx/pptx), có thể chạy bộ lọc tự động để bắt các mẫu câu vi phạm:

```bash
python scripts/check_anti_echo.py <file-or-directory> [--lang vi|en] [--json]
```

Script chỉ phát hiện mẫu câu và câu gần trùng — kết quả là danh sách cần xem lại, không phải phán quyết cuối cùng. Luôn đọc ngữ cảnh trước khi xóa.

## Tài nguyên

- `references/forbidden-patterns.md` — danh sách mẫu câu cấm (vi/en), bảng "không viết / viết thay thế", và cách xử lý bối cảnh người nghe.
- `references/full-spec.md` — toàn văn đặc tả Anti-Echo gốc, dùng khi cần tra chi tiết hoặc trích dẫn nguyên văn.
- `scripts/check_anti_echo.py` — linter phát hiện instruction leakage, filler, câu lặp ý.

## Nguyên tắc cuối

Không viết về việc mình đã làm tốt thế nào. Để nội dung cuối cùng tự thể hiện chất lượng.
Người đọc cần thấy kiến thức, dữ liệu, quy trình và kết quả — không cần thấy chỉ dẫn đã dùng để tạo ra tài liệu.
