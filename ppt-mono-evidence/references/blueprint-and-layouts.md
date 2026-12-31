# Blueprint: Schema `deck_plan.json` và mẫu JSX `slidep` cho `ppt-mono-evidence`

Dùng tài liệu này khi viết `.slide` cho `slidep` và khi lập `deck_plan.json` để sinh HTML tương tác.

## 1. Quy tắc kỹ thuật `slidep` cần nhớ
- Canvas mặc định `1280 × 720px`, chỉ dùng `display: 'flex'` (mặc định column; hàng ngang khai báo `flexDirection: 'row'`). **Không** dùng CSS `grid`, `calc()`, React hooks/import/export. File `.slide` kết thúc bằng biểu thức `<Slide>` cuối cùng.
- Ảnh `<Image src="assets/xxx.png">` phải là đường dẫn **tương đối trong project**, file phải tồn tại trước khi `upsert-dsl` (đặt trong `assets/`).
- Với chữ và icon: không dùng màu ngoài danh sách monochrom (`#FFFFFF`, `#F2F2F2`, `#E5E5E5`, `#D9D9D9`, `#737373`, `#444444`, `#111111`, `#000000`). Component `FAIcon` cũng phải đặt màu xám/đen nếu dùng — an toàn nhất dùng ký tự văn bản `✓`, `✕`, `→` trên `<Text>` để không lọt màu icon.
- Bỏ qua `notes` trong `<Slide>` theo mặc định của `slidep` (chỉ ghi speaker notes vào PPT khi người dùng nhờ rõ). Trường `notes` trong `deck_plan.json` phục vụ chủ yếu cho ngăn ghi chú trên HTML (bấm `N`).

- **Cỡ chữ tối thiểu 24 pt trong PowerPoint = `fontSize` DSL ≥ 32.** Đã đo thực nghiệm trên `slidep` (canvas 1280×720): `fontSize: 24` xuất ra OOXML `sz="1800"` (**18 pt**), `fontSize: 32` xuất ra `sz="2400"` (**24 pt**), tức **1 DSL px = 0,75 pt**. Vì vậy:
  - Mọi `<Text>` trên mọi slide bắt buộc `fontSize` ≥ **32** — không ngoại lệ cho kicker, nhãn tag, chú thích ảnh hay số trang.
  - Quy đổi nhanh: 24 pt → `fontSize: 32`; 27 pt → `fontSize: 36`; 30 pt → `fontSize: 40`; 36 pt → `fontSize: 48`; 42 pt → `fontSize: 56`.

## 2. Token style dùng lại cho mọi trang (mọi cỡ chữ DSL ≥ 32 tương đương ≥ 24 pt)
- `<Slide style={{ padding: 40, background: '#FFFFFF', color: '#111111', fontFamily: 'Segoe UI, Arial, sans-serif' }}>` (trang bìa `padding: 56`).
- Tiêu đề slide: `fontSize: 40, fontWeight: 700, color: '#111111', lineHeight: 1.15` (30 pt PowerPoint) + gạch chân đen ngắn `<Box style={{ width: 80, height: 4, background: '#000000', marginTop: 8, marginBottom: 18 }} />`.
- **Không dùng kicker nhỏ 13px hay số trang nhỏ 12px** (chúng sẽ ra 9–9,75 pt, vi phạm luật 24 pt). Mặc định bỏ hẳn hai chi tiết trang trí này trên slide; mọi thông tin bối cảnh đưa vào tiêu đề 32–40px hoặc dòng nội dung `fontSize: 32`.
- Cỡ chữ chuẩn theo vai trò (giá trị DSL → pt PowerPoint thực tế):
  - Nhãn tag, chú thích ảnh, dòng thân, gạch đầu dòng: `fontSize: 32` → **24 pt** (mức sàn, không bao giờ thấp hơn).
  - Nội dung chính nhấn mạnh: `fontSize: 36` → **27 pt**.
  - Tiêu đề slide / con số kết quả nhấn: `fontSize: 40` → **30 pt** (tiêu đề trang bìa `fontSize: 56` → **42 pt**).
