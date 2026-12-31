# Bố cục slide Canva (canvas 1280×720)

Mọi toạ độ tính cho canvas 1280×720. Quy ước: `padding` của `<Slide>` là vùng an toàn (48–64px, bìa có thể 0 nếu dùng panel tràn viền bên trong); tổng chiều cao nội dung ≤ `720 − 2×padding`. Không dùng `display: grid`, không `calc()`.

Các mẫu dưới đây đã chạy thử với `slidep page append` / `lint` — thay màu theo bảng palette của style đang dùng. Mọi mẫu đã kèm `eaFontFamily` cùng tên với `fontFamily`: **giữ nguyên cặp này** khi sửa, nếu không chữ Việt hai dấu (của, đề, hội…) sẽ bị slidep chặn (xem `quy-tac-ky-thuat.md` mục 3).

## 1. `cover-split` — Bìa hai mảng (60/40)

Dùng cho hầu hết báo cáo. Panel trái chứa chữ, panel phải là mảng màu đặc + một con số hoặc nhãn.

```jsx
<Slide style={{ padding: 0, background: '#f8f3e5', fontFamily: 'Arial', eaFontFamily: 'Arial' }}>
  <Box style={{ flexDirection: 'row', flex: 1 }}>
    <Box style={{ flex: 1.55, padding: 64, justifyContent: 'center', gap: 22 }}>
      <Text style={{ fontSize: 32, fontWeight: 700, color: '#122347', letterSpacing: 2 }}>BÁO CÁO NHÓM 3</Text>
      <Text style={{ fontSize: 84, fontWeight: 800, color: '#122347', lineHeight: 1.05 }}>Rác nhựa không nằm ở đâu ta tưởng</Text>
      <Text style={{ fontSize: 36, color: '#3f4b63', lineHeight: 1.3 }}>Điều gì giữ chân bao bì nhựa</Text>
    </Box>
    <Box style={{ flex: 1, background: '#122347', justifyContent: 'center', alignItems: 'center', gap: 6 }}>
      <Text style={{ fontSize: 140, fontWeight: 800, color: '#f4a720', lineHeight: 1 }}>03</Text>
      <Text style={{ fontSize: 32, color: '#e8eef7' }}>phường · 2024</Text>
    </Box>
  </Box>
</Slide>
```

## 2. `cover-color` — Bìa nền màu toàn trang

Nền là màu nhấn đậm, tiêu đề trắng/kem căn giữa, một hình tròn lớn trang trí (nằm trọn trong canvas để không bị cảnh báo tràn).

```jsx
<Slide style={{ padding: 64, background: '#0d2a4f', fontFamily: 'Arial', eaFontFamily: 'Arial', justifyContent: 'center', gap: 24, position: 'relative' }}>
  <Box style={{ position: 'absolute', right: 70, top: 70, width: 220, height: 220, borderRadius: 110, background: '#fbd149' }} />
  <Text style={{ fontSize: 34, fontWeight: 700, color: '#a6c0d3', letterSpacing: 2 }}>LUẬN VĂN · 2026</Text>
  <Text style={{ fontSize: 92, fontWeight: 800, color: '#fef8e5', lineHeight: 1.05, width: 760 }}>Vì sao bao bì nhựa rẻ hơn chi phí thu gom</Text>
  <Text style={{ fontSize: 36, color: '#c9d6e6' }}>Nguyễn Văn A · Lớp KTPT</Text>
</Slide>
```

## 3. `section` — Trang chuyển mục

Số thứ tự khổng lồ (200–240) trên mảng màu bên trái, tên mục bên phải.

```jsx
<Slide style={{ padding: 0, background: '#fdfcfb', fontFamily: 'Arial', eaFontFamily: 'Arial' }}>
  <Box style={{ flexDirection: 'row', flex: 1, alignItems: 'center' }}>
    <Box style={{ width: 420, height: 720, background: '#a12c12', justifyContent: 'center', alignItems: 'center' }}>
      <Text style={{ fontSize: 220, fontWeight: 800, color: '#f5be57', lineHeight: 1 }}>02</Text>
    </Box>
    <Box style={{ flex: 1, padding: 56, gap: 18 }}>
      <Text style={{ fontSize: 32, fontWeight: 700, color: '#7b714a', letterSpacing: 2 }}>PHẦN HAI</Text>
      <Text style={{ fontSize: 60, fontWeight: 800, color: '#3f382f', lineHeight: 1.1 }}>Ai trả tiền cho việc thu gom</Text>
    </Box>
  </Box>
</Slide>
```

