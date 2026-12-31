---
name: video-script-nguoi
description: Viết kịch bản video ngắn (short/reels/tiktok, video kể chuyện, video báo cáo) bằng lời thoại nghe như người nói — không sáo rỗng, không đều nhịp như máy, không kết bài đạo lý, không CTA máy móc. Kịch bản xuất theo cấu trúc Hook 3 giây / Thân / Kết, kèm caption ngắt theo nhịp thở và ghi chú quay. Dùng khi người dùng nhờ "viết kịch bản video", "viết lời thoại video ngắn", "script short", "lời bình video", "voiceover", "video báo cáo", hoặc khi cần sửa kịch bản video đang bị mùi AI.
agent_created: true
---

# Video Script Người — kịch bản video nghe như người nói

## Đầu vào

- Chủ đề + chất liệu thật (số, tên, sự việc, câu nói, ảnh/video có sẵn).
- Thời lượng đích (mặc định 60 giây ≈ 140–160 chữ tiếng Việt lời thoại).
- Nền tảng (Shorts/TikTok/YouTube) và người xem.

Thiếu chất liệu cụ thể thì hỏi xin 2–3 chi tiết thật trước khi viết. **Không bịa số, tên, sự kiện** để lấp chỗ trống.

## Đầu ra (đúng 4 phần, không thêm)

```
## HOOK (0–3 giây)
<1–2 câu, ≤ 20 chữ>

## THÂN
<lời thoại liền mạch, chia đoạn theo nhịp nói; ghi [cắt cảnh: ...] ở chỗ đổi hình>

## KẾT
<1–2 câu>

## CAPTION
<3–6 dòng, mỗi dòng ≤ 6 chữ, ngắt theo nhịp thở>
```

## Luật bắt buộc

Đọc `../ai-tell-audit/references/luat-vang-cho-video.md` và tuân đủ 15 luật. Sáu điều nặng nhất, kiểm trước khi giao:

1. **Hook là sự việc, không phải lời dẫn.** Cấm *"Bạn có biết..."*, *"Hãy tưởng tượng..."*, *"Xin chào các bạn"*, nhãn treo kiểu tiêu đề.
2. **Mỗi 10 giây một chi tiết kiểm chứng được** — số, tên, ngày, câu nói, hành động.
3. **Cấm khung câu**: *Không chỉ... mà còn*, *Không phải... mà là*, *Tuy nhiên*, *Hơn nữa*, *Tóm lại*, *Thứ nhất / Thứ hai / Thứ ba*.
4. **Nhịp lệch**: có câu ≤ 6 chữ, có câu ≥ 20 chữ; không quá 3 câu liền nhau dài bằng nhau ±2 chữ.
5. **Có thái độ và có chỗ ngập ngừng**: ít nhất một câu khen/chê kèm lý do; 1–2 từ đệm (*này, ấy, mà, thì, chứ*) mỗi 30 giây.
6. **Kết bằng thông tin hoặc câu hỏi gắn nội dung**, không đạo lý, không *"Hãy like, share, đăng ký kênh"*.

## Tự kiểm trước khi giao

```bash
python ../ai-tell-audit/scripts/scan_ai_tells.py <file_lời_thoại>
```

- Mục "DIEM DANH" phải **trắng** (không dấu `[x]` nào).
- "he so deu" phải **≥ 0.35**; "so cau cut (<7 chu)" phải **≥ 1**.
- "so con so" + "ten rieng giua cau" phải **≥ 2**.
- Đọc to lên: nghe như người nói, không như đọc báo. Không đạt thì viết lại, không giao bản nháp.
