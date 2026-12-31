---
name: ppt-mono-evidence
description: Tạo bộ PowerPoint (.pptx) có hiệu ứng chuẩn thuyết trình theo phong cách monochrom (đen - trắng - xám), đầy đủ các thành phần cơ bản, tuân theo quy tắc 6 hàng x 6 chữ cho phép linh hoạt để liệt kê nội dung chính, có hệ thống slide bằng chứng trực quan cho từng dẫn chứng (ví dụ nhóm sửa chỗ A: ảnh chụp TRƯỚC khi sửa khoanh vùng A, ảnh SAU khi sửa và phóng to, dẫn ra KẾT QUẢ đo được) và tự động xuất thêm 1 file HTML tương tác sau khi xong PPT để show cái đúng - cái sai, kéo so sánh trước/sau, bấm thử phương án xem kết quả thực tế. Dùng khi người dùng nhắc "PPT monochrom", "6 hàng 6 chữ", "PPT có hiệu ứng", "show bằng chứng trước sau", "ảnh chụp trước khi sửa sau khi sửa", "thuyết trình nhóm sửa A", "kèm bản HTML tương tác", "slide show đúng sai".
agent_created: true
---

# PPT Monochrom — Hiệu ứng, Bằng chứng Trước/Sau và Bản HTML Tương tác

> **Luật chống mùi AI dùng chung:** lời thuyết trình, tiêu đề slide và phần dẫn chuyện phải theo `../ai-tell-audit/references/luat-vang-cho-video.md`. Riêng slide: tiêu đề nêu vấn đề/kết quả cụ thể, không dùng nhãn rỗng kiểu "Tổng quan", "Giải pháp"; không kết bằng lời cảm ơn sáo.

> **Bố cục học từ Canva Education:** bộ bố cục và thứ tự slide chuẩn ở `../canva-presentation/references/bo-cuc-slide.md`. Dùng ngay trong monochrom (không lấy màu, chỉ lấy hình học và thứ tự): `bento` — ô chữ nhật không đều, mỗi ô một ý, xen ô đặc `#111111` và ô `#F2F2F2`; `split` 55/45 — ảnh/sơ đồ một bên, 2–3 ý một bên; `big-number` — số liệu 96–140 DSL kèm một dòng nguồn; `timeline` — 4 thẻ bước; `quote` — trích dẫn Times New Roman 60 DSL với thanh dọc bên trái. Cần bản nhiều màu kiểu Canva (pastel, retro, editorial, notebook...) thì dùng skill `canva-presentation`.

Skill này tạo **hai sản phẩm đồng bộ từ cùng một nội dung**:
1. Tệp PowerPoint `.pptx` (dựng bằng pipeline chính thức của WorkBuddy qua skill `workbuddy-pptx` và `slidep` DSL, có hiệu ứng `<Animation>` thật trong chế độ trình chiếu).
2. Tệp HTML tương tác độc lập `.html` (sinh bằng script kèm theo từ cùng `deck_plan.json`, mở bằng trình duyệt bất kỳ không cần server, ảnh nhúng sẵn base64).

## 1. Năm ràng buộc cốt lõi (không được vi phạm)

### A. Quy tắc 6 hàng × 6 chữ — linh hoạt nhưng đủ ý
- **Mục đích:** slide chỉ liệt kê **nội dung chính**, không chép nguyên đoạn văn thuyết trình lên màn hình.
- **Mức chuẩn hướng tới:** tối đa **6 dòng** mỗi slide, mỗi dòng khoảng **6 chữ** (đếm từ tiếng Việt, không tính dấu câu).
- **Khoảng linh hoạt cho phép:** **3–8 dòng/slide**, mỗi dòng tối đa khoảng **8–10 chữ** nếu cắt thêm sẽ gãy nghĩa hoặc mất thuật ngữ chính xác. Một dòng chứa tên hàm, lệnh lệnh code hoặc nhãn kỹ thuật đặc thù được dài hơn chút nếu không tràn khung (luôn chạy `slidep lint`).
- **Khi vượt quá mức linh hoạt:** tách thành 2 slide liền mạch (tiêu đề rõ nghĩa, không đặt tên chung chung kiểu "Phần 1", "Phần 2" vô nghĩa) hoặc chuyển phần giải thích sang slide bằng chứng trực quan. **Không bao giờ** giảm font chữ nhỏ hơn **24 pt trong PowerPoint** (`fontSize` DSL ≥ 32, xem mục 1D) để nhồi chữ — với cỡ chữ 24 pt chỉ nên để 5–6 dòng mỗi slide (tối đa 8 dòng khi câu thực sự ngắn và không xuống dòng), không nén font nhỏ hơn, và không nén câu thành những từ rời vô nghĩa chỉ để đếm đủ 6 chữ.
- **Anti-Echo (bắt buộc):** tuyệt đối **không in** các dòng kiểu *"Quy tắc 6x6"*, *"Slide tuân thủ 6 hàng 6 chữ"* hay *"Style monochrom"* lên chính slide — đó là chỉ dẫn cho người làm, không phải nội dung cho người xem (tuân theo `anti-echo-content-intelligence`). Cũng không tự thêm trang ghi nguồn phông, lời cảm ơn hay phụ lục nếu không thuộc phạm vi chuẩn được chọn ở mục 2.

