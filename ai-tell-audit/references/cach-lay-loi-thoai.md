# Lấy lời thoại từ video

Thứ tự ưu tiên: có phụ đề → dùng phụ đề; không có → transcribe; vẫn không được → cắt khung hình đọc caption cháy sẵn và nói rõ giới hạn.

## 1. Video trên máy

- Gọi công cụ `AudioTranscribe` với đường dẫn file (nhận cả `.mp4`, `.wav`, `.mp3`, tối đa 1 GB). Kết quả là lời thoại kèm mốc thời gian.
- Nếu `AudioTranscribe` lỗi: tách âm thanh bằng ffmpeg rồi thử lại.

Tìm ffmpeg có sẵn trên máy:

```bash
which ffmpeg || python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"
```

Nếu chưa có: `python -m pip install -q imageio-ffmpeg`.

## 2. Link YouTube / Shorts / TikTok

```bash
python -m pip install -q yt-dlp
# Xem tiêu đề, kênh, thời lượng
python -m yt_dlp --skip-download --print "TITLE=%(title)s|CHANNEL=%(channel)s|DUR=%(duration)s" "<link>"
# Thử lấy phụ đề có sẵn
python -m yt_dlp --skip-download --write-auto-subs --write-subs --sub-langs "vi,vi-orig,en" --sub-format vtt "<link>"
# Không có phụ đề thì tải video về để trích âm thanh / khung hình
python -m yt_dlp -f mp4 -o "vid/%(id)s.%(ext)s" "<link>"
```

- Shorts phần lớn **không có phụ đề** → tải mp4 rồi transcribe bằng `AudioTranscribe`, hoặc đọc caption cháy sẵn.
- Tải có thể chậm (vài phút cho video 60–90 giây) — chạy nền, đừng chặn.

## 3. Đọc caption cháy sẵn trong khung hình

Dùng khi không transcribe được. Caption cháy sẵn là lời thoại (hoặc bản tóm tắt của nó).

```bash
FF=$(python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")
"$FF" -y -loglevel error -ss 0.5 -i video.mp4 -frames:v 1 -vf "scale=360:-1" f_0.5.jpg
"$FF" -y -loglevel error -ss 2   -i video.mp4 -frames:v 1 -vf "scale=360:-1" f_2.jpg
"$FF" -y -loglevel error -ss 4   -i video.mp4 -frames:v 1 -vf "scale=360:-1" f_4.jpg
```

- Lấy khung ở **0.5s, 2s, 4s** cho cổng 3 giây; sau đó mỗi 5–10s một khung để đọc hết mạch caption.
- Mở từng ảnh bằng `ViewImage` để đọc chữ trong khung.

## 4. Người dùng dán lời thoại

Bỏ qua bước 1–3, chạy thẳng bước 3 của `SKILL.md`.

## 5. Ghi rõ giới hạn

Nếu không có lời thoại, báo cáo phải ghi: *"Chưa có transcript — chỉ chẩn đoán được tầng 0 và tầng D (giọng/caption/hình)"*. Không suy đoán lời thoại từ tiêu đề.