- Ngân sách chiều cao an toàn với `padding: 40`: `720 - 40*2 = 640px`. Khối tiêu đề 1 dòng (cao ~46px) + gạch chân và margin (4 + 8 + 18 = 30px) ≈ **76px**, còn lại tối đa **~560px** cho phần thân.
- Tốc độ xuống dòng: ở `fontSize: 32` và bề rộng thân ~1160px, một dòng chứa khoảng **55–65 ký tự tiếng Việt**. Hãy giữ mỗi ý chính ≤ ~48 ký tự để không xuống dòng bất ngờ làm tràn khung; nếu nội dung nhiều hơn thì tách slide.

## 3. Mẫu JSX các loại trang (đã tính chiều cao cho fontSize ≥ 32)

### A. Trang bìa monochrom (có 1 hiệu ứng nhẹ, mọi chữ ≥ 32 DSL px)
```jsx
<Slide style={{ padding: 56, background: '#FFFFFF', fontFamily: 'Segoe UI, Arial, sans-serif' }}>
  <Animation animType="fadeIn" startType="afterPrevious" duration={450}>
    <Box style={{ height: 608, justifyContent: 'center', gap: 26 }}>
      <Text style={{ fontSize: 32, fontWeight: 700, color: '#737373', letterSpacing: 2 }}>THUYẾT TRÌNH NHÓM</Text>
      <Box style={{ width: 104, height: 6, background: '#000000' }} />
      <Text style={{ fontSize: 56, fontWeight: 800, color: '#000000', lineHeight: 1.15 }}>Sửa lỗi trải nghiệm tại chỗ A</Text>
      <Text style={{ fontSize: 34, color: '#444444', lineHeight: 1.25 }}>Kiểm chứng bằng bằng chứng trước và sau can thiệp</Text>
      <Box style={{ flexDirection: 'row', gap: 18, marginTop: 12 }}>
        <Box style={{ background: '#000000', padding: 10, paddingLeft: 22, paddingRight: 22 }}>
          <Text style={{ color: '#FFFFFF', fontSize: 32, fontWeight: 700 }}>Nhóm 3</Text>
        </Box>
        <Box style={{ border: '2px solid #000000', padding: 10, paddingLeft: 22, paddingRight: 22 }}>
          <Text style={{ color: '#111111', fontSize: 32, fontWeight: 600 }}>Báo cáo sản phẩm</Text>
        </Box>
      </Box>
    </Box>
  </Animation>
</Slide>
```

### B. Trang liệt kê nội dung chính (6×6 linh hoạt ở cỡ chữ 32 DSL px = 24 pt)
Dùng thẻ nền `#F2F2F2` viền trái đen 5px. Chiều cao tính sẵn: khối tiêu đề ~76px + tối đa **6 dòng** mỗi dòng cao 58px (`padding: 10` trên/dưới + chữ 38px) cách nhau 12px → `6 × 58 + 5 × 12 = 408px`; tổng `76 + 408 = 484px` ≤ 640px, còn dư >150px phòng trường hợp 1–2 dòng dài phải xuống dòng. Nếu vẫn tràn thì tách 2 slide, **không** giảm `fontSize` xuống 28 hay 24:
```jsx
<Slide style={{ padding: 40, background: '#FFFFFF', fontFamily: 'Segoe UI, Arial, sans-serif' }}>
  <Text style={{ fontSize: 40, fontWeight: 700, color: '#111111', lineHeight: 1.15 }}>Ba thay đổi chính của nhóm</Text>
  <Box style={{ width: 80, height: 4, background: '#000000', marginTop: 8, marginBottom: 18 }} />
  <Animation animType="fadeIn" duration={400} startType="afterPrevious">
    <Box style={{ gap: 12 }}>
      <Box style={{ flexDirection: 'row', alignItems: 'center', background: '#F2F2F2', borderLeft: '5px solid #000000', padding: 10, paddingLeft: 16, gap: 16, height: 58 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#737373', width: 44 }}>01</Text>
        <Text style={{ fontSize: 32, color: '#111111', fontWeight: 600, flex: 1 }}>Giảm thao tác từ năm bước xuống hai</Text>
      </Box>
      <Box style={{ flexDirection: 'row', alignItems: 'center', background: '#F2F2F2', borderLeft: '5px solid #000000', padding: 10, paddingLeft: 16, gap: 16, height: 58 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#737373', width: 44 }}>02</Text>
        <Text style={{ fontSize: 32, color: '#111111', fontWeight: 600, flex: 1 }}>Bỏ bước xác nhận thừa tại chỗ A</Text>
      </Box>
      <Box style={{ flexDirection: 'row', alignItems: 'center', background: '#F2F2F2', borderLeft: '5px solid #000000', padding: 10, paddingLeft: 16, gap: 16, height: 58 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#737373', width: 44 }}>03</Text>
        <Text style={{ fontSize: 32, color: '#111111', fontWeight: 600, flex: 1 }}>Kiểm thử lại trên màn hình hẹp</Text>
      </Box>
    </Box>
  </Animation>
</Slide>
```
Khi lồng JSX thật: lặp đủ các khối `<Box>` dòng từ mảng `bullets` trong `deck_plan.json` (tối đa 6 khối cho khung chuẩn này; nếu dòng nào > 48 ký tự thì chỉ nên để 4–5 khối có `height` tự nhiên và kiểm tra bằng `slidep lint`).

