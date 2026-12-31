# `trang-trong` — Collage trang trọng nhiều lớp (đỏ – vàng – lụa – bồ câu)

Phân tích một thiết kế Canva thật của người dùng: **"Đỏ Vàng Trang Trọng Việt Nam Hoà Bình Hình Nền Máy Tính"** — 1 trang 16:9, link `canva.com/design/DAHfRru86ZI` (bản xem trước 1024×576). Mục đích: tách thành công thức để dựng lại với chủ đề, ảnh, màu khác.

## 1. Giải mã bố cục: 6 lớp chồng nhau

| Lớp (dưới → trên) | Thành phần | Vị trí / kích thước | Vai trò |
|---|---|---|---|
| 1. Nền | Gradient đỏ sẫm phủ toàn trang | Toàn khung | Đặt "nhiệt" và độ sâu, không để nền phẳng |
| 2. Rèm sọc | 2 dải sọc dọc mảnh ở mép trái và mép phải | Rộng ~7% bề ngang mỗi bên, chạy hết chiều cao | Khung đóng hai bên, ép mắt vào giữa |
| 3. Tia sáng | Chùm tia quạt từ tâm phía trên | Toả khắp nửa trên, mờ | Ánh sáng "toả" từ sau biểu tượng, tạo không khí |
| 4. Đĩa nền | Hình tròn lớn sẫm hơn nền | Đường kính ~60% chiều cao, lệch lên trên | Làm "bệ" cho chữ và biểu tượng, tách chúng khỏi nền |
| 5. Chữ | Một cụm chữ in hoa cực lớn, đậm, hẹp | Chiếm ~65% bề ngang, giữa theo trục dọc | Nội dung chính — nhưng đóng vai trò **phông nền** cho lớp trên |
| 6. Biểu tượng giữa | Ngôi sao vàng đặt **đè lên giữa chữ** | Tâm trùng trục giữa, cao ~45% chiều cao | Điểm nhìn đầu tiên, che chữ có chủ đích tạo chiều sâu |
| 7. Tiền cảnh | 2 con bồ câu trắng (góc dưới-trái, trên-phải) + 2 dải lụa (góc trên-trái, dưới-phải) + vạt lụa đỏ góc dưới-trái | 4 góc, không chạm tâm | Vật thể mềm, sáng, bay lơ lửng phía trước — làm sống động và "đỡ" bố cục |

## 2. Bảng màu lấy mẫu từ ảnh

| Vai trò | Hex | Tỷ lệ ước lượng |
|---|---|---|
| Nền đỏ sẫm (chuyển sắc) | `#7f0601` → `#8a0c03` → `#bc1e12` | ~55% |
| Đỏ tươi / đỏ son (rèm, vải) | `#d92f22`, `#c21d1a`, `#e8402f` | ~15% |
| Vàng kim (sao, tia sáng) | `#e9c46a`, `#f6b13f`, `#fbd48a` | ~12% |
| Cam đào (chữ, gradient) | `#e85443` → `#ef8b55` → `#f2a05e` | ~8% |
| Trắng kem (bồ câu, lụa) | `#fff7f2`, `#fbefe5`, `#ffe2d0` | ~8% |
| Hồng phấn (lụa góc phải) | `#f7b7c9`, `#e49c77` | ~2% |

**Ba vai trò màu, không hơn:** nền đỏ sẫm (60%) – vàng kim (25%) – trắng kem (15%), thêm đúng một màu "hồng phấn" làm điểm nhấn nhỏ. Không có màu lạnh.

## 3. Vì sao nhìn đẹp (5 lý do để giữ khi đổi chủ đề)

1. **Đối xứng trục giữa**: chữ, sao, đĩa nền cùng nằm trên trục dọc giữa → cảm giác trang trọng, lễ nghi.
2. **Bốn góc đều có chủ, tâm để trống cho điểm nhìn**: bồ câu ở góc dưới-trái và trên-phải, lụa ở góc trên-trái và dưới-phải → mắt quét vòng quanh rồi dừng ở giữa.
3. **Chồng lớp có chủ đích**: sao đè chữ, chữ đè đĩa nền, lụa đè cả hai → chiều sâu mà không cần ảnh phức tạp.
4. **Tương phản vật liệu**: nền nhám tối – sao lấp lánh hạt – lụa mềm mờ – bồ câu trắng mềm → mỗi lớp có "chất" khác nhau nên không bị phẳng.
5. **Tiết chế tài nguyên**: chỉ 7 loại thành phần, mỗi loại 1–2 bản (2 bồ câu, 2 dải lụa, 2 dải sọc), không có chi tiết trang trí vô nghĩa.

