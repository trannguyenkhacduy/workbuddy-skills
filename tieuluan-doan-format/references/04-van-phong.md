# Văn phong

Giọng của báo cáo là giọng kỹ thuật, vô nhân xưng, mỗi câu mang một thông tin. Đọc
lên phải thấy người viết đã làm rồi mới viết, không phải viết để đủ trang.

## 1. Chủ thể và ngôi

| Nên | Không nên |
|---|---|
| "Nhóm cài đặt phiên bản rút gọn…" | "Tôi đã cài đặt…" |
| "Hệ thống dùng hai loại kho: …" | "Chúng ta có thể thấy hệ thống dùng…" |
| "Đồ án xử lý hai hệ quả riêng." | "Mình xin trình bày…" |
| "Báo cáo gồm năm chương…" | "Bài làm của em gồm…" |

Chủ thể hành động là **nhóm / đồ án / hệ thống / báo cáo**. Không dùng "tôi",
"em", "chúng ta", "bạn". Không dùng câu hỏi tu từ, không gọi người đọc.

## 2. Nhịp của một đoạn

Ba nhịp, theo đúng thứ tự:

1. **Phát biểu** — một câu nêu vấn đề hoặc khẳng định.
2. **Chứng cứ** — số đo, phạm vi, phiên bản, tên thành phần cụ thể.
3. **Hệ quả** — lựa chọn kỹ thuật, giới hạn, hoặc bước tiếp theo.

Ví dụ đúng nhịp (trích bản gốc): *"Bài toán là khôi phục ranh giới từ cho chuỗi không
dấu cách. Nhóm dùng quy hoạch động trên toàn chuỗi với chi phí dựa trên tần suất xuất
hiện: … Kết quả đo trên 34 câu: 90,8% từ tiếng Anh và 92,5% từ tiếng Việt được tách
đúng."*

Đoạn dài 2–5 câu. Câu 15–35 từ. Một đoạn một ý; ý mới thì xuống đoạn, không xuống
dòng.

## 3. Mở đoạn bằng thuật ngữ in đậm

Ở các mục lý thuyết và mục mô tả chức năng, đoạn mở đầu bằng **cụm thuật ngữ in đậm
kèm dấu chấm**, rồi mới vào nội dung:

> **Ôn tập ngắt quãng.** Đường cong lãng quên của Ebbinghaus cho thấy…
> **Nhận dạng chữ (OCR).** Một hệ OCR gồm hai bước: …
> **Tra từ bằng bôi đen.** Windows không cung cấp API chung để đọc vùng chọn, nên…

Chỉ dùng cho đoạn định nghĩa hoặc đoạn mô tả một chức năng. Không dùng cho đoạn
chuyển ý, đoạn kết luận. Mỗi tiểu mục tối đa 1–2 đoạn mở kiểu này.

## 4. Định lượng thay vì định tính

| Nên | Không nên |
|---|---|
| "Bảng tần suất có 64.325 mục…" | "Bảng tần suất rất lớn…" |
| "popup hiện nghĩa trong khoảng một giây" | "popup hiện nghĩa rất nhanh" |
| "ảnh chụp ở kích thước 390 × 844" | "ảnh chụp cỡ điện thoại" |
| "nặng ~2 GB vì kéo theo PyTorch" | "khá nặng" |

Mọi tính từ định tính phải được thay bằng số, phạm vi, hoặc phép so sánh có mốc.
Nếu chưa đo được thì ghi rõ là chưa đo, không suy diễn.

## 5. Giải thích lựa chọn bằng so sánh

Khi nêu một lựa chọn kỹ thuật, nêu luôn phương án bị loại và lý do bị loại:

> "PP-OCR được chọn thay EasyOCR (nặng ~2 GB vì kéo theo PyTorch) và Tesseract (yếu
> với ảnh nghiêng)."

Cấu trúc: `chọn A thay B (lý do loại B) và C (lý do loại C)`. Tối đa hai phương án
bị loại trong một câu; nhiều hơn thì dùng bảng so sánh.

## 6. Từ nối và cấu trúc câu

- Nhân quả: `nên`, `vì`, `do đó`, `kéo theo`.
- Tương phản: `nhưng`, `còn`, `trong khi`.
- Bổ sung: `cộng`, `kèm`, `thêm`.
- Liệt kê: mở bằng dấu hai chấm, các vế ngăn bằng dấu chấm phẩy, vế cuối bằng `và`.

Tránh: "bên cạnh đó", "hơn nữa", "nhìn chung", "có thể nói rằng", "đáng chú ý là".

## 7. Quy ước chữ và dấu