### C. Slide bằng chứng `split` (TRƯỚC | SAU + dải KẾT QUẢ)
Bố cục tính sẵn chiều cao với `padding: 40`: tiêu đề + gạch chân (76px) + hàng 2 thẻ bằng chứng (`height: 370`) + margin trên dải kết quả (`marginTop: 16`) + dải kết quả (`height: 116`) = `76 + 370 + 16 + 116 = 578px` ≤ 640px.

Trong mỗi thẻ bằng chứng `height: 370`: hàng nhãn (`height: 54`, một nhãn duy nhất `fontSize: 32` đậm, bỏ nhãn phụ bên phải để không chật) + ảnh (`height: 246`) + chú thích một dòng ngắn (`height: 70`, `fontSize: 32`) = **370px**. Chú thích chỉ nên **≤ ~28 ký tự** (khoảng 4–6 chữ) để nằm 1 dòng ở cỡ 24 pt; phần giải thích dài để vào bản HTML tương tác hoặc phần trình bày miệng.

Khi `mode: "reveal"`, bọc 3 khối chính bằng `<Animation>` (tổng 3 hiệu ứng ≤ 4 cho phép); khi `mode: "split"` thường, bỏ `<Animation>` hoặc chỉ giữ hiệu ứng `fadeIn` cho toàn bộ phần thân:
```jsx
<Slide style={{ padding: 40, background: '#FFFFFF', fontFamily: 'Segoe UI, Arial, sans-serif' }}>
  <Text style={{ fontSize: 38, fontWeight: 700, color: '#111111', lineHeight: 1.15 }}>Nút A từng bị che trên màn hình hẹp</Text>
  <Box style={{ width: 80, height: 4, background: '#000000', marginTop: 8, marginBottom: 18 }} />

  <Box style={{ flexDirection: 'row', gap: 20, height: 370 }}>
    <Animation animType="fadeIn" startType="click" duration={400}>
      <Box style={{ flex: 1, border: '2px dashed #444444', background: '#F2F2F2', height: 370 }}>
        <Box style={{ height: 54, paddingLeft: 14, justifyContent: 'center', borderBottom: '1px solid #D9D9D9' }}>
          <Text style={{ fontSize: 32, fontWeight: 800, color: '#111111' }}>✕ TRƯỚC KHI SỬA</Text>
        </Box>
        <Image src="assets/fix1_before.png" style={{ width: '100%', height: 246, objectFit: 'contain', filter: 'grayscale(100%)' }} />
        <Box style={{ height: 70, paddingLeft: 14, paddingRight: 14, justifyContent: 'center' }}>
          <Text style={{ fontSize: 32, color: '#444444' }}>Vùng A bị che 60% diện tích</Text>
        </Box>
      </Box>
    </Animation>

    <Animation animType="fadeIn" startType="click" duration={400}>
      <Box style={{ flex: 1, border: '3px solid #000000', background: '#FFFFFF', height: 370 }}>
        <Box style={{ height: 54, paddingLeft: 14, justifyContent: 'center', background: '#000000' }}>
          <Text style={{ fontSize: 32, fontWeight: 800, color: '#FFFFFF' }}>✓ SAU KHI SỬA</Text>
        </Box>
        <Image src="assets/fix1_after.png" style={{ width: '100%', height: 246, objectFit: 'contain', filter: 'grayscale(100%)' }} />
        <Box style={{ height: 70, paddingLeft: 14, paddingRight: 14, justifyContent: 'center' }}>
          <Text style={{ fontSize: 32, color: '#111111' }}>Nút A hiện đủ, bấm ngay</Text>
        </Box>
      </Box>
    </Animation>
  </Box>

  <Animation animType="wipe" direction="bottom" startType="click" duration={450}>
    <Box style={{ marginTop: 16, height: 116, border: '2px solid #000000', padding: 12, paddingLeft: 18, flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', background: '#FFFFFF' }}>
      <Box style={{ flex: 1, paddingRight: 16 }}>
        <Text style={{ fontSize: 32, fontWeight: 800, color: '#000000' }}>KẾT QUẢ</Text>
        <Text style={{ fontSize: 32, color: '#111111', lineHeight: 1.15 }}>Bấm 1 chạm, không cần cuộn</Text>
      </Box>
      <Box style={{ background: '#000000', padding: 10, paddingLeft: 20, paddingRight: 20 }}>
        <Text style={{ fontSize: 40, fontWeight: 800, color: '#FFFFFF' }}>62% → 98%</Text>
      </Box>
    </Box>
  </Animation>
</Slide>
```
*(Chỉ thay con số `62% → 98%` trong mẫu bằng số liệu thật của dẫn chứng; nếu chưa có số đo thì thay khối hộp đen bằng cụm chữ kết quả định tính ngắn `fontSize: 32`.)*

