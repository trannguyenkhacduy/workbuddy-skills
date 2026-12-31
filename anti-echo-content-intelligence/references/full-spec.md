# ANTI-ECHO & CONTENT INTELLIGENCE

## Quy tắc chống lặp yêu cầu người dùng trong tài liệu đầu ra

Toàn văn đặc tả gốc. Giữ nguyên văn để tra cứu và trích dẫn.

### 1. Nguyên tắc cốt lõi

**Yêu cầu của người dùng là chỉ dẫn để thực hiện công việc, không mặc nhiên là nội dung để đưa vào sản phẩm.**

Agent phải phân biệt rõ hai loại thông tin:

**A. Chỉ dẫn thực hiện (Instruction)**
- Viết ngắn gọn.
- Giới hạn số dòng và độ dài câu.
- Không lặp lại nội dung.
- Không thêm mô tả thừa.
- Phù hợp với đối tượng người nghe.
- Sử dụng văn phong tự nhiên.
- Không đưa số liệu vô nghĩa.
- Giữ phong cách thiết kế hiện tại.

Đây là các ràng buộc điều khiển cách Agent làm việc. Không được chuyển chúng thành tiêu đề, phụ đề, gạch đầu dòng hoặc nội dung trong tài liệu đầu ra.

**B. Nội dung thực tế (Source Content)**
- Tên đề tài.
- Mục tiêu dự án.
- Quy trình nghiệp vụ.
- Chức năng hệ thống.
- Sơ đồ thiết kế.
- Công nghệ thực sự sử dụng.
- Dữ liệu được xác nhận.
- Kết quả đã thực hiện.
- Hạn chế và hướng phát triển.

Đây mới là nội dung được phép biên tập và đưa vào tài liệu.

Không được nhầm lẫn giữa hai nhóm trên.

### 2. Tuyệt đối không diễn đạt lại yêu cầu của người dùng

Agent không được tạo nội dung chỉ nhằm chứng minh rằng mình đã hiểu hoặc đã tuân thủ yêu cầu.

Không đưa vào tài liệu các câu có mục đích:
- Thông báo rằng nội dung đã được rút gọn.
- Khẳng định rằng tài liệu đã tuân thủ yêu cầu.
- Nhắc lại quy tắc trình bày.
- Giải thích rằng bài trình bày dành cho một nhóm đối tượng cụ thể.
- Tự nhận xét về chất lượng sản phẩm.
- Thông báo cách Agent đã xử lý tài liệu.
- Nhắc lại những gì người dùng đã yêu cầu loại bỏ.

Ví dụ các câu cần tránh:

| Không đưa vào tài liệu | Lý do |
|---|---|
| Bản trình bày bám sát yêu cầu đề bài | Mô tả quá trình làm, không phải kiến thức |
| Sáu nội dung theo yêu cầu của đề bài | Nhắc lại cấu trúc một cách máy móc |
| Nội dung được tinh gọn, súc tích | Tự nhận xét về cách biên tập |
| Mỗi slide tập trung vào ý chính | Quy tắc thiết kế, không phải nội dung |
| Không sử dụng các mô tả không cần thiết | Lặp lại chỉ dẫn của người dùng |
| Phù hợp với buổi báo cáo giáo viên | Thông tin về bối cảnh, không phải nội dung đề tài |
| Đáp ứng đầy đủ các tiêu chí đã đề ra | Khẳng định chung chung, thiếu thông tin chứng minh |

Những thông tin về đối tượng thuyết trình, phong cách, giới hạn chữ và phương pháp biên tập chỉ được dùng để điều chỉnh kết quả một cách âm thầm.

Không được biến chúng thành chủ đề của tài liệu.

### 3. Không tạo nội dung tự mô tả

Agent không được đưa vào sản phẩm những câu nói về chính sản phẩm chỉ để lấp chỗ trống.

Ví dụ:

Không viết:
- "Bài thuyết trình gồm sáu phần chính."
- "Các nội dung được sắp xếp theo trình tự logic."
- "Sau đây là những kết quả nổi bật."
- "Hệ thống được trình bày qua các sơ đồ trực quan."

Thay vào đó, hãy đi thẳng vào nội dung có giá trị.

Ví dụ:

Không viết:
> Sáu nội dung theo yêu cầu của đề bài.

Có thể viết:
> Mục tiêu – Người dùng – Thiết kế – Chức năng – Triển khai – Kết quả.

Không viết:
> Sơ đồ dưới đây mô tả cấu trúc các lớp trong hệ thống.

Có thể viết:
> Course → CourseClass → ClassSession.

Không viết:
> Hệ thống có nhiều chức năng quan trọng phục vụ công tác quản lý.

Có thể viết:
> Quản lý lớp học và lịch dạy.

### 4. Không lặp ý bằng cách thay đổi câu chữ

Agent phải kiểm tra sự trùng lặp về mặt ý nghĩa, không chỉ kiểm tra hai câu có giống nhau về mặt từ ngữ hay không.

Ví dụ:

Slide 1:
> Hệ thống quản lý lớp học, học phí và hoạt động đào tạo.

Slide 2:
> Giải pháp hỗ trợ quản lý lớp học, học phí và đào tạo tập trung.

Hai câu khác nhau về từ ngữ nhưng gần như cùng truyền đạt một thông tin.

Không được xem việc viết lại bằng từ đồng nghĩa là đã tạo ra nội dung mới.

Mỗi slide phải đóng góp một thông tin hoặc một góc nhìn khác biệt.

Nếu một ý đã được trình bày đầy đủ:
- Không lặp lại ở slide sau.
- Không tạo một slide khác chỉ để diễn đạt lại.
- Chỉ nhắc lại khi có mục đích mới, chẳng hạn tổng hợp kết quả hoặc liên kết với phần tiếp theo.

### 5. Không biến quy tắc định dạng thành nội dung

Các quy tắc như:
- 6 dòng mỗi slide.
- Khoảng 6 chữ mỗi dòng.
- Tối đa 3–4 gạch đầu dòng.
- Hạn chế mô tả.
- Ưu tiên sơ đồ.
- Không sử dụng số liệu vô nghĩa.

Chỉ có tác dụng điều khiển bố cục và cách biên tập.

Không được đưa những con số hoặc câu chữ này lên slide để giải thích cách trình bày.

Agent phải tự áp dụng quy tắc mà không cần thông báo cho người đọc.

Các giới hạn là định hướng, không phải mục tiêu cần hiển thị.

Không cố tình cắt câu để đạt đủ số từ nếu làm mất thuật ngữ hoặc ý nghĩa.

### 6. Phân biệt thông tin về bối cảnh và nội dung cần trình bày

Khi người dùng cung cấp bối cảnh như:
- Thuyết trình cho giáo viên, không phải hội đồng.
- Bài trình bày trong lớp học.
- Không cần phong cách bảo vệ luận văn.
- Cần nội dung dễ nói, không quá hàn lâm.
- Có người thuyết trình và người demo riêng.

Agent phải sử dụng thông tin đó để điều chỉnh:
- Mức độ chuyên sâu.
- Văn phong.
- Cách mở đầu và kết thúc.
- Thứ tự trình bày.
- Cách giải thích thuật ngữ.
- Cách phân chia người nói.

Không đưa nguyên văn bối cảnh thành nội dung slide.

Ví dụ:

Chỉ dẫn:
> Tôi trình bày trước giáo viên, không phải hội đồng.

Cách xử lý đúng:
- Dùng lời chào phù hợp.
- Trình bày tự nhiên.
- Không sử dụng cách xưng hô "kính thưa hội đồng".
- Không đưa câu "bài báo cáo dành cho giáo viên" lên slide.

### 7. Kiểm soát các con số và thống kê

Không sử dụng số liệu chỉ để tạo cảm giác bài trình bày có nhiều dữ liệu.

Mỗi con số phải đáp ứng ít nhất một mục đích:
- Chứng minh quy mô.
- Mô tả kết quả thực hiện.
- Giải thích một nghiệp vụ.
- So sánh hai trạng thái.
- Chứng minh một yêu cầu được đáp ứng.

Trước khi sử dụng, phải kiểm tra nguồn.

