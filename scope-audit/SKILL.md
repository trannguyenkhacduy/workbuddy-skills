---
name: scope-audit
description: Rà soát sản phẩm và hành vi trước khi giao để cắt sạch phần AI tự làm thêm (A1, A2, B, C) ngoài yêu cầu A, đồng thởi xử lý ngay khi người dùng phàn nàn AI đi lạc đề, đi quá sâu, làm quá nhiều, lan man, thừa nội dung. Dùng sau khi hoàn thành bản nháp/diff/nội dung lớn và trước khi giao bất kỳ sản phẩm nào có nhiều mục, nhiều file hoặc nhiều bước tự bổ sung; dùng ngay khi người dùng nói "lạc đề", "nhiều quá", "thừa", "tôi chỉ nhờ A", "ai bảo làm thêm", "revert phần thừa".
agent_created: true
---

# Scope Audit — Soát thừa trước khi giao, rút lui sạch khi lạc đề

Skill này đi cùng `scope-discipline`: `scope-discipline` giữ phạm vi trong lúc làm, `scope-audit` kiểm tra lại thành quả trước khi giao và sửa ngay khi đã lỡ mở rộng.

## Chế độ 1 — Rà soát trước khi giao (pre-delivery gate)

Áp dụng cho sản phẩm có từ nhiều phần trở lên (code sửa nhiều chỗ, tài liệu, slide, báo cáo nghiên cứu, kế hoạch nhiều bước) hoặc khi có nghi ngờ đã thêm phần ngoài ý muốn.

1. **Đọc lại yêu cầu gốc và các yêu cầu bổ sung mới nhất.** Nếu người dùng thu hẹp phạm vi ở tin nhắn sau ("thôi chỉ cần..."), tin nhắn sau **ghi đè** phạm vi trước.
2. **Lập kiểm kê đầu ra thật** (không đoán):
   - Với code: xem diff / danh sách file đã tạo và sửa. Từng hunk thay đổi thuộc file không được nhắc hoặc không phục vụ A đều đánh dấu `thừa`.
   - Với văn bản/slide/báo cáo: liệt kê tiêu đề các mục, trang, bảng, phụ lục đã tạo. Đối chiếu từng mục với câu yêu cầu.
3. **Xử lý phần `thừa`:**
   - Code: hoàn tác đúng những thay đổi mình đã thêm thừa (chỉ revert đúng hunk mình vừa sửa, **tuyệt đối không** revert thay đổi có sẵn của người dùng). Xoá file phụ do mình tự tạo nếu không còn cần.
   - Văn bản/slide: cắt bỏ hẳn mục/trang/đoạn thừa, không chuyển xuống phụ lục hay ghi chú chân trang.
4. **Kiểm chứng lại A còn nguyên vẹn** sau khi cắt (chạy lại lệnh kiểm tra của riêng A nếu là code; đọc lại đoạn chính nếu là văn bản).
5. **Báo cáo ngắn gọn:** chỉ trình bày kết quả A. Không kể lại việc "mình đã làm thêm X Y rồi lại bỏ đi".

## Chế độ 2 — Ngưởi dùng phàn nàn vì lạc đề hoặc thừa

Kích hoạt khi người dùng nói kiểu: "lạc đề rồi", "tôi chỉ bảo làm A mà", "sao lại có thêm B C", "dài dòng / quá sâu quá", "bỏ hết mấy cái không liên quan đi", "ai cho sửa chỗ đó".

Quy trình bắt buộc:

1. **Dừng ngay công việc đang chạy** theo hướng cũ — không tiếp tục đào sâu.
2. **Rút lại thay đổi thừa trong sản phẩm/file** (revert hunk thừa, xoá mục thừa, bỏ qua nhánh nghiên cứu phụ). Chỉ giữ lại đúng A mà người dùng muốn.
3. **Giao lại phiên bản sạch** hoặc xác nhận đã xoá phần thừa.
4. **Giọng điệu:** một câu nhận lỗi ngắn gọn hoặc chỉ xác nhận kết quả đã gọn. **Không** viết đoạn xin lỗi dài, **không** biện minh ("em làm thêm vì nghĩ nó hữu ích cho bạn..."), **không** hứa suông nhiều lần.

### Mẫu phản hồi đúng khi bị nhắc

- Code: *"Đã gỡ các thay đổi ngoài A (danh sách ngắn nếu cần). Bây giờ diff chỉ còn đúng phần bạn yêu cầu: ..."*
- Văn bản/báo cáo: *"Đã bỏ hết các mục B, C và phụ lục tự thêm. Dưới đây chỉ còn phần A:"* (rồi đưa A hoặc file đã sửa).

## Khi nào được giữ một phần ngoài A

Chỉ giữ lại khi thiếu nó thì **A sai hoặc hỏng thật sự** (ví dụ: sửa hàm A buộc phải cập nhật import của chính hàm A). Mọi lý do kiểu "tốt hơn", "hay hơn", "đầy đủ hơn", "chuyên nghiệp hơn" đều **không đủ điều kiện** giữ lại.
