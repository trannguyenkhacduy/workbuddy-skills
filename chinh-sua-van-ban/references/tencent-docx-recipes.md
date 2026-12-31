# tencent-docx recipes — sửa nhanh văn bản Word

Ghi lại đúng các lệnh đã chạy được cho ba việc ở `SKILL.md`. Mở file bằng
`Document("<đường dẫn>")` (hoặc `Document(file_id=...)` khi có file đang mở),
chạy bằng `"$TENCENT_DOCX_PYTHON" - <<'EOF' ... EOF`, kết thúc bằng `doc.save()`.

## 1. Khảo sát trước khi sửa

```python
from tencent_docx import Document
doc = Document("C:/.../file.docx")
items = list(doc.iter_inner_content())
for i, o in enumerate(items):
    if type(o).__name__ == "Table":
        print(i, "TABLE", o.table_id, len(o.rows), len(o.columns), "| 格底纹" in o.describe())
    else:
        print(i, "P", repr(o.text[:100]), "| bullet" if "编号 bullet" in o.describe() else "")
```

- Đoạn bullet: `p.describe()` chứa `编号 bullet 第1级（numId=...）`.
- Bảng có nền: `t.describe()` chứa `格底纹XXXXXX`; `t.spec()["cell_shading"]` cho danh sách ô có nền.
- Bảng trơn chuẩn: `spec["style"] == "Table Grid"`, `cell_shading == []`, viền các ô `single 0.5pt auto`.

## 2. Đổi bullet thành `- ` và xoá caption trong một batch

```python
paras = doc.paragraphs
ops = []
for c in CAPTIONS:                      # câu khớp nguyên văn p.text.strip()
    hits = [p for p in paras if p.text.strip() == c]
    assert len(hits) == 1, (c[:40], len(hits))
    ops.append({"op": "delete_paragraph", "target_para_id": hits[0]._id})
for p in paras:
    if "编号 bullet" in p.describe():
        ops.append({"op": "replace_paragraph", "target_para_id": p._id,
                    "expected_text": p.text, "text": "- " + p.text.lstrip()})
doc.apply_edit_plan(ops)
doc.save()
```

- `expected_text` bắt buộc khớp nguyên văn; lệch là cả batch báo `expected_text mismatch`.
- Đoạn bullet chỉ có 1 run và không in đậm thì `replace_paragraph` an toàn; nếu có run
  trộn định dạng, kiểm lại `p.runs` sau khi thay.
- Khoảng trắng đầu dòng cũ (ví dụ `' Mô hình ...'`) bị `lstrip()` để không thành `-  ...`.

## 3. Bỏ định dạng danh sách

```python
for p in doc.paragraphs:
    if "编号 bullet" in p.describe():
        p.set_list(None)                # bỏ numPr, trả đoạn về văn bản thường
doc.save()
```

- `set_list(None)` là một lời gọi mạng mỗi đoạn; ~100 đoạn chạy vài giây, chấp nhận được.
- Không dùng `doc.replace` cho việc thêm tiền tố: nó gộp run và dễ mất định dạng.
- Chỉ lọc theo `编号 bullet`; danh sách `编号 decimal` giữ nguyên.

## 4. Xoá nền ô để bảng về bảng trơn

```python
for t in doc.tables:
    for row in t.rows:
        for c in row.cells:
            if c.shading is not None:
                c.shading = None        # xoá w:shd của ô
    doc.save()
```

- **Bẫy:** `doc.call_tool("doc_set_table_cells", ..., common_cell_properties={"background_color": ""})`
  báo `SetTableCellsRequestBuilder: no effective operations` — chuỗi rỗng bị coi là không đổi.
  Dùng thuộc tính Python `cell.shading = None` (mỗi ô một lượt, ~15–30 giây cho 30–50 ô).
- Không cần vẽ lại viền: các bảng đã có `Table Grid` + viền ô `single 0.5pt auto`; chỉ bỏ nền là xong.
- Giữ nguyên in đậm dòng tiêu đề và mọi `run` khác; chỉ đụng shading.

## 5. Kiểm chứng sau khi sửa

```python
items = list(doc.iter_inner_content())
dash = [p for p in doc.paragraphs if p.text.startswith("- ")]
left_bullet = [p for p in doc.paragraphs if "编号 bullet" in p.describe()]
assert len(dash) == SO_BULLET_BAN_DAU and not left_bullet
for t in doc.tables:
    d = t.describe()
    assert "格底纹" not in d and t.spec()["style"] == "Table Grid"
```

- In lại vài block quanh chỗ vừa xoá caption để chắc tiêu đề mục vẫn đứng trước nội dung.
- Xong thì `present_files("<đường dẫn>")` và tóm tắt số liệu đếm được.