### B. Style monochrom tuyệt đối và cách nói "đúng – sai" không bằng màu
- **Bảng màu duy nhất được dùng:** `#FFFFFF` (nền chính), `#F2F2F2` (nền khối phụ), `#E5E5E5` / `#D9D9D9` (đường kẻ mảnh), `#737373` (chú thích), `#444444` (chữ phụ), `#111111` (chữ chính), `#000000` (khối nhấn, viền đậm).
- **Không dùng** bất kỳ màu có sắc nào (xanh lá, đỏ, xanh dương, vàng...) cho nền, chữ, icon, biểu đồ, khung hình — kể cả màu mặc định của component. Ảnh chụp minh chứng được chuyển **grayscale** bằng `scripts/prep_evidence_image.py` (và `slidep` có thể thêm `filter: 'grayscale(100%)'`).
- **Vì không có đỏ/xanh, cái đúng và cái sai phải phân biệt bằng 3 tín hiệu cùng lúc:**
  1. Ký hiệu + chữ: `✕ SAI / TRƯỚC KHI SỬA` đối lập `✓ ĐÚNG / SAU KHI SỬA`.
  2. Kiểu đường viền: TRƯỚC dùng **nét đứt** (`1.5px dashed #444444`) trên nền xám nhạt `#F2F2F2`; SAU dùng **nét liền dày** (`3px solid #000000`) trên nền trắng.
  3. Nhãn trạng thái dạng tag chữ: tag trắng viền đen cho Trước, tag nền đen chữ trắng cho Sau.

### C. Cấu trúc PPT tiêu chuẩn đầy đủ thành phần
Một bộ PPT tiêu chuẩn gồm các nhóm thành phần sau (chỉ bố trí số trang hợp lý với quy mô A, không chèn thành phần trống rỗng):
1. **Trang bìa:** tên đề tài, tên nhóm/thành viên (nếu có), lớp/ngày hoặc bối cảnh trình bày.
2. **Mục lục / Dẫn nhập nội dung:** nêu 3–5 hạng mục lớn (hoặc gộp với Mục tiêu nếu deck ngắn ≤ 7 trang).
3. **Bối cảnh – Vấn đề cần giải quyết:** nêu rõ vấn đề và phạm vi/mục tiêu của nhóm (gắn với các "chỗ A" sẽ chứng minh).
4. **Nội dung chính (liệt kê theo 6×6 linh hoạt):** các ý chính / giải pháp / thành phần đã thực hiện — mỗi slide một thông điệp trung tâm.
5. **Chuỗi slide Bằng chứng (phần trọng tâm):** mỗi dẫn chứng là một chuỗi logic khép kín (xem mục 3), không chỉ dán ảnh cho đủ.
6. **Kết luận / Kết quả tổng thể:** tổng hợp những gì đã đạt được so với mục tiêu, hạn chế thực tế còn lại (nếu có trong tài liệu), kết luận ngắn gọn.
7. **Trang khép (Tài liệu tham khảo / Cảm ơn):** chỉ thêm khi có trích nguồn thật hoặc phù hợp thói quen thuyết trình; không bịa nguồn.