## 4. Công thức tái dùng — bảng "ô cần thay"

Giữ nguyên **cấu trúc 7 lớp + đối xứng trục giữa + 3 vai trò màu**; chỉ thay nội dung từng ô:

| Ô (slot) | Ví dụ gốc | Thay bằng khi đổi chủ đề |
|---|---|---|
| Chữ khổng lồ | `VIỆT NAM` (2 từ, in hoa) | Tên chủ đề 1–3 từ, in hoa, dài ≤ 12 ký tự để không bị sao che hết |
| Biểu tượng giữa | Ngôi sao vàng 5 cánh | Logo, ngôi sao, bông hoa, lá, mũ tốt nghiệp, bánh răng, chip… 1 hình khối đặc, đối xứng |
| Vật thể bay (2 góc đối diện) | Bồ câu trắng | Chim, cánh bướm, lá bay, bóng bay, máy bay giấy, đám mây, drone… |
| Vật thể mềm (2 góc còn lại) | Dải lụa trắng-hồng, vạt lụa đỏ | Sóng nước, khói, dải màu, cành lá, mạng lưới sợi, dải ánh sáng |
| Khung mép | Sọc dọc đỏ | Sọc, lưới mắt cáo, hạt, mạch điện, thân tre, cột — chỉ ở hai mép |
| Nền | Gradient đỏ sẫm | Gradient một họ màu tối (xanh rêu, xanh than, tím, nâu) |
| Màu nhấn | Vàng kim | Vàng, bạc, đồng, neon cyan, hồng san hô… **một** màu nhấn duy nhất |
| Ánh sáng | Tia quạt vàng | Tia sáng, vầng sáng tròn, chùm tia mảnh, hạt lấm tấm |

**Ba ví dụ đổi chủ đề:**

- **Môi trường – "RỪNG XANH"**: nền gradient xanh rêu `#0f3d2e` → `#082a20`; nhấn lá non `#c9e265`; biểu tượng giữa là chiếc lá lớn; bướm ở hai góc; lụa thay bằng dải sương/sóng xanh nhạt; khung mép là thân tre sọc.
- **Công nghệ – "AI 2026"**: nền than `#10131a`; nhấn cyan `#4de1ff`; biểu tượng giữa là chip vuông; drone ở hai góc; dải sáng neon thay lụa; khung mép là vạch mạch in.
- **Giáo dục – "KHAI GIẢNG"**: nền xanh đại học `#12275a`; nhấn vàng `#f6c453`; biểu tượng giữa là mũ tốt nghiệp; bóng bay hai góc; lụa trắng thay bằng dải giấy; khung mép sọc kẻ ô ly.

## 5. Dùng trong bộ slide thuyết trình

- Chỉ dùng cho **trang bìa** hoặc **trang chuyển mục** — không dùng cho trang nội dung (chữ bị che, không đọc được chi tiết).
- Giữ tỷ lệ: chữ chiếm 50–65% bề ngang; biểu tượng giữa cao 40–50% chiều cao trang; bốn góc có vật thể nhưng không chạm tâm.
- Không thêm: số trang, logo nhỏ, dòng phụ đề, bullet — sẽ phá vỡ "một thông điệp duy nhất".
- Nếu trang cần thêm tên người/năm: đặt thành một dòng nhỏ dưới chữ lớn (vẫn ≥ 32 DSL), màu kem, không đè lên sao.

## 6. Bản dựng lại bằng slidep (đã chạy thử, `page append` ok, chữ 127,5 pt)

Bản này "phẳng hoá" texture (không có nhũ sao, lụa 3D, bồ câu render) nhưng giữ nguyên 7 lớp, tỷ lệ và màu. Muốn giống ảnh gốc thì dùng ảnh PNG thật của thiết kế làm nền.