### D. Bố cục `zoom` (khi chữ trong vùng A nhỏ trong ảnh chụp)
Mọi nhãn vẫn `fontSize: 32` (24 pt); ảnh zoom cắt từ `fix1_before_zoom.png` / `fix1_after_zoom.png` giúp người xem đọc được chi tiết tại A mà không phải thu nhỏ chữ. Bố cục 2 hàng dọc dưới tiêu đề (~76px) với `padding: 40`:
- Hàng 1 (`height: 195`, `flexDirection: 'row'`, `gap: 16`, `alignItems: 'center'`): nhãn `✕ TRƯỚC` `fontSize: 32` (`width: 185`), ảnh toàn cảnh `fix1_before.png` (`width: 280, height: 185, objectFit: 'contain'`), ảnh zoom `fix1_before_zoom.png` (`flex: 1, height: 185, objectFit: 'contain'`, viền đứt).
- Hàng 2 (`height: 195`, `marginTop: 12`, cấu trúc giống hàng 1): nhãn `✓ SAU` `fontSize: 32` (`width: 185`), ảnh `fix1_after.png` (`width: 280, height: 185`), ảnh zoom `fix1_after_zoom.png` (`flex: 1, height: 185`, viền liền đen 3px).
- Thanh kết quả cuối (`height: 90, marginTop: 12`, chữ `fontSize: 32` và chỉ số `fontSize: 36` đậm). Tổng ≈ `76 + 195 + 12 + 195 + 12 + 90 = 580px` ≤ 640px.