### D. Cỡ chữ tối thiểu 24 pt trên PowerPoint (ràng buộc cứng)
- **Mọi chữ xuất hiện trên slide `.pptx`** — tiêu đề, gạch đầu dòng, nhãn tag (`TRƯỚC`/`SAU`), chú thích ảnh, dải kết quả, nhãn nút/bảng, và cả kicker hay số trang nếu thêm — **không được nhỏ hơn 24 pt khi mở bằng PowerPoint**.
- **Quy đổi đã kiểm chứng trên `slidep`:** với canvas mặc định 1280×720, `slidep` xuất cỡ chữ theo hệ số **1 `fontSize` DSL = 0,75 pt PowerPoint** (ghi vào OOXML `sz` tính bằng 1/100 pt). Vì vậy:
  - `fontSize: 24` (DSL) → `sz="1800"` = **18 pt** → **SAI, cấm dùng**.
  - `fontSize: 32` (DSL) → `sz="2400"` = **24 pt** → **mức tối thiểu cho phép**.
  - Công thức: `fontSize_DSL = ceil(pt_mong_muon / 0.75)`. Muốn 24 pt thì `fontSize` tối thiểu là **32**.
- **Khuyến nghị thang chữ DSL:** tiêu đề slide `fontSize: 38–44` (28,5–33 pt); chữ thân/gạch đầu dòng/nhãn/chú thích `fontSize: 32–36` (24–27 pt); con số kết quả nổi bật `fontSize: 40–56` (30–42 pt); tiêu đề trang bìa `fontSize: 52–60` (39–45 pt). **Tuyệt đối không dùng** `fontSize` 12, 13, 14, 15, 16, 22... trong bất kỳ thẻ `<Text>` nào.
- **Bỏ kicker nhỏ và số trang nhỏ** (như mẫu 13px/12px cũ) để dành diện tích cho nội dung chính ở cỡ ≥ 24 pt; nếu bắt buộc có thì cũng phải đặt `fontSize` DSL ≥ 32.
- **Kiểm tra sau khi dựng PPT (không chụp màn hình):** chạy đoạn kiểm tra XML dưới đây để xác nhận mọi thuộc tính `sz` trên slide đều `≥ 2400`:

```bash
python -c "import sys,zipfile,re; z=zipfile.ZipFile(sys.argv[1]); vals=[int(v) for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml') for v in re.findall(r'\\bsz=\"(\\d+)\"', z.read(n).decode('utf-8'))]; bad=[v for v in vals if v<2400]; print('min_pt=', min(vals)/100 if vals else None, 'count_below_24pt=', len(bad)); assert not bad, 'Phát hiện chữ nhỏ hơn 24 pt!'" "<đường-dẫn-file.pptx>"
```

### E. Cấm bịa bằng chứng và cấm chụp màn hình PPT
- **Không bịa số liệu kết quả:** chỉ điền phần trăm, mili-giây, tỷ lệ lỗi... khi có số liệu thật do người dùng cung cấp hoặc đo được từ tài liệu. Nếu chưa có số đo, viết kết quả định tính trung thực và đánh dấu rõ trong báo cáo ngoài slide (1 dòng cuối) phần nào cần bổ sung số đo thực tế.
- **Không làm giả ảnh chụp màn hình:** ưu tiên ảnh chụp thật người dùng cung cấp. Khi chưa có ảnh, dùng **đoạn code văn bản trước/sau lấy từ file thật** (bằng chứng thật), hoặc khung minh họa có nhãn rõ ràng *"Minh họa cấu trúc — thay bằng ảnh chụp thật"* ở chú thích; không dùng AI tạo ảnh giả mạo ảnh chụp màn hình thật.
- **CẤM TUYỆT ĐỐI chụp màn hình / render slide `.pptx` thành ảnh hoặc PDF để tự kiểm tra** (tuân thủ luật cao nhất của `workbuddy-pptx`): không `soffice` convert, không Playwright chụp slide, không đọc ảnh render của slide. Kiểm tra PPT bằng `slidep lint`, đọc lại file `.slide` và mở kiểm tra file bằng `python-pptx`. Chỉ **đọc (Read)** các tệp **ảnh chụp đầu vào** do người dùng cung cấp để xác định vị trí chỗ A trước khi khoanh vùng.

