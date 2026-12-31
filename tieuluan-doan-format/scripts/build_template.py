"""Dựng trang mẫu (template.docx) từ bản gốc, giữ nguyên style gốc.

Cách dùng:
    "$TENCENT_DOCX_PYTHON" scripts/build_template.py [--out <đường dẫn>]

Cắt phần thân ở mức gói tin (giữ 3 trang đầu), rồi mở bằng tencent-docx để thêm
một chương minh hoạ. Cắt bằng thư viện sẽ phải gọi xoá ~280 lần, mất hơn 10 phút;
cắt ở mức XML chỉ mất vài giây và không làm đổi style, numbering hay footer.
"""

import argparse
import os
import re
import zipfile
import xml.dom.minidom as minidom

from tencent_docx import Document
from tencent_docx.shared import Cm, Pt, RGBColor
from tencent_docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
REF = os.path.join(SKILL, "assets", "mau-tham-chieu.docx")

KEEP_ITEMS = 46          # bìa + trang nhận xét + trang phân công nhiệm vụ
BODY_PT = 13
BODY_FONT = "Times New Roman"
TAG = re.compile(r"<(/?)([\w:]+)[^>]*?(/?)>")

# Thang cỡ chữ chuẩn: chữ thường 13 pt; đề mục 20 / 18 / 16 pt (mọi kích thước tính bằng half-point).
HEADING_STYLES = {
    "000006": (40, False), "000007": (40, False),   # Heading 1 (+ Char)
    "000008": (36, False), "000009": (36, False),   # Heading 2 (+ Char)
    "00000a": (32, True),  "00000b": (32, True),    # Heading 3 (+ Char)
}
TOC_TEXT_STYLES = ("00002b", "00002c", "000031")     # toc 1, toc 2, toc 3 -> 13 pt
TOC_HEADING_ID = "00002a"                           # TOC Heading -> 16 pt đậm, không đánh số chương


def top_level_ends(inner):
    """Trả về vị trí kết thúc của từng phần tử con trực tiếp của w:body."""
    ends, depth = [], 0
    for m in TAG.finditer(inner):
        closing, selfclose = m.group(1), m.group(3)
        if selfclose:
            if depth == 0:
                ends.append(m.end())
            continue
        if closing:
            depth -= 1
            if depth == 0:
                ends.append(m.end())
        else:
            depth += 1
    return ends


def truncate_body(src, dst, keep):
    with zipfile.ZipFile(src) as zin:
        xml = zin.read("word/document.xml").decode("utf-8")
        head = xml.index("<w:body>") + len("<w:body>")
        tail = xml.rindex("</w:body>")
        inner = xml[head:tail]

        ends = top_level_ends(inner)
        if len(ends) <= keep:
            raise ValueError(f"bản gốc chỉ có {len(ends)} phần tử, cần > {keep}")

        cut = ends[keep - 1]
        sect = inner.rindex("<w:sectPr")
        new_inner = inner[:cut] + inner[sect:]

        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/document.xml":
                    data = (xml[:head] + new_inner + xml[tail:]).encode("utf-8")
                zout.writestr(item, data)


def fmt_body(p, indent=True, space_after=6, line=1.3):
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    pf.first_line_indent = Cm(1) if indent else Cm(0)
    for r in p.runs:
        r.font.name = r.font.east_asia_name = BODY_FONT
        r.font.size = Pt(BODY_PT)
    return p