## 4. `agenda` — Mục lục dạng thẻ

3–4 thẻ đứng cạnh nhau, mỗi thẻ số lớn + tiêu đề ngắn + một dòng giải thích. Chiều cao thẻ 420–440.

```jsx
<Slide style={{ padding: 56, background: '#fdfcfb', fontFamily: 'Arial', eaFontFamily: 'Arial', gap: 28 }}>
  <Text style={{ fontSize: 48, fontWeight: 800, color: '#3f382f' }}>Hôm nay nói bốn chuyện</Text>
  <Box style={{ flexDirection: 'row', gap: 18, height: 420 }}>
    <Box style={{ flex: 1, background: '#a12c12', borderRadius: 28, padding: 26, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 80, fontWeight: 800, color: '#f5be57', lineHeight: 1 }}>01</Text>
      <Text style={{ fontSize: 34, fontWeight: 700, color: '#fdfcfb', lineHeight: 1.2 }}>Rác nhựa đi đâu</Text>
    </Box>
    <Box style={{ flex: 1, background: '#f5be57', borderRadius: 28, padding: 26, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 80, fontWeight: 800, color: '#3f382f', lineHeight: 1 }}>02</Text>
      <Text style={{ fontSize: 34, fontWeight: 700, color: '#3f382f', lineHeight: 1.2 }}>Ai trả tiền thu gom</Text>
    </Box>
    <Box style={{ flex: 1, background: '#3e57a1', borderRadius: 28, padding: 26, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 80, fontWeight: 800, color: '#fdfcfb', lineHeight: 1 }}>03</Text>
      <Text style={{ fontSize: 34, fontWeight: 700, color: '#fdfcfb', lineHeight: 1.2 }}>Vì sao tái chế khó</Text>
    </Box>
  </Box>
</Slide>
```

## 5. `bento` — Lưới ô không đều

Một ô lớn (55–60% bề ngang) + cột phải chia 2–3 ô. Mỗi ô: nhãn nhỏ + câu chính + câu giải thích. Đã kiểm: `padding 48`, tiêu đề 44 + hàng ô cao 500 → tổng 590 ≤ 624.

```jsx
<Slide style={{ padding: 48, background: '#fdfcfb', fontFamily: 'Arial', eaFontFamily: 'Arial' }}>
  <Text style={{ fontSize: 44, fontWeight: 800, color: '#a12c12', marginBottom: 20 }}>Bốn chỗ rác nhựa hay bị bỏ sót</Text>
  <Box style={{ flexDirection: 'row', gap: 18, height: 500 }}>
    <Box style={{ flex: 1.4, background: '#a12c12', borderRadius: 28, padding: 28, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 32, fontWeight: 700, color: '#f5be57' }}>01 · Túi ni lông mỏng</Text>
      <Text style={{ fontSize: 54, fontWeight: 800, color: '#fdfcfb', lineHeight: 1.1 }}>Khó tái chế vì quá rẻ</Text>
      <Text style={{ fontSize: 32, color: '#f3d9c8', lineHeight: 1.3 }}>Giá thành thấp hơn chi phí thu gom</Text>
    </Box>
    <Box style={{ flex: 1, gap: 18 }}>
      <Box style={{ flex: 1, background: '#f5be57', borderRadius: 28, padding: 24, justifyContent: 'center', gap: 8 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#3f382f' }}>02 · Cốc nhựa dùng một lần</Text>
        <Text style={{ fontSize: 32, color: '#5a4a1e' }}>Dính cặn, khó làm sạch</Text>
      </Box>
      <Box style={{ flex: 1, background: '#3e57a1', borderRadius: 28, padding: 24, justifyContent: 'center', gap: 8 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#fdfcfb' }}>03 · Nhãn mác</Text>
        <Text style={{ fontSize: 32, color: '#c9d3f0' }}>Bị bóc khỏi chai trước khi tái chế</Text>
      </Box>
      <Box style={{ flex: 1, background: '#e9e6dd', borderRadius: 28, padding: 24, justifyContent: 'center', gap: 8 }}>
        <Text style={{ fontSize: 32, fontWeight: 700, color: '#3f382f' }}>04 · Vỏ hộp xốp</Text>
        <Text style={{ fontSize: 32, color: '#5c5548' }}>Chiếm chỗ trong thùng</Text>
      </Box>
    </Box>
  </Box>
</Slide>
```