## 2. Hiệu ứng trong PPT (`<Animation>` của slidep)

Dùng component `<Animation>` của `slidep` để xuất hiệu ứng OOXML `<p:timing>` thật trong PowerPoint:
- **Kịch bản hiệu ứng chuẩn cho slide bằng chứng (`mode: reveal`):**
  - Mặc định trên màn hình đã có tiêu đề và khung vấn đề; click 1 → cột **TRƯỚC** hiện (`animType="fadeIn"` hoặc `"wipe"` `direction="left"`); click 2 → cột **SAU** hiện; click 3 → thanh **KẾT QUẢ** hiện (`animType="fadeIn"` hoặc `"wipe"`).
  - Nếu người trình bày thích nói liền mạch không bấm nhiều, dùng `startType="afterPrevious"` với `delay={200}` cho các bước phụ; mặc định `startType="click"` cho bước Trước → Sau → Kết quả để chủ động nhịp kể chuyện.
- **Giới hạn bắt buộc:** tối đa **4 hiệu ứng/slide**, một bộ dùng **một kiểu chính** (`fadeIn` cho toàn bộ, hoặc `wipe` cho các khối bằng chứng), `duration` 300–600ms, `delay` ≤ 500ms.
- `<Animation>` **chỉ được bọc đúng 1 phần tử con** — muốn hiện cả nhóm (ảnh + chú thích) thì bọc nhóm trong `<Box>...</Box>` rồi bọc `<Animation>` bên ngoài `<Box>` đó.
- Không đặt hiệu ứng lên tiêu đề trang bìa kiểu nhảy múa, trang trí, đường kẻ, logo hay số trang; không cho danh sách 6 dòng chạy `fadeIn` từng dòng làm chậm nhịp nói (trừ khi người dùng nhờ rõ).

## 3. Thiết kế slide bằng chứng cho từng dẫn chứng ("chỗ A")

Mỗi dẫn chứng phải trả lời được 4 câu hỏi: **Sửa ở đâu (chỗ A)? → Trước sửa trông/như thế nào? → Sau sửa trông/như thế nào? → Dẫn đến kết quả gì?**

Hỗ trợ **4 kiểu trình bày linh hoạt** — chọn theo tính chất bằng chứng, có thể trộn các kiểu khác nhau cho các dẫn chứng trong cùng bộ PPT:

| Kiểu (`mode` trong plan) | Bố cục và khi nào dùng |
|---|---|
| **`split`** (mặc định) | Hai cột **TRƯỚC** và **SAU** ngang nhau có chú thích + dải **KẾT QUẢ** nằm ngang phía dưới (chỉ số Trước → Sau). Dùng khi ảnh chụp/code đọc rõ ở cỡ nửa màn hình. |
| **`zoom`** | Ảnh toàn màn hình ở cột trái + **khung phóng to chỗ A** cắt từ ảnh gốc ở cột phải (bản Trước và Sau đặt cạnh nhau hoặc lần lượt). Dùng khi chụp cả màn hình làm chữ vùng A nhỏ, người ngồi xa không đọc được. |
| **`reveal`** | Cùng bố cục `split` nhưng các khối Trước, Sau và Kết quả được bọc `<Animation startType="click">` để hiện dần từng bước khi nhấp chuột. Dùng cho phần mở đầu chuỗi bằng chứng quan trọng nhất hoặc slide "cái sai dẫn tới cái đúng". |
| **`before-after-chain`** (dải 3 chặng) | Ba khối theo chiều ngang: `1. Lỗi / Vấn đề tại A` → `2. Cách sửa & Bằng chứng sau sửa` → `3. Kết quả đo được`. Dùng khi muốn nhấn mạnh quá trình suy luận và lý do sửa hơn là so sánh ảnh lớn (chỉ nên dùng khi chữ và hình trong mỗi khối vừa vặn, không nhồi 3 ảnh chụp nhiều chữ vào 1 trang). |

Chi tiết JSX mẫu cho từng bố cục (tính sẵn kích thước 1280×720, chỉ flex, không grid/calc) nằm trong `references/blueprint-and-layouts.md` — đọc file này trước khi viết `.slide`.

## 4. Quy trình thực hiện 5 bước

