# Bộ dấu hiệu "mùi AI" trong video

Nguyên lý gốc: người xem không chấm điểm câu chữ. Họ kiểm tra **có người hay không** — có ai đang nói với mình không, người đó có biết gì cụ thể không, có dám nói cái dở không, nhịp nói có giống người không. Dấu hiệu nào làm câu trả lời thành "không" thì giữ lại; còn lại là lỗi vặt.

## Cổng 3 giây (tầng 0 — nặng nhất)

| Mã | Dấu hiệu | Vì sao vừa vào là biết |
|---|---|---|
| 0.1 | Giọng TTS đều, không ngắt hơi, không tiếng thở, lên giọng cuối câu theo khuôn | Tai người nhận ra nhịp máy trong chưa tới 1 giây, trước khi hiểu nội dung |
| 0.2 | Câu mở sáo rỗng: *"Bạn có biết..."*, *"Hãy tưởng tượng..."*, *"Trong thế giới ngày nay..."*, *"Xin chào các bạn"* | Không có tình huống, không có gì đang xảy ra — chỉ có lời dẫn của một bài văn |
| 0.3 | Mở bằng nhãn treo kiểu tiêu đề (*"XE BEN"*, *"BẢN GỐC \| BẢN NHÁI"*) rồi mới kể | Người thật mở bằng việc đang xảy ra; nhãn treo là cách máy dán chủ đề lên đầu |
| 0.4 | Mọi câu dài gần bằng nhau, không có câu cụt, không có chỗ ngập ngừng, không có từ đệm | Nhịp nói của người luôn lệch; nhịp đều tăm tắp là dấu hiệu văn bản được đọc |
| 0.5 | Caption thành khối đều, in hoa cả dòng, emoji rải đều, xuống dòng theo khung chứ không theo nhịp thở | Mắt thấy chữ trước khi não nghe hiểu; khối chữ đều trông như máy sinh |

## Tầng A — Câu chữ

| Mã | Dấu hiệu | Ví dụ | Sửa |
|---|---|---|---|
| A1 | Cặp đối lập sáo | *"Không chỉ là một trò chơi, mà còn là cả một cộng đồng"* / *"Đây không phải X, mà là Y"* | Nói thẳng ý sau: *"Cộng đồng chơi trò này đông hơn cả game gốc."* |
| A2 | Từ nối sách vở trong lời nói | *Tuy nhiên, Hơn nữa, Bên cạnh đó, Ngoài ra, Do đó, Vì vậy, Tóm lại, Nhìn chung, Đáng chú ý là* | Thay bằng *nhưng, mà, thêm cái nữa, nên, nói chung* — hoặc bỏ hẳn |
| A3 | Tính từ rỗng + trạng từ tăng cường | *tuyệt vời, đáng kinh ngạc, vô cùng quan trọng, đột phá, thay đổi cuộc chơi, cực kỳ ấn tượng* | Bỏ tính từ, đưa số hoặc việc cụ thể vào chỗ đó |
| A4 | Từ "AI-ese" | *hành trình, bức tranh, chìa khóa, bí mật, sức mạnh, giải pháp toàn diện, nâng tầm, tối ưu hóa, lan tỏa, truyền cảm hứng, giá trị cốt lõi, nền tảng vững chắc, mảnh ghép, trải nghiệm* | Dùng từ người ta nói hằng ngày; nếu không thay được thì cắt cả câu |
| A5 | Câu nào cũng trọn vẹn, không có từ đệm | Không có *này, ấy, mà, thì, chứ, nhỉ, kiểu, thật ra, đại khái* | Chêm 1–2 từ đệm mỗi 10 giây; cho phép câu bỏ lửng |
| A6 | Không có thái độ, không có ý kiến | Không có *tôi cho rằng, theo tôi, cái này dở, tệ nhất là, tôi ghét* | Thêm ít nhất một câu chê/khen có lý do cụ thể |
| A7 | Tự hỏi tự trả lời theo khuôn | *"Vậy đâu là giải pháp? Đó chính là..."* / *"Tại sao? Bởi vì..."* | Bỏ câu hỏi, vào thẳng ý |

## Tầng B — Cấu trúc