## 6. `big-number` — Thẻ số liệu

1–3 con số lớn (96–140) kèm một dòng giải thích. Mỗi số một thẻ hoặc cả hàng trên nền đậm.

```jsx
<Slide style={{ padding: 56, background: '#0d2a4f', fontFamily: 'Arial', eaFontFamily: 'Arial' }}>
  <Text style={{ fontSize: 32, fontWeight: 700, color: '#fbd149', letterSpacing: 2 }}>CON SỐ ĐÁNG CHÚ Ý</Text>
  <Box style={{ flexDirection: 'row', gap: 40, alignItems: 'center', flex: 1 }}>
    <Box style={{ flex: 1, gap: 12 }}>
      <Text style={{ fontSize: 120, fontWeight: 800, color: '#fbd149', lineHeight: 1 }}>73%</Text>
      <Text style={{ fontSize: 34, color: '#e7eef7', lineHeight: 1.3 }}>bao bì nhựa không được thu gom đúng cách</Text>
    </Box>
    <Box style={{ width: 2, height: 300, background: '#a6c0d3' }} />
    <Box style={{ flex: 1, gap: 12 }}>
      <Text style={{ fontSize: 32, color: '#a6c0d3' }}>Nguồn</Text>
      <Text style={{ fontSize: 32, color: '#f2f6fb', lineHeight: 1.35 }}>Khảo sát 3 phường, 2024</Text>
    </Box>
  </Box>
</Slide>
```

## 7. `split` — Hai cột nội dung (55/45)

Một bên là ảnh/biểu đồ (khung bo góc), bên kia là tiêu đề + 2–3 ý ngắn. Dùng cho "giải thích kèm sơ đồ".

```jsx
<Slide style={{ padding: 48, background: '#f7f7f7', fontFamily: 'Arial', eaFontFamily: 'Arial', gap: 18 }}>
  <Text style={{ fontSize: 44, fontWeight: 800, color: '#332d35' }}>Chai PET đi qua bốn chặng</Text>
  <Box style={{ flexDirection: 'row', gap: 22, height: 500 }}>
    <Box style={{ flex: 1.2, background: '#222069', borderRadius: 16, justifyContent: 'center', alignItems: 'center' }}>
      <Text style={{ fontSize: 36, color: '#c9c9e8' }}>[Ảnh / sơ đồ thật]</Text>
    </Box>
    <Box style={{ flex: 1, justifyContent: 'center', gap: 16 }}>
      <Text style={{ fontSize: 32, color: '#332d35', lineHeight: 1.35 }}>1. Thu gom: 6/10 chai vào thùng</Text>
      <Text style={{ fontSize: 32, color: '#332d35', lineHeight: 1.35 }}>2. Phân loại: 4/10 chai tách được</Text>
      <Text style={{ fontSize: 32, color: '#332d35', lineHeight: 1.35 }}>3. Rửa: 2/10 chai sạch nhãn</Text>
    </Box>
  </Box>
</Slide>
```

## 8. `timeline` — Bốn bước ngang

Bốn thẻ bước, số trong badge tròn, nối bằng dải màu mảnh phía trên.