### Bước 1 — Chuẩn bị dự án và dữ kiện (làm nhanh, không hỏi lan man)
- Load skill `workbuddy-pptx` và đọc các tài liệu DSL bắt buộc (`box.md`, `text.md`, `image.md`, `animation.md`; thêm `codeblock.md` nếu cần — nhưng với monochrom tuyệt đối ưu tiên khối `<Text>` nền `#F2F2F2` font monospace để tránh highlight màu).
- Tạo thư mục dự án theo chuẩn `workbuddy-pptx` (`<project_dir>/assets/`, `<project_dir>/slides/`). Tên file ảnh trong `assets/` chỉ dùng chữ thường không dấu, số, gạch dưới (ví dụ `fix1_before.png`, `fix1_before_zoom.png`).
- Chỉ hỏi người dùng tối đa **1 lượt** (gộp ≤ 3 câu ngắn) nếu thiếu thông tin bắt buộc mà không thể suy ra: chủ đề chính xác, vị trí ảnh chụp thật (nếu có) hoặc file code nguồn để lấy bằng chứng trước/sau, và số liệu kết quả. Nếu người dùng nói "tự làm ví dụ/demo", được phép tạo dữ liệu minh họa nhưng phải ghi chú rõ trong chú thích là *dữ liệu minh họa*.

### Bước 2 — Xử lý ảnh bằng chứng và lập `deck_plan.json`
Với mỗi ảnh chụp thật (Trước và Sau), chạy script xử lý ảnh để grayscale, khoanh vùng chỗ A và cắt bản zoom:
```bash
python "<thu-muc-skill>/scripts/prep_evidence_image.py" "<anh_goc.png>" \
  --out-before "<project_dir>/assets/fix1_before.png" \
  --out-zoom "<project_dir>/assets/fix1_before_zoom.png" \
  --box 320,180,420,210 --pad 60 --hotspot-json "<project_dir>/assets/fix1_before_meta.json"
```
- Xác định tọa độ `--box x,y,w,h` (pixel trên ảnh gốc) bằng cách dùng `Read` trên **tệp ảnh chụp đầu vào** (được phép và cần thiết để khoanh đúng chỗ A — không phải ảnh chụp slide).
- Chạy tương tự cho ảnh **Sau khi sửa** (`fix1_after.png`, `fix1_after_zoom.png`).
- Soạn `deck_plan.json` đặt tại `<project_dir>/deck_plan.json` theo schema và ví dụ mẫu trong `references/blueprint-and-layouts.md` và `assets/deck_plan.example.json`. Đây là **nguồn dữ liệu chung** để viết các file `.slide` và để sinh HTML — giúp nội dung hai bản khớp nhau tuyệt đối.
- Trường `hotspot` trong plan lấy từ `hotspot_percent` do script in ra (hoặc tự tính % nếu khoanh bằng Box overlay của slidep) để HTML vẽ vùng bấm tương tác đúng vị trí chỗ A.

### Bước 3 — Dựng `.pptx` có hiệu ứng qua `workbuddy-pptx` (`slidep`)
Đi theo đúng các bước tạo PPT của skill `workbuddy-pptx` (`slidep create` → mở preview cho người dùng theo hướng dẫn của skill đó → viết từng `slides/NN.slide` → `slidep upsert-dsl` → `slidep lint`, sửa lỗi layout cho đến khi đạt; không screenshot PPT).
- Dùng bảng màu monochrom ở mục 1B, kích thước an toàn cho canvas 1280×720 (padding 40–48px, tổng chiều cao các khối ≤ 624–640px). Mọi `<Text>` đều đặt `fontSize` DSL **≥ 32** (≥ 24 pt trong PowerPoint, mục 1D) và luôn kèm `lineHeight` hợp lý để không tràn khung.
- Nhúng ảnh bằng `<Image src="assets/fix1_before.png" style={{ width: '100%', height: 300, objectFit: 'contain' }} />` (có thể kèm `filter: 'grayscale(100%)'`). Với ảnh code chữ nhỏ, ưu tiên bố cục `zoom` có ảnh `_zoom.png`.
- Khi dùng `mode: reveal`, bọc 3 khối lớn vào `<Animation>` (tối đa 3–4 hiệu ứng trên trang đó). Lưu ý `slidep` xếp vị trí các `<Animation>` như phần tử bình thường trong `<Box>` cha — bọc `<Animation>` trực tiếp vào vị trí layout mong muốn bên trong `<Box flexDirection="row">` hoặc `<Box flexDirection="column">`.

