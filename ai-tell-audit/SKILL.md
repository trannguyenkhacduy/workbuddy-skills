---
name: ai-tell-audit
description: Soi một video (hoặc lời thoại/kịch bản) do AI khác làm để chỉ ra lỗi văn phong khiến người xem vừa vào đã nhận ra là dùng AI. Chẩn đoán theo cổng 3 giây đầu (giọng đọc, câu mở, nhịp câu, caption) rồi quét toàn bộ lời thoại theo 5 tầng dấu hiệu, kèm trích dẫn nguyên văn, lý do người xem nhận ra và câu sửa. Dùng khi người dùng gửi video/link video/phụ đề và hỏi "video này lỗi gì", "vì sao biết là AI", "soi văn phong AI", "audit video AI", "mùi AI", hoặc khi cần rút bài học từ video AI để đưa vào skill tạo video/báo cáo/thuyết trình.
agent_created: true
---

# AI Tell Audit — soi lỗi văn phong làm lộ AI trong video

## Mục đích

Người xem không nhận ra AI vì "văn dở". Họ nhận ra vì **không có người**: không chi tiết cụ thể, không thái độ, nhịp đều như máy, câu mở sáo rỗng, caption đều khối. Skill này chỉ đúng chỗ đó, kèm bằng chứng nguyên văn và câu sửa.

## Ranh giới (theo `scope-discipline`)

- **A** = chẩn đoán video được gửi: lỗi gì, vì sao người xem vừa vào đã biết là AI, sửa thế nào.
- Không tự viết lại cả video, không làm thumbnail, không tư vấn chiến lược kênh, không phân tích thuật toán đề xuất — trừ khi được nhờ thêm.
- **Không bịa dẫn chứng.** Mọi trích dẫn phải lấy từ lời thoại/caption thật của video. Không lấy được lời thoại thì nói rõ giới hạn và chỉ chẩn đoán phần nhìn thấy được (khung hình, caption).

## Quy trình 6 bước

### Bước 1 — Lấy lời thoại (làm trước khi chẩn đoán)

| Nguồn | Cách làm |
|---|---|
| File video/audio trên máy | Trích âm thanh rồi transcribe — xem `references/cach-lay-loi-thoai.md` |
| Link YouTube/Shorts/TikTok | `python -m yt_dlp --skip-download --write-auto-subs ...`; không có phụ đề thì tải mp4, cắt khung hình đọc caption cháy sẵn, hoặc transcribe |
| Người dùng dán lời thoại / kịch bản | Dùng luôn, không cần bước 1 |
| Bí đường | Hỏi xin transcript. **Không đoán nội dung video.** |

### Bước 2 — Cổng 3 giây (ưu tiên số 1, vì đây là câu hỏi của người dùng)

Bốn tín hiệu người xem bắt được **trước khi kịp hiểu nội dung**:

1. **Giọng** — TTS đều, không ngắt hơi, không tiếng thở/cười, phát âm sai tên riêng.
2. **Câu mở** — sáo rỗng (*"Bạn có biết..."*, *"Hãy tưởng tượng..."*, *"Xin chào các bạn"*) hoặc nhãn treo kiểu tiêu đề (*"XE BEN"*, *"BẢN GỐC | BẢN NHÁI"*) thay vì một tình huống/sự việc.
3. **Nhịp** — các câu dài gần bằng nhau, không có câu cụt, không có chỗ ngập ngừng.
4. **Caption** — khối chữ đều, in hoa cả dòng, emoji rải đều mỗi dòng, xuống dòng không theo nhịp thở.

### Bước 3 — Quét 5 tầng dấu hiệu

Đọc `references/bo-dau-hieu-ai.md`, đối chiếu từng tầng. Chạy `scripts/scan_ai_tells.py <file_lời_thoại>` để có số liệu thô (mật độ từ nối sách vở, độ đều của câu, số chi tiết cụ thể, khẩu ngữ...). Số liệu chỉ để chống bỏ sót, không thay thế việc đọc.

### Bước 4 — Chốt lỗi gốc (2–3 lỗi, không phải 20 lỗi vặt)

Phần lớn video AI mắc một trong bốn gốc:

| Gốc | Biểu hiện |
|---|---|
| **Văn viết đọc lên** | Câu trọn vẹn, từ nối sách vở, không có từ đệm khẩu ngữ |
| **Không có người kể** | Không "tôi", không thái độ, không chỗ nào dám nói cái dở |
| **Không có chi tiết** | Không số, không tên riêng, không ngày, không tình huống cụ thể |
| **Khuôn mẫu** | Hook → 3 ý đối xứng → tổng kết → CTA; video nào cũng như video nào |

### Bước 5 — Báo cáo

Trả lời theo đúng thứ tự này, gọn:

```
## <tên video> — <kênh> — <thời lượng>

### 1. Vì sao vừa vào 3 giây đã biết là AI
| Tín hiệu | Bằng chứng (nguyên văn) | Người xem nghĩ gì |
|---|---|---|

### 2. Lỗi theo tầng
| # | Tầng | Lỗi | Trích dẫn | Sửa thành |
|---|---|---|---|---|

### 3. Lỗi gốc
<2–3 gạch đầu dòng, mỗi dòng một câu>

### 4. Mức lộ AI (thô): x/10
<1 câu giải thích, ghi rõ đây là ước lượng theo số dấu hiệu, không phải phán quyết>
```

- Mục 2 chỉ giữ lỗi **có trích dẫn thật**; tối đa 8 dòng, xếp nặng → nhẹ.
- Câu "Sửa thành" phải viết được thành câu nói tự nhiên, không phải lời khuyên chung (*"thêm chi tiết cụ thể hơn"* là vô nghĩa).

### Bước 6 — Đưa luật sang skill khác (khi được nhờ)

Bộ luật đã chuẩn hóa nằm ở `references/luat-vang-cho-video.md`. Skill `bien-kich-video-phan-tich` đã nhúng sẵn; `human-prose-vn`, `anti-echo-content-intelligence`, `ppt-mono-evidence`, `tieuluan-doan-format` đều trỏ tới cùng file này — sửa luật một chỗ là tất cả cùng đổi.

## Chống sai

- Kết luận là **"dấu hiệu văn phong giống máy"**, không phải "video này chắc chắn do AI làm".
- Không bịa số liệu về tỷ lệ người xem, không bịa thời điểm người xem rời video.
- Video mẫu để đối chiếu: `references/ca-mau.md`.