```jsx
<Slide style={{ padding: 48, background: '#fdfcfb', fontFamily: 'Arial', eaFontFamily: 'Arial', gap: 24 }}>
  <Text style={{ fontSize: 44, fontWeight: 800, color: '#3f382f' }}>Bốn bước một chai đi vào bãi rác</Text>
  <Box style={{ flexDirection: 'row', gap: 14, height: 430 }}>
    <Box style={{ flex: 1, background: '#a12c12', borderRadius: 24, padding: 22, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 60, fontWeight: 800, color: '#f5be57' }}>1</Text>
      <Text style={{ fontSize: 32, color: '#fdfcfb', lineHeight: 1.3 }}>Mua và dùng trong 12 phút</Text>
    </Box>
    <Box style={{ flex: 1, background: '#f5be57', borderRadius: 24, padding: 22, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 60, fontWeight: 800, color: '#3f382f' }}>2</Text>
      <Text style={{ fontSize: 32, color: '#3f382f', lineHeight: 1.3 }}>Vứt chung với rác hữu cơ</Text>
    </Box>
    <Box style={{ flex: 1, background: '#3e57a1', borderRadius: 24, padding: 22, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 60, fontWeight: 800, color: '#fdfcfb' }}>3</Text>
      <Text style={{ fontSize: 32, color: '#fdfcfb', lineHeight: 1.3 }}>Xe chở đến bãi chôn lấp</Text>
    </Box>
    <Box style={{ flex: 1, background: '#e9e6dd', borderRadius: 24, padding: 22, justifyContent: 'space-between' }}>
      <Text style={{ fontSize: 60, fontWeight: 800, color: '#3f382f' }}>4</Text>
      <Text style={{ fontSize: 32, color: '#3f382f', lineHeight: 1.3 }}>Nằm lại 400 năm</Text>
    </Box>
  </Box>
</Slide>
```

## 9. `quote` — Trích dẫn lớn

Chữ serif lớn, thanh màu dọc bên trái, tên người nói ở dưới.

```jsx
<Slide style={{ padding: 72, background: '#f5e7d5', fontFamily: 'Arial', eaFontFamily: 'Arial', justifyContent: 'center', gap: 26 }}>
  <Box style={{ flexDirection: 'row', gap: 28 }}>
    <Box style={{ width: 10, background: '#972e29' }} />
    <Text style={{ fontSize: 60, fontFamily: 'Times New Roman', eaFontFamily: 'Times New Roman', fontWeight: 700, color: '#3f382f', lineHeight: 1.2, flex: 1 }}>“Giá rẻ không phải lý do duy nhất, nhưng nó là lý do khó cãi nhất.”</Text>
  </Box>
  <Text style={{ fontSize: 32, color: '#776f66' }}>Trưởng nhóm khảo sát, 2024</Text>
</Slide>
```

## 10. `quiz` — Câu hỏi kiểm tra

Một câu hỏi lớn + 4 ô đáp án 2×2. Đáp án đúng đổi nền màu nhấn, đáp án sai để nền nhạt.

```jsx
<Slide style={{ padding: 48, background: '#f9fafb', fontFamily: 'Arial', eaFontFamily: 'Arial', gap: 22 }}>
  <Text style={{ fontSize: 46, fontWeight: 800, color: '#1e3a5c', lineHeight: 1.2 }}>Chai nhựa bị bóc nhãn trước khi tái chế vì lý do gì?</Text>
  <Box style={{ flexDirection: 'row', gap: 16, flex: 1 }}>
    <Box style={{ flex: 1, gap: 16 }}>
      <Box style={{ flex: 1, background: '#e3ecf5', borderRadius: 22, padding: 24, justifyContent: 'center' }}>
        <Text style={{ fontSize: 34, fontWeight: 700, color: '#1e5c92' }}>A. Nhãn in chữ khó đọc</Text>
      </Box>
      <Box style={{ flex: 1, background: '#e3ecf5', borderRadius: 22, padding: 24, justifyContent: 'center' }}>
        <Text style={{ fontSize: 34, fontWeight: 700, color: '#1e5c92' }}>B. Nhãn làm nhựa kém tinh khiết</Text>
      </Box>
    </Box>
    <Box style={{ flex: 1, gap: 16 }}>
      <Box style={{ flex: 1, background: '#e3ecf5', borderRadius: 22, padding: 24, justifyContent: 'center' }}>
        <Text style={{ fontSize: 34, fontWeight: 700, color: '#1e5c92' }}>C. Nhãn đắt tiền</Text>
      </Box>
      <Box style={{ flex: 1, background: '#1e5c92', borderRadius: 22, padding: 24, justifyContent: 'center' }}>
        <Text style={{ fontSize: 34, fontWeight: 700, color: '#f9fafb' }}>D. Nhãn chiếm chỗ trong thùng</Text>
      </Box>
    </Box>
  </Box>
</Slide>
```