### Bước 4 — Sinh bản HTML tương tác sau khi PPT hoàn tất
Chạy:
```bash
python "<thu-muc-skill>/scripts/build_interactive_html.py" \
  --plan "<project_dir>/deck_plan.json" \
  --out "<project_dir>/<ten_file>.html"
```
Script tự kiểm tra đường dẫn ảnh và nhúng base64; nếu báo `FileNotFoundError` thì sửa lại đường dẫn ảnh trong `deck_plan.json` (tính tương đối từ thư mục chứa `deck_plan.json`) rồi chạy lại. Script thành công sẽ in `OK: created ... (N slides)`. Không chụp màn hình để kiểm tra; kiểm tra đầu ra bằng cách đọc lại mã HTML/log và đảm bảo đủ số slide.

Bản HTML tạo ra có sẵn các tính năng tương tác sau (không cần mạng):
- **Điều hướng trình chiếu:** nút Trước/Tiếp, phím `←` `→` `Space`, thanh tiến độ, `M` mở lưới mục lục nhảy trang, `F` toàn màn hình, `N` bật/tắt ghi chú thuyết trình (khi `notes` được cung cấp trong plan).
- **Slide bằng chứng (`evidence`):**
  - Chế độ xem: `Song song`, `Kéo so sánh` (thanh trượt chia đôi ảnh Trước/Sau để rê chuột so sánh trực tiếp — xuất hiện khi có đủ 2 ảnh), `Phóng to chỗ A` (hiện ảnh crop zoom do bước 2 tạo), `Chỉ xem Trước`, `Chỉ xem Sau`.
  - Nút `Khoanh vùng A` nháy sáng khung định vị đúng vùng lỗi trên ảnh; bấm trực tiếp vào khung chỗ A trên ảnh để đọc ghi chú giải thích lỗi tại chỗ.
  - Chế độ `mode: "reveal"`: nút (hoặc phím `R`/`Space`) hiện từng phần, mở cuối cùng là hộp **Kết quả** kèm thẻ chỉ số Trước → Sau.
- **Slide cái đúng – cái sai (`right_wrong`):** hiển thị tình huống và các phương án. Ngưởi nghe **bấm thử một phương án bất kỳ** → thẻ chuyển trạng thái `✓ CÁCH LÀM ĐÚNG` (nền đen) hoặc `✕ CÁCH LÀM SAI` (nét đứt) và khung **Kết quả thực tế khi thực hiện** hiện ra ngay hậu quả, số liệu, ảnh chụp minh họa (nếu có `image`) hoặc đoạn code/log (`text_block`) của riêng phương án đó. Thanh theo dõi đếm `Đã thử X/Y phương án` để người trình bày dẫn cả lớp thử hết các sai lầm trước rồi mới chọn cách đúng.
- **Mô phỏng tham số (`simulator`, gắn thêm vào slide `evidence`, `right_wrong` hoặc làm slide độc lập):** cho phép bật/tắt hoặc đổi các điều kiện (ví dụ "Đã sửa chỗ A" / "Tải hệ thống cao điểm") → cập nhật trạng thái và kết quả tương ứng theo bảng `rules` trong JSON. Mọi kết quả phải lấy từ dữ kiện thật/kịch bản thật của đề tài, không bịa con số.

### Bước 5 — Bàn giao
Gọi `present_files` truyền cả hai tệp: file `.pptx` trước và file `.html` tương tác sau (kèm `cwd` là thư mục workspace). Trong phản hồi chữ, tóm tắt ngắn trong 3–5 dòng:
- Tên hai tệp đã tạo và số trang.
- Cấu trúc chuỗi bằng chứng đã đưa vào (các chỗ A → trước/sau → kết quả nào).
- Cách dùng phần tương tác của bản HTML (kèm lưu ý mở trực tiếp bằng Chrome/Edge).
- Nếu có phần nào do thiếu dữ kiện phải dùng dữ liệu minh họa hoặc chưa có số đo thật, nói rõ **một câu ngắn** ở đây (không ghi nhận xét đó vào slide).