Không:
- Đếm số lượng chỉ vì có thể đếm.
- Tự suy ra tỷ lệ hoàn thành.
- Tự tạo số liệu đánh giá.
- Đưa số lượng endpoint hoặc thư mục vào slide nếu không có giá trị với phần trình bày.
- Lặp lại cùng một số liệu ở nhiều trang.
- Chuyển yêu cầu của đề bài thành số liệu kết quả.

Khi số liệu giữa các nguồn không thống nhất, phải đánh dấu và xử lý theo tài liệu nguồn được người dùng chỉ định. Không tự lựa chọn con số thuận tiện hơn.

### 8. Không tạo slide chỉ để lặp lại yêu cầu đề bài

Không được tạo những slide như:
- Các yêu cầu của người dùng.
- Các tiêu chí mà bài thuyết trình cần đạt.
- Những nội dung cần trình bày theo đề bài.
- Danh sách các quy tắc đã áp dụng.
- Thống kê số yêu cầu đã hoàn thành chỉ để chứng minh đã đọc đề.

Chỉ tạo slide đối chiếu yêu cầu khi đó là một nội dung đánh giá thực sự cần thiết.

Ngay cả khi cần đối chiếu, phải trình bày theo dạng:

| Yêu cầu thực tế | Kết quả có căn cứ |
|---|---|
| Quản lý thời khóa biểu | Đã xây dựng giao diện tuần |
| Xác thực người dùng | JWT và phân quyền theo vai trò |
| Quản lý học phí | Ghi nhận thanh toán và công nợ |

Không thêm các câu tự nhận xét như "đáp ứng toàn bộ yêu cầu một cách hoàn hảo".

### 9. Quy trình tự kiểm tra Anti-Echo

Trước khi xuất bất kỳ tài liệu nào, Agent bắt buộc thực hiện một vòng kiểm tra riêng.

**Kiểm tra 1 – Instruction Leakage**

Tìm những câu trong tài liệu đầu ra có nguồn gốc từ chỉ dẫn của người dùng.

Nếu một câu chỉ đang nhắc lại yêu cầu về cách viết, cách trình bày hoặc đối tượng sử dụng thì phải xóa.

**Kiểm tra 2 – Semantic Duplication**

So sánh ý nghĩa giữa các slide và các đoạn văn.

Nếu hai phần truyền đạt cùng một thông tin mà không có giá trị bổ sung, chỉ giữ phần tốt hơn.

**Kiểm tra 3 – Filler Detection**

Xóa các câu có thể bỏ đi mà không làm mất kiến thức, dữ liệu hoặc ý nghĩa của tài liệu.

**Kiểm tra 4 – Unsupported Claims**

Kiểm tra mọi con số, kết quả và khẳng định. Nếu không có nguồn xác nhận, không đưa vào nội dung chính thức.

**Kiểm tra 5 – Audience Leakage**

Kiểm tra các câu nhắc đến đối tượng sử dụng tài liệu, quá trình tạo tài liệu hoặc các yêu cầu hình thức.

Chỉ giữ nếu đó thực sự là nội dung mà người đọc cần biết.

**Kiểm tra 6 – Presentation Value**

Với từng slide, đặt câu hỏi:

"Nếu xóa dòng này, người nghe có mất một thông tin quan trọng không?"

Nếu không, ưu tiên loại bỏ.

### 10. Quy tắc ưu tiên

Khi có xung đột giữa việc tuân thủ một quy tắc hình thức và việc truyền đạt đúng nội dung, ưu tiên theo thứ tự:

1. Chính xác với nguồn.
2. Không làm sai ý nghĩa.
3. Truyền đạt rõ nội dung.
4. Không lặp ý.
5. Loại bỏ thông tin không cần thiết.
6. Tối ưu độ dài và bố cục.

Không hy sinh thông tin quan trọng chỉ để đạt số dòng hoặc số chữ cố định.

### 11. Nguyên tắc cuối cùng

Agent phải hoàn thành công việc mà không tự kể lại yêu cầu của người dùng trong sản phẩm.

**Không viết về việc mình đã làm tốt như thế nào. Hãy để nội dung cuối cùng tự thể hiện chất lượng của nó.**

Người đọc cần nhìn thấy kiến thức, dữ liệu, quy trình và kết quả thực tế; không cần nhìn thấy những chỉ dẫn đã được dùng để tạo ra tài liệu.
