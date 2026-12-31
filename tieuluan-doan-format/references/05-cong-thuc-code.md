# Công thức dựng tài liệu (tencent-docx)

Chạy bằng heredoc, không viết file `.py` rồi gọi python trực tiếp:

```bash
"$TENCENT_DOCX_PYTHON" - <<'EOF'
from tencent_docx import Document
...
EOF
```

`Document("đường/dẫn.docx")` sửa trực tiếp file đang mở trong khung xem trước;
`Document()` tạo mới và phải `doc.save("đường/dẫn.docx")` mới có file.

## 1. Khổ giấy và lề

```python
from tencent_docx.shared import Cm
s = doc.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2.54)
s.header_distance = s.footer_distance = Cm(1.25)
```

## 2. Thân bài

Trong `template.docx`, style `Normal` đã đặt Times New Roman 13 pt; khi tạo file mới từ
`Document()` rỗng hoặc khi ghi đè bằng run trực tiếp thì đặt đủ bộ trên từng đoạn:

```python
from tencent_docx.shared import Cm, Pt
from tencent_docx.enum.text import WD_ALIGN_PARAGRAPH

def than_bai(doc, text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.first_line_indent = Cm(1)
    pf.space_before, pf.space_after = Pt(0), Pt(6)
    pf.line_spacing = 1.3
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Times New Roman"
        r.font.size = Pt(13)
    return p
```

## 3. Tiêu đề

Dùng style có sẵn để giữ đánh số tự động `CHƯƠNG n.` / `n.m.`. Thang cỡ chữ bắt buộc:
`Heading 1` = **20 pt**, `Heading 2` = **18 pt**, `Heading 3` = **16 pt**, màu đen `000000`.

Trong `assets/template.docx`, kích thước style và nhãn số tự động (`numbering`) đã được
chỉnh sẵn đúng 20 / 18 / 16 pt nên chỉ cần gán đúng style:

```python
h1 = doc.add_paragraph("TỔNG QUAN ĐỀ TÀI", style="Heading 1")
h1.paragraph_format.page_break_before = True
doc.add_paragraph("Tên đề tài", style="Heading 2")          # 18 pt theo style
doc.add_paragraph("Phạm vi nghiên cứu", style="Heading 3")  # 16 pt theo style
```

Nếu dựng file từ `Document()` trắng hoặc đặt lại một file có style sai, đặt lại style
và gán kích thước rõ ràng cho run để tránh run kế thừa cỡ chữ cũ:

```python
from tencent_docx.shared import Pt, RGBColor

for name, size in (("Normal", 13), ("Heading 1", 20), ("Heading 2", 18), ("Heading 3", 16)):
    st = doc.styles[name]
    st.font.name = st.font.east_asia_name = "Times New Roman"
    st.font.size = Pt(size)
    if name.startswith("Heading"):
        st.font.bold = True
        st.font.color.rgb = RGBColor(0, 0, 0)

for p in doc.paragraphs:
    if p.style and p.style.name in ("Heading 1", "Heading 2", "Heading 3"):
        size = {"Heading 1": 20, "Heading 2": 18, "Heading 3": 16}[p.style.name]
        for r in p.runs:
            r.font.name = r.font.east_asia_name = "Times New Roman"
            r.font.size = Pt(size)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
```

Lưu ý: nhãn số tự động (`CHƯƠNG 1.`, `1.1.`) nằm trong `numbering.xml`, không đổi được bằng
`run.font.size`. Dựng từ `assets/template.docx` để nhãn số cùng cỡ 20 / 18 / 16 pt với chữ tiêu đề.

Không gõ tay "CHƯƠNG 1." vào nội dung — số sẽ nhân đôi.

## 4. Bìa

```python
from tencent_docx.shared import Cm, Pt
from tencent_docx.enum.text import WD_ALIGN_PARAGRAPH

def dong_bia(doc, text, size, bold=True, indent_cm=None):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if indent_cm is None else WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(6), Pt(0)
    pf.line_spacing = 1.3
    if indent_cm is not None:
        pf.left_indent = Cm(indent_cm)
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Times New Roman"
        r.font.size = Pt(size)
        r.font.bold = bold
    return p

for line in ("BỘ GIÁO DỤC VÀ ĐÀO TẠO", "TRƯỜNG ĐẠI HỌC BÌNH DƯƠNG",
             "KHOA CÔNG NGHỆ THÔNG TIN, ROBOT", "VÀ TRÍ TUỆ NHÂN TẠO"):
    dong_bia(doc, line, 14)
dong_bia(doc, "-o0o-", 13)

logo = doc.add_paragraph()
logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
logo.add_run().add_picture("assets/logo-bdu.jpeg", width=Cm(5.16))
```