| Mã | Dấu hiệu | Sửa |
|---|---|---|
| B1 | Danh sách đối xứng 3 ý, mỗi ý một câu, không ý nào lệch | Cho các ý lệch độ dài; ý nặng nói kỹ, ý nhẹ nói một câu |
| B2 | Công thức lặp: Hook → 3 ý → tổng kết → CTA, video nào cũng vậy | Đổi trật tự theo chất liệu: mở bằng kết quả, mở bằng câu nói, mở giữa sự việc |
| B3 | Chuyển đoạn bằng câu hỏi tu từ | *"Vậy chuyện gì xảy ra tiếp theo?"* → bỏ, nói tiếp luôn |
| B4 | Kết bài đạo lý | *"Tóm lại, X chính là chìa khóa để..."*, *"Hãy nhớ rằng..."*, *"Đừng quên..."* | Kết bằng thông tin: kết quả, cái còn treo, câu hỏi cụ thể |
| B5 | CTA máy móc | *"Hãy like, share và đăng ký kênh"*, *"Để lại bình luận bên dưới"* | Cắt hoặc đổi thành câu gắn nội dung: *"Ai từng gặp cảnh này chưa?"* |
| B6 | Mục lục hóa lời nói | *Thứ nhất... Thứ hai... Thứ ba...*, *Đầu tiên... Tiếp theo... Cuối cùng...* | Thay bằng mốc thời gian/sự việc: *"Hồi đầu...", "Đến đoạn này thì..."* |

## Tầng C — Nội dung

| Mã | Dấu hiệu | Vì sao lộ |
|---|---|---|
| C1 | Không có chi tiết kiểm chứng được | Không số, không tên riêng, không ngày, không địa điểm, không câu nói |
| C2 | Danh từ chung thay cho tên | *nhiều người, các chuyên gia, một nghiên cứu, xu hướng, cộng đồng mạng* |
| C3 | Cân bằng giả tạo | *"Mặt lợi và mặt hại"*, *"Tuy nhiên cần cân nhắc"* — không dám chọn phe |
| C4 | Nói lại điều ai cũng biết | Không có thông tin mới nào so với hiểu biết sẵn có của người xem |
| C5 | Không có nhân vật, không có cái giá phải trả | Không ai bị gì, không mất gì, không sai gì |
| C6 | Số liệu không nguồn, tên riêng đáng ngờ | Dấu hiệu ảo giác — kiểm tra trước khi tin |

## Tầng D — Giọng, caption, hình

| Mã | Dấu hiệu |
|---|---|
| D1 | Caption in hoa cả dòng, chữ vàng trắng kiểu kênh tổng hợp, khối đều nhau |
| D2 | Caption hiện từng cụm rời rạc, không khớp nhịp ngắt hơi của người nói |
| D3 | Nhạc nền một track chạy suốt, không có tiếng môi trường, không có tiếng động khớp hành động |
| D4 | Cắt cảnh đều 2–3 giây, không có nhịp nhấn theo nội dung |
| D5 | Ảnh/video AI: bàn tay, chữ trong hình, ánh sáng đều bất thường, chuyển động lơ lửng, vật thể đổi hình giữa các khung |
| D6 | Video tổng hợp nhiều clip rời rạc không cùng nguồn, ghép lại bằng caption chung một chủ đề |

## Tầng E — Kết bài

| Mã | Dấu hiệu |
|---|---|
| E1 | Câu tổng kết không thêm thông tin nào mới |
| E2 | Lời khuyên chung chung: *"Hãy luôn cẩn thận"*, *"Hãy là người tiêu dùng thông minh"* |
| E3 | CTA + lời cảm ơn + lời chúc liền một hơi |

## Cách chấm mức lộ (thô)

Đếm số tầng có ít nhất một dấu hiệu, cộng cổng 3 giây:

| Số tầng dính (tính cả tầng 0) | Mức | Diễn giải |
|---|---|---|
| 0–1 | 2–3/10 | Còn giống người, chỉ vài chỗ vụng |
| 2–3 | 5–6/10 | Nghe ra máy ở đoạn đầu, còn theo dõi được |
| 4–5 | 8–9/10 | Vừa vào là biết, người xem lướt ngay |
| 6 | 10/10 | Mọi tầng đều dính — khuôn mẫu hoàn chỉnh của video AI |

Đây là ước lượng theo số dấu hiệu, **không phải** phán quyết video do AI làm hay không.