## 11. `compare` — Hai cột đối chiếu

Hai thẻ đối lập + nhãn "VS" ở giữa; mỗi thẻ 3 dòng ngắn.

```jsx
<Slide style={{ padding: 48, background: '#fdfcfb', fontFamily: 'Arial', eaFontFamily: 'Arial', gap: 20 }}>
  <Text style={{ fontSize: 44, fontWeight: 800, color: '#3f382f' }}>Tái chế cơ học và tái chế hoá học</Text>
  <Box style={{ flexDirection: 'row', gap: 16, height: 480, alignItems: 'center' }}>
    <Box style={{ flex: 1, background: '#e9e6dd', borderRadius: 26, padding: 28, height: 460, gap: 14 }}>
      <Text style={{ fontSize: 36, fontWeight: 800, color: '#3f382f' }}>Cơ học</Text>
      <Text style={{ fontSize: 32, color: '#3f382f', lineHeight: 1.35 }}>Rửa, nghiền, ép hạt</Text>
      <Text style={{ fontSize: 32, color: '#3f382f', lineHeight: 1.35 }}>Rẻ, nhưng nhựa giảm chất</Text>
    </Box>
    <Box style={{ width: 80, height: 80, borderRadius: 40, background: '#a12c12', justifyContent: 'center', alignItems: 'center' }}>
      <Text style={{ fontSize: 34, fontWeight: 800, color: '#fdfcfb' }}>VS</Text>
    </Box>
    <Box style={{ flex: 1, background: '#a12c12', borderRadius: 26, padding: 28, height: 460, gap: 14 }}>
      <Text style={{ fontSize: 36, fontWeight: 800, color: '#fdfcfb' }}>Hoá học</Text>
      <Text style={{ fontSize: 32, color: '#f3d9c8', lineHeight: 1.35 }}>Phá mạch polymer</Text>
      <Text style={{ fontSize: 32, color: '#f3d9c8', lineHeight: 1.35 }}>Đắt, nhưng nhựa sạch</Text>
    </Box>
  </Box>
</Slide>
```

## 12. `closing` — Trang khép

Một câu chốt lớn + một dòng hành động hoặc câu hỏi. Không dùng "Cảm ơn" đơn thuần; không nhồi lời chúc.

```jsx
<Slide style={{ padding: 72, background: '#f8f3e5', fontFamily: 'Arial', eaFontFamily: 'Arial', justifyContent: 'center', gap: 24 }}>
  <Text style={{ fontSize: 68, fontWeight: 800, color: '#122347', lineHeight: 1.15 }}>Muốn giảm rác nhựa, sửa khâu rẻ nhất trước</Text>
  <Box style={{ width: 120, height: 8, background: '#f4a720' }} />
  <Text style={{ fontSize: 34, color: '#3f4b63' }}>Câu hỏi cho nhóm phản biện: ai trả tiền cho khâu thu gom?</Text>
</Slide>
```

## Ghi chú dùng chung

- Không nhồi quá 3 ý một slide; ý dài thì tách slide mới cùng phong cách.
- Ảnh thật luôn đặt trong `<Image src="assets/xxx.png" style={{ width: '100%', height: 420, objectFit: 'contain' }} />`; file phải nằm trong `assets/` trước khi append.
- Hiệu ứng chỉ dùng cho nội dung hiện dần: tối đa 4 hiệu ứng/slide, `animType` `fadeIn` hoặc `wipe`, `duration` 300–600ms, không đặt lên trang trí, logo hay số trang.
