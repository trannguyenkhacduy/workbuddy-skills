# WorkBuddy skills cá nhân

Bộ skill dùng chung giữa các máy và tài khoản WorkBuddy. Mỗi thư mục là một skill (`SKILL.md` + `references/` + `scripts/`).

## Cài lên máy mới

```bash
git clone https://github.com/trannguyenkhacduy/workbuddy-skills.git
cp -r workbuddy-skills/* ~/.workbuddy-ai/skills/
```

Windows (Git Bash): `cp -r workbuddy-skills/* "$USERPROFILE/.workbuddy-ai/skills/"`

Mở phiên WorkBuddy mới để danh mục skill nạp lại.

## Danh sách

| Skill | Việc |
|---|---|
| `ai-tell-audit` | Soi video/lời thoại do AI khác làm: lỗi văn phong gì, vì sao người xem vừa vào đã biết là AI, sửa thế nào |
| `bien-kich-video-phan-tich` | Biên kịch video phân tích vấn đề: luận điểm trung tâm, lập luận nhiều tầng, dữ kiện kiểm chứng, đã nhúng luật chống mùi AI |
| `human-prose-vn` | Văn tiếng Việt có mạch, ít dấu vết máy viết |
| `anti-echo-content-intelligence` | Chặn hướng dẫn, lời tự bình, nội dung lặp lọt vào sản phẩm |
| `ppt-mono-evidence` | PPT monochrom kèm slide bằng chứng trước/sau và bản HTML tương tác |
| `canva-presentation` | Slide kiểu Canva Education (bento, bold geometric, pastel, notebook, retro, editorial, clean, colorful, minh hoạ đêm Đông Á, tech HUD) xuất thẳng ra .pptx, có script kiểm tra cỡ chữ và font |
| `kho-tai-nguyen` | Kho tài nguyên dùng chung của 10 phong cách đã phân tích: palette .gpl/.css/.json/.txt, ảnh PNG sinh bằng mô hình tạo ảnh (nền bìa, nền nội dung, quả cầu tách nền), mẫu .pptx — dùng được trong Canva, Figma, Photoshop, PowerPoint, Word, web |
| `tieuluan-doan-format` | Chuẩn trình bày tiểu luận, đồ án, báo cáo |
| `chinh-sua-van-ban` | Sửa nhanh văn bản Word theo yêu cầu ngắn |
| `scope-discipline` | Làm A thì chỉ giao A |
| `scope-audit` | Soát phần tự làm thêm trước khi giao |

## Nguồn luật chống mùi AI

`ai-tell-audit/references/luat-vang-cho-video.md` — 15 luật dùng chung. `bien-kich-video-phan-tich`, `human-prose-vn`, `anti-echo-content-intelligence`, `ppt-mono-evidence`, `tieuluan-doan-format` đều trỏ về file này; sửa một chỗ là tất cả cùng đổi.