### E. Bố cục `before-after-chain` (3 chặng: Vấn đề → Thay đổi → Kết quả)
`<Box flexDirection="row" gap={16} style={{ height: 510, marginTop: 12 }}>` chứa 3 cột dưới tiêu đề (`fontSize: 36`, một dòng; khối tiêu đề ~72px → tổng `72 + 12 + 510 = 594px` ≤ 640px):
1. Cột 1 (`flex: 1`, nền `#F2F2F2`, viền đứt): nhãn `VẤN ĐỀ A` `fontSize: 32` đậm, tối đa 3 dòng ngắn `fontSize: 32` (mỗi dòng ≤ 18 ký tự vì bề ngang cột chỉ ~380px) + ảnh crop `fix1_before_zoom.png` `height: 170, objectFit: 'contain'`.
2. Cột 2 (`flex: 1`, nền trắng, viền `2px solid #000`): nhãn `CÁCH SỬA` `fontSize: 32` đậm, liệt kê **tối đa 3 thay đổi** mỗi mục `fontSize: 32` ≤ 18 ký tự.
3. Cột 3 (`flex: 1`, nền đen `#000000`, chữ trắng): nhãn `KẾT QUẢ` `fontSize: 32` đậm, con số nổi bật `fontSize: 52, fontWeight: 800` (39 pt) + giải thích tối đa 2 dòng `fontSize: 32` màu `#FFFFFF`.
- Cột đen chỉ dùng 1 chỗ để tạo điểm nhấn duy nhất. **Nếu một cột không chứa vừa các chữ `fontSize: 32` thì chuyển sang `split` hoặc `reveal`, tuyệt đối không giảm `fontSize` xuống 18–28.**

## 4. Schema `deck_plan.json` (đầu vào của `build_interactive_html.py`)

Cấu trúc tổng:
- Cấp gốc: `title` (bắt buộc), `author`, `date`, `target_label` (mặc định `"Chỗ A"` — tên vùng sửa xuất hiện trên nhãn hotspot), `slides` (mảng đối tượng slide).
- Mỗi slide có `type` thuộc một trong bốn giá trị sau (tất cả đều nhận `title` và `notes` tuỳ chọn):

| `type` | Các trường riêng | Tác dụng trên HTML |
|---|---|---|
| `cover` | `kicker`, `subtitle`, `meta` | Trang bìa monochrom. |
| `bullets` | `kicker`, `lead`, `bullets` (mảng chuỗi, mục tiêu ≤6 mục, mỗi mục ~6–10 chữ), `footer_note` | Trang liệt kê ý chính rõ ràng. |
| `evidence` | `claim`, `target_label`, `mode` (`"split"` \| `"zoom"` \| `"reveal"`), `before` `{image?, text?, zoom_image?, caption?, hotspot?: {x,y,w,h}, hotspot_note?}`, `after` (cùng cấu trúc `before`), `result` `{headline?, summary?, metrics?: [{label, before?, after?, value?, note?}]}`, `simulator?` (tuỳ chọn) | Xem song song, kéo so sánh, phóng to, bấm vùng A đọc ghi chú, hiện kết quả dần. |
| `right_wrong` | `context`, `options`: mảng `{label, correct: true/false, outcome_title?, outcome, metrics?: [{label, value}], image?, text_block?}`, `simulator?` (tuỳ chọn) | Bấm chọn phương án để xem hậu quả thật (đúng/sai) của chính phương án đó. |
| `simulator` | `simulator` (bắt buộc — xem dưới) | Slide mô phỏng tham số độc lập. |

- **`hotspot`:** tọa độ phần trăm trên ảnh `{x, y, w, h}` (0–100), lấy từ `hotspot_percent` của `prep_evidence_image.py`. HTML dùng nó đặt khung bấm được đúng lên chỗ A; chỉ có tác dụng khi cùng khối có `image`.
- **`simulator` schema:**
  - `title`: tên khung mô phỏng.
  - `controls`: mảng `{id, label, type: "toggle" | "select", options: [{value, label}]}` (nếu số lựa chọn ≤ 3 thì script tự vẽ nút bấm chuyển đổi kiểu segment, nhiều hơn vẽ dropdown).
  - `rules`: mảng các luật `{when: {"<control_id>": "<value>"}, state, outcome, correct?: true/false, metric?, metrics?, image?, text_block?}` — script duyệt theo thứ tự và chọn **luật đầu tiên** mà mọi cặp giá trị trong `when` khớp trạng thái hiện tại.
  - `default`: `{state, outcome, ...}` — dùng khi không luật nào khớp.

Mẫu đầy đủ chạy ngay (không cần ảnh ngoài vì dùng `text` mô tả/code, đồng thời minh họa đủ 4 loại trang và `simulator`) nằm tại `assets/deck_plan.example.json` trong skill.