def fmt_caption(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(6), Pt(4)
    pf.line_spacing = 1.0
    pf.first_line_indent = Cm(0)
    for r in p.runs:
        r.font.name = r.font.east_asia_name = BODY_FONT
        r.font.size, r.font.bold, r.font.italic = Pt(12), True, True
    return p


def fmt_code(p):
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent = Cm(0.6), Cm(0)
    pf.space_before, pf.space_after = Pt(4), Pt(10)
    pf.line_spacing = 1.0
    for r in p.runs:
        r.font.name = r.font.east_asia_name = "Consolas"
        r.font.size = Pt(BODY_PT)
    return p


def make_table(doc, header, rows, widths_cm):
    t = doc.add_table(len(rows) + 1, len(header), style="Table Grid")
    t.autofit = False
    for i, w in enumerate(widths_cm):
        t.columns[i].width = Cm(w)
    for c_i, text in enumerate(header):
        cell = t.cell(0, c_i)
        cell.text = text
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = r.font.east_asia_name = BODY_FONT
                r.font.size, r.font.bold = Pt(BODY_PT), True
    for r_i, row in enumerate(rows, start=1):
        for c_i, text in enumerate(row):
            cell = t.cell(r_i, c_i)
            cell.text = text
            for p in cell.paragraphs:
                p.alignment = (
                    WD_ALIGN_PARAGRAPH.CENTER if c_i == 0 else WD_ALIGN_PARAGRAPH.LEFT
                )
                for r in p.runs:
                    r.font.name = r.font.east_asia_name = BODY_FONT
                    r.font.size = Pt(BODY_PT)
    return t


def fmt_heading(p, pt, italic=False, center=False):
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p.runs:
        r.font.name = r.font.east_asia_name = BODY_FONT
        r.font.size = Pt(pt)
        r.font.bold = True
        r.font.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p


def add_demo(doc):
    h1 = doc.add_paragraph("TỔNG QUAN ĐỀ TÀI", style="Heading 1")
    h1.paragraph_format.page_break_before = True
    h1.paragraph_format.space_before = Pt(18)
    for r in h1.runs:
        r.font.name = r.font.east_asia_name = BODY_FONT
        r.font.size, r.font.bold = Pt(20), True
        r.font.color.rgb = RGBColor(0, 0, 0)

    fmt_heading(doc.add_paragraph("Tên đề tài", style="Heading 2"), 18)
    fmt_body(
        doc.add_paragraph(
            "Đoạn thân bài mẫu: nêu vấn đề trong một câu, nêu phạm vi trong câu thứ hai, "
            "kết bằng hệ quả hoặc lựa chọn kỹ thuật. Căn đều hai bên, thụt đầu dòng 1 cm, "
            "giãn dòng 1,3, cách đoạn sau 6 pt."
        )
    )

    fmt_heading(doc.add_paragraph("Lý do chọn đề tài", style="Heading 2"), 18)
    fmt_heading(doc.add_paragraph("Phạm vi áp dụng minh họa", style="Heading 3"), 16, italic=True)
    fmt_body(doc.add_paragraph("Nội dung cần trình bày:"))

    for text in (
        "Gạch đầu dòng thứ nhất, một ý một câu, kết thúc bằng dấu chấm.",
        "Gạch đầu dòng thứ hai, nêu con số hoặc phạm vi cụ thể nếu có.",
        "Gạch đầu dòng thứ ba, nêu hệ quả hoặc bước tiếp theo.",
    ):
        b = doc.add_paragraph(text, style="List Bullet")
        for r in b.runs:
            r.font.name = r.font.east_asia_name = BODY_FONT
            r.font.size = Pt(BODY_PT)

    fmt_heading(doc.add_paragraph("Bảng và hình minh hoạ", style="Heading 2"), 18)
    fmt_body(
        doc.add_paragraph(
            "Bảng đặt ngay dưới câu dẫn, chú thích bảng nằm phía trên bảng, chú thích hình "
            "nằm phía dưới hình. Mọi bảng và hình đều phải được nhắc tới trong phần thân."
        )
    )

    cap = fmt_caption(doc.add_paragraph("Bảng 1.1 Mẫu trình bày bảng"))
    t = cap.insert_table_after(4, 3, style="Table Grid")
    t.autofit = False
    for i, w in enumerate((4.0, 8.5, 3.4)):
        t.columns[i].width = Cm(w)
    for c_i, text in enumerate(("Cột một", "Cột hai", "Cột ba")):
        cell = t.cell(0, c_i)
        cell.text = text
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = r.font.east_asia_name = BODY_FONT
                r.font.size, r.font.bold = Pt(BODY_PT), True
    for r_i in range(1, 4):
        for c_i, text in enumerate((f"Hàng {r_i}", "Nội dung ô, căn trái", "Ghi chú")):
            cell = t.cell(r_i, c_i)
            cell.text = text
            for p in cell.paragraphs:
                p.alignment = (
                    WD_ALIGN_PARAGRAPH.CENTER if c_i == 0 else WD_ALIGN_PARAGRAPH.LEFT
                )
                for r in p.runs:
                    r.font.name = r.font.east_asia_name = BODY_FONT
                    r.font.size = Pt(BODY_PT)

    spacer = doc.add_paragraph("")
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 0.8

    fmt_heading(doc.add_paragraph("Khối mã và công thức", style="Heading 2"), 18)
    fmt_body(
        doc.add_paragraph(
            "Khối mã và công thức dùng cùng một kiểu: phông Consolas, thụt lề trái 0,6 cm, "
            "giãn dòng 1,0, không tô nền, không viền."
        )
    )
    for line in (
        "def tra_tu(vung_chon):",
        "    ban_ghi = tu_dien.get(vung_chon.lower())",
        "    return ban_ghi or goi_api(vung_chon)",
    ):
        fmt_code(doc.add_paragraph(line))
    return h1


def _set_text(p, new):
    """Ghi đè nội dung đoạn, giữ định dạng của run đầu tiên."""
    if not p.runs:
        p.add_run(new)
        return
    p.runs[0].text = new
    for r in p.runs[1:]:
        r.text = ""


def fill_placeholders(doc):
    """Thay dữ liệu thật trên bìa bằng chỗ trống, giữ nguyên định dạng."""
    for p in doc.paragraphs[:20]:
        text = p.text
        if text.startswith("Giảng viên hướng dẫn:"):
            _set_text(p, "Giảng viên hướng dẫn: …………………………")
        elif "2305" in text:
            _set_text(p, "[MSSV] – [Họ và tên] – [Lớp]")
        elif text.startswith("HỆ THỐNG"):
            _set_text(p, "[TÊN ĐỀ TÀI]")
        elif text.startswith("Ngành:"):
            _set_text(p, "Ngành: ……………………")


def _el(dom, tag, **attrs):
    e = dom.createElement(tag)
    for k, v in attrs.items():
        e.setAttribute(k, v)
    return e


def _set_rpr(dom, rpr, half_pt, bold=False, italic=False):
    """Ghi rPr đúng thứ tự schema OOXML, Times New Roman rõ ràng (không theo theme), màu đen."""
    keep_tail = []
    for child in list(rpr.childNodes):
        if child.nodeType == child.ELEMENT_NODE and child.tagName in (
            "w:lang", "w14:ligatures"
        ):
            keep_tail.append(child)
        rpr.removeChild(child)
    rpr.appendChild(_el(dom, "w:rFonts", **{
        "w:ascii": BODY_FONT, "w:hAnsi": BODY_FONT,
        "w:eastAsia": BODY_FONT, "w:cs": BODY_FONT,
    }))
    if bold:
        rpr.appendChild(_el(dom, "w:b", **{"w:val": "1"}))
    if italic:
        rpr.appendChild(_el(dom, "w:i", **{"w:val": "1"}))
    rpr.appendChild(_el(dom, "w:color", **{"w:val": "000000"}))
    rpr.appendChild(_el(dom, "w:sz", **{"w:val": str(half_pt)}))
    rpr.appendChild(_el(dom, "w:szCs", **{"w:val": str(half_pt)}))
    for node in keep_tail:
        rpr.appendChild(node)


def _get_or_create(dom, parent, tag, before_tags=()):
    for child in parent.childNodes:
        if child.nodeType == child.ELEMENT_NODE and child.tagName == tag:
            return child
    el = _el(dom, tag)
    for child in parent.childNodes:
        if child.nodeType == child.ELEMENT_NODE and child.tagName in before_tags:
            parent.insertBefore(el, child)
            return el
    parent.appendChild(el)
    return el


def _patch_styles_xml(data):
    dom = minidom.parseString(data)
    for st in dom.getElementsByTagName("w:style"):
        sid = st.getAttribute("w:styleId")
        rpr = _get_or_create(dom, st, "w:rPr", before_tags=())
        # đặt rPr sau pPr nếu có (đúng thứ tự CT_Style)
        ppr = None
        for child in st.childNodes:
            if child.nodeType == child.ELEMENT_NODE and child.tagName == "w:pPr":
                ppr = child
        if ppr is not None and rpr.previousSibling is not ppr:
            st.insertBefore(rpr, ppr.nextSibling)
        elif ppr is None and rpr.previousSibling is not None:
            st.appendChild(rpr)
        if sid in HEADING_STYLES:
            half, ital = HEADING_STYLES[sid]
            _set_rpr(dom, rpr, half, bold=True, italic=ital)
        elif sid in TOC_TEXT_STYLES or sid == "000004":
            _set_rpr(dom, rpr, BODY_PT * 2, bold=False, italic=False)
        elif sid == TOC_HEADING_ID:
            _set_rpr(dom, rpr, 32, bold=True, italic=False)
            if ppr is None:
                ppr = _get_or_create(dom, st, "w:pPr")
            # Không thừa hưởng số chương từ Heading 1, căn giữa, không vào mục lục
            old_num = None
            for child in list(ppr.childNodes):
                if child.nodeType == child.ELEMENT_NODE and child.tagName == "w:numPr":
                    old_num = child
            numpr = _el(dom, "w:numPr")
            numpr.appendChild(_el(dom, "w:ilvl", **{"w:val": "0"}))
            numpr.appendChild(_el(dom, "w:numId", **{"w:val": "0"}))
            if old_num is not None:
                ppr.replaceChild(numpr, old_num)
            else:
                ppr.insertBefore(numpr, ppr.firstChild)
            jc = _get_or_create(dom, ppr, "w:jc", before_tags=("w:outlineLvl",))
            jc.setAttribute("w:val", "center")
    return dom.toxml(encoding="UTF-8", standalone=True)


def _patch_numbering_xml(data):
    dom = minidom.parseString(data)
    # Nhận diện mức đánh số theo pStyle Heading 1/2/3 (styleId ổn định, không đổi khi
    # tencent_docx đánh lại số numId lúc save).
    style_to_sz = {"000006": (40, False), "000008": (36, False), "00000a": (32, True)}
    for lvl in dom.getElementsByTagName("w:lvl"):
        ps = None
        for ch in lvl.childNodes:
            if ch.nodeType == ch.ELEMENT_NODE and ch.tagName == "w:pStyle":
                ps = ch.getAttribute("w:val")
                break
        if ps not in style_to_sz:
            continue
        half, ital = style_to_sz[ps]
        rpr = _get_or_create(dom, lvl, "w:rPr")
        _set_rpr(dom, rpr, half, bold=True, italic=ital)
    return dom.toxml(encoding="UTF-8", standalone=True)


def enforce_typography_package(path):
    """Ghi chuẩn 13 pt thân bài, 20/18/16 pt đề mục (cả nhãn số) trực tiếp vào gói .docx."""
    with zipfile.ZipFile(path) as zin:
        items = [(info, zin.read(info.filename)) for info in zin.infolist()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for info, data in items:
            if info.filename == "word/styles.xml":
                data = _patch_styles_xml(data)
            elif info.filename == "word/numbering.xml":
                data = _patch_numbering_xml(data)
            elif info.filename == "word/settings.xml":
                text = data.decode("utf-8")
                if "w:updateFields" not in text:
                    text = text.replace(
                        "</w:settings>",
                        '<w:updateFields w:val="1"/></w:settings>',
                    )
                    data = text.encode("utf-8")
            zout.writestr(info, data)
    return path


def build(out_path):
    tmp = out_path + ".part"
    truncate_body(REF, tmp, KEEP_ITEMS)
    doc = Document(tmp)
    fill_placeholders(doc)
    for name, pt, ital in (("Normal", 13, False), ("Heading 1", 20, False),
                           ("Heading 2", 18, False), ("Heading 3", 16, True)):
        st = doc.styles[name]
        st.font.name = st.font.east_asia_name = BODY_FONT
        st.font.size = Pt(pt)
        if name != "Normal":
            st.font.bold = True
            st.font.italic = ital
            st.font.color.rgb = RGBColor(0, 0, 0)
    h1 = add_demo(doc)
    # Mục lục bằng chức năng TOC sẵn có của Word (field TOC bắt Heading 1-3), đứng trước Chương 1.
    toc_paras = doc.insert_toc(before=h1, levels=(1, 3), title="MỤC LỤC")
    title_p = toc_paras[0]
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.page_break_before = True
    title_p.paragraph_format.space_after = Pt(12)
    for r in title_p.runs:
        r.font.name = r.font.east_asia_name = BODY_FONT
        r.font.size, r.font.bold = Pt(16), True
        r.font.color.rgb = RGBColor(0, 0, 0)
    h1.paragraph_format.page_break_before = True
    doc.save(out_path)
    if os.path.exists(tmp):
        os.remove(tmp)
    enforce_typography_package(out_path)
    return out_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(SKILL, "assets", "template.docx"))
    args = ap.parse_args()
    try:
        path = build(os.path.abspath(args.out))
    except Exception as exc:  # noqa: BLE001 - báo lỗi gọn cho người chạy
        print("FAILED:", type(exc).__name__, exc)
        raise SystemExit(1)
    print("saved:", path)