```jsx
<Slide style={{ padding: 0, background: 'linear-gradient(180deg, #9c1109 0%, #7f0601 55%, #5c0400 100%)', position: 'relative', fontFamily: 'Arial' }}>
  <Box style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}>
    <svg width={1280} height={720} viewBox='0 0 1280 720'>
      <polygon points='640,300 1397,234 1397,366' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 1365,529 1314,651' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 1222,789 1129,882' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 991,974 869,1025' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 706,1057 574,1057' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 411,1025 289,974' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 151,882 58,789' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 -34,651 -85,529' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 -117,366 -117,234' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 -85,71 -34,-51' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 58,-189 151,-282' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 289,-374 411,-425' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 574,-457 706,-457' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 869,-425 991,-374' fill='#f6b13f' opacity={0.1} />
      <polygon points='640,300 1129,-282 1222,-189' fill='#f6b13f' opacity={0.2} />
      <polygon points='640,300 1314,-51 1365,71' fill='#f6b13f' opacity={0.1} />
    </svg>
  </Box>
  <Box style={{ position: 'absolute', left: 330, top: 40, width: 620, height: 620, borderRadius: 310, background: 'linear-gradient(180deg, #b3180e 0%, #7a0501 70%, #5e0300 100%)' }} />
  <Box style={{ position: 'absolute', left: 0, top: 0, width: 1280, height: 720 }}>
    <svg width={1280} height={720} viewBox='0 0 1280 720'>
      <rect x='6' y='0' width='11' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='23' y='0' width='7' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='36' y='0' width='6' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='48' y='0' width='11' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='65' y='0' width='7' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='78' y='0' width='6' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1190' y='0' width='5' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1201' y='0' width='9' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1216' y='0' width='10' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1232' y='0' width='5' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1243' y='0' width='9' height='720' fill='#ffffff' opacity='0.12' />
      <rect x='1258' y='0' width='10' height='720' fill='#ffffff' opacity='0.12' />
      <path d='M0,70 C240,10 460,90 700,40 L700,150 C460,200 240,120 0,180 Z' fill='#ffe2d0' opacity={0.30} />
      <path d='M1180,720 C1240,600 1280,540 1280,540 L1280,720 Z' fill='#f7b7c9' opacity={0.35} />
      <path d='M0,560 C180,540 320,610 400,720 L0,720 Z' fill='#c21d1a' opacity={0.95} />
    </svg>
  </Box>
  <Box style={{ position: 'absolute', left: 0, top: 205, width: 1280, justifyContent: 'center', alignItems: 'center' }}>
    <Text style={{ fontSize: 170, fontWeight: 900, letterSpacing: 4, color: '#f2a05e', lineHeight: 1 }}>VIỆT NAM</Text>
  </Box>
  <Box style={{ position: 'absolute', left: 540, top: 140, width: 200, height: 400, justifyContent: 'center', alignItems: 'center' }}>
    <svg width={200} height={400} viewBox='0 0 200 400'>
      <polygon points='100,10 123,140 195,140 137,182 159,312 100,240 41,312 63,182 5,140 77,140' fill='#e9c46a' />
    </svg>
  </Box>
  <Box style={{ position: 'absolute', left: 70, top: 430 }}>
    <FAIcon name='dove' style={{ fill: '#fff7f2', width: 170, height: 170 }} />
  </Box>
  <Box style={{ position: 'absolute', left: 1010, top: 60 }}>
    <FAIcon name='dove' style={{ fill: '#fff7f2', width: 170, height: 170 }} />
  </Box>
</Slide>
```

## 7. Lưu ý khi dùng lại

- **Giữ tỷ lệ, đổi nội dung**: 7 lớp, 4 góc, 1 màu nhấn, 1 chữ khổng lồ, 1 biểu tượng giữa. Đổi quá 2 trong số này là mất "chất" trang trọng.
- **Không đổi sang nền sáng** nếu vẫn muốn vẻ trang trọng: nền tối + chữ sáng là gốc của cảm giác lễ nghi.
- **Chữ phải bị che một phần**: che hết thì mất chiều sâu; che quá nhiều thì không đọc được — che khoảng 15–25% bề rộng chữ.
- **Tài nguyên ảnh**: nếu thay bằng ảnh chụp thật (chim, hoa, sản phẩm), dùng ảnh nền trong suốt PNG, cùng hướng bay/đối xứng, đặt đúng 4 góc.