## 5. Chú thích, bảng, hình

```python
def chu_thich(doc, text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(6), Pt(4)
    pf.line_spacing = 1.0
    pf.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = r.font.italic = True
    return p

cap = chu_thich(doc, "Bảng 3.1 Mô tả các thành phần")
t = cap.insert_table_after(4, 3, style="Table Grid")   # chú thích nằm trên bảng
t.autofit = False
for col, w in zip(t.columns, (Cm(4), Cm(8.5), Cm(3.4))):
    col.width = w
for cell in t.rows[0].cells:
    cell.text = "Tiêu đề"
    for p in cell.paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = r.font.east_asia_name = "Times New Roman"
            r.font.size, r.font.bold = Pt(13), True
```

Hình: thêm đoạn căn giữa chứa ảnh, rồi gọi `chu_thich(doc, "Hình 3.1. …")` **sau**
đoạn ảnh. Cặp ảnh cạnh nhau: bảng 1 × 2, bỏ viền (`t.borders.top = None` cho cả sáu
cạnh), mỗi ảnh rộng 7,26 cm.

## 6. Khối mã

```python
def khoi_ma(doc, line):
    p = doc.add_paragraph(line)
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent = Cm(0.6), Cm(0)
    pf.space_before, pf.space_after = Pt(4), Pt(10)
    pf.line_spacing = 1.0
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Consolas"
        r.font.size = Pt(13)
    return p
```

## 7. Số trang, mục lục, tài liệu tham khảo

```python
from tencent_docx.enum.text import WD_ALIGN_PARAGRAPH
doc.sections[0].footer.add_page_number("{PAGE}", WD_ALIGN_PARAGRAPH.CENTER)

# Mục lục bằng chức năng TOC sẵn có của Word (field TOC 3 cấp: Heading 1-3).
# Gọi SAU KHI đã tạo các heading để mục lục khởi tạo đã có dòng đề mục.
# before=... đặt mục lục trước đoạn neo (ví dụ ngay trước Heading 1 Chương 1);
# bỏ before=None nếu muốn chèn ở đầu thân tài liệu.
toc_paras = doc.insert_toc(before=h1_chuong_1, levels=(1, 3), title="MỤC LỤC")
```

`insert_toc` ghi **field `TOC` thật của Word** (`TOC \u \o "1-3" \z \h ...` kèm
`HYPERLINK` và `PAGEREF`), dùng style `toc 1` / `toc 2` / `toc 3` cho các dòng mục lục và
style `TOC Heading` cho chữ `MỤC LỤC` (style này không nằm trong mục lục). Hàm cũng tự
đánh dấu `w:updateFields` trong `settings.xml` để Word tự cập nhật số trang khi mở file.

- Đảm bảo đoạn tiêu đề `MỤC LỤC` có `page_break_before = True` (ngắt trang sau trang phân công)
  và `h1_chuong_1.paragraph_format.page_break_before = True` để Chương 1 sang trang mới.
- Khi sửa tiêu đề sau này, **không** tự viết thêm đoạn `toc 1` giả. Trong Word bấm chuột phải
  vào mục lục → **Update Field → Update entire table** (hoặc `Ctrl+A` rồi `F9`). Nếu chèn
  bằng thao tác Word trực tiếp, dùng **References → Table of Contents → Automatic Table 2**.

```python
def tai_lieu(doc, text):                  # treo lề 1 cm
    p = doc.add_paragraph(text)
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent = Cm(1), Cm(-1)
    pf.space_after, pf.line_spacing = Pt(3), 1.1
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Times New Roman"
        r.font.size = Pt(13)
    return p
```

## 8. Chèn một chương dài từ Markdown

Viết cả chương thành Markdown rồi chèn một lần, sau đó mới căn lại định dạng — nhanh
và ít lỗi hơn gọi `add_paragraph` từng đoạn:

```python
blocks = doc.insert_markdown(md_text)         # trước một đoạn neo: before=anchor
for b in blocks:
    if type(b).__name__ != "Paragraph":
        continue
    if b.style and b.style.name.startswith("Heading"):
        continue                              # heading giữ style 20/18/16 pt; kiểm run không ghi đè cỡ chữ lạ
    than_bai_format(b)                        # hàm định dạng thân bài ở mục 2
```

## 9. Kiểm tra sau khi ghi

```python
for p in doc.paragraphs[:12]:
    print(p.style.name, p.alignment, p.paragraph_format.first_line_indent, p.text[:40])
print(doc.inline_shapes[0].width, doc.inline_shapes[0].height)
print([c.width for c in doc.tables[0].columns])
```

Đọc lại bằng thư viện, không mở file nén để soi XML.