| Quy ước | Dùng | Không dùng |
|---|---|---|
| Thập phân | `90,8%` | `90.8%` |
| Ngăn cách nghìn | `64.325` | `64,325` |
| Phép nhân | `10 × 20` | `10x20` |
| Khoảng giá trị | `38–45 từ` (gạch ngang) | `38-45` |
| Tên ghép, chú giải | `Bộ từ – danh sách từ đã tra` | dấu gạch nối |
| Viết tắt lần đầu | `Nhận dạng chữ (OCR)` rồi dùng `OCR` | viết tắt không chú giải |
| Tên riêng sản phẩm | giữ nguyên gốc: `PP-OCR`, `SQLite`, `Tkinter` | phiên âm |

Mọi từ viết tắt xuất hiện trong bài phải có mặt trong bảng `DANH MỤC TỪ VIẾT TẮT`.

## 8. Câu kết chương

Chương cuối (Đánh giá kết quả) khép theo trình tự: đối chiếu mục tiêu → hạn chế →
kết luận → hướng phát triển. Câu kết luận mở bằng việc khẳng định vấn đề đã giải
quyết, rồi liệt kê phần khó nhất đã hoàn thành:

> "Hệ thống đã giải quyết được vấn đề đặt ra: … Những phần khó nhất đã hoàn thành: …"

Sau đó là bài học rút ra, dạng danh sách ngắn: *"Nhóm rút ra ba bài học: …"*. Không
kết bằng cảm xúc, không cảm ơn, không hứa hẹn chung chung.

## 9. Những câu phải xoá khi gặp

- "Trong thời đại công nghệ 4.0…", "Ngày nay…", "Như chúng ta đã biết…"
- "Đóng vai trò vô cùng quan trọng", "mang lại nhiều lợi ích thiết thực"
- "Bài tiểu luận của em gồm 3 phần: mở bài, thân bài, kết bài"
- "Do thời gian có hạn nên…" (thay bằng giới hạn phạm vi cụ thể)
- Câu khẳng định không kèm số, tên, hoặc dẫn nguồn.

## 10. Bổ sung từ nghiên cứu bài báo khoa học tiếng Việt (chống khẳng định quá mức và dịch cứng)

Các mục 1–9 giữ nguyên. Phần này bổ sung khi đoạn văn có tính chất nghiên cứu (tổng quan, giả thuyết, kết quả đo, đối chiếu, kết luận), tham chiếu phân tích trong `van-phong-khoa-hoc.md` của skill `human-prose-vn`:

1. **Rào chắn theo bằng chứng:** số đo trực tiếp dùng `cho thấy / ghi nhận`; suy luận từ số đo dùng `có cơ sở cho thấy / gợi ý rằng`; giả thuyết chưa kiểm chứng dùng `có thể / đề xuất giả thuyết`. Không viết `chứng minh rằng / chứng tỏ rằng` cho một phép đo mẫu nhỏ.
2. **Tách liên hệ và nhân quả:** nếu chỉ đo tương quan/mô tả cắt ngang thì viết `liên quan đến` hoặc `có sự khác biệt giữa ...` — không viết `gây ra` hay `dẫn đến`.
3. **Ý nghĩa thống kê không phải mức độ lớn:** khi có kiểm định thì ghi rõ `khác biệt có ý nghĩa thống kê (p<0,05)`; không dùng `tác động một cách đáng kể` (dịch cứng từ *significantly*) thay cho chỉ số p.
4. **Thuật ngữ không thay bằng từ đồng nghĩa tránh lặp:** giữ đúng tên đã định nghĩa (như `bộ từ`, `phiên bản rút gọn`); chỉ dùng đại từ chỉ thay (`cấu hình này`, `bảng này`). Giữ mục 3 (cụm thuật ngữ in đậm đầu đoạn) vì đây là quy ước riêng của skill — không áp dụng luật chống in đậm thuật ngữ của văn nghị luận vào đồ án này.
5. **Đối chiếu nghiên cứu trước ở phần thảo luận/kết quả (nếu bài đã có mục đó):** nối kết quả đo của nhóm với nghiên cứu đã trích dẫn (`Kết quả này tương đồng với ... [x]` hoặc `Cao hơn kết quả của ... do mẫu đo gồm ...`) thay vì chỉ khen mô hình. Không tự thêm mục hạn chế hay hướng phát triển mới khi bài chưa yêu cầu (trừ kết chương cuối theo đúng mục 8).
6. **Gỡ danh từ hóa dịch cứng:** `việc thực hiện việc phân tích` → `phân tích`; `thông qua việc đo` → `bằng phép đo` hoặc `khi đo`; `được tiến hành bởi` → `do nhóm thực hiện` hoặc viết câu chủ động với `Nhóm`.
