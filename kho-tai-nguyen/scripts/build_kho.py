# -*- coding: utf-8 -*-
"""Tao kho tai nguyen: palette .json/.gpl/.css/.txt cho 10 phong cach + index.json.
Chay: python build_kho.py
"""
import json, os, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
KHO = os.path.abspath(os.path.join(BASE, '..'))
STYLES = os.path.join(KHO, 'styles')

PALETTES = {
    'bento': {
        'ten': 'Bento / Shape Theory',
        'mo_ta': 'Ô chữ nhật bo góc không đều, mỗi ô một ý, xen ô đặc và ô trắng.',
        'mau': [('Nền', '#fdfcfb'), ('Chữ chính', '#3f382f'), ('Nhấn 1 (đỏ gạch)', '#a12c12'),
                ('Nhấn 2 (vàng gold)', '#f5be57'), ('Nhấn 3 (xanh cobalt)', '#3e57a1'),
                ('Phụ (olive)', '#7b714a'), ('Ô trung tính', '#e9e6dd')],
    },
    'bold-geo': {
        'ten': 'Bold Geometric',
        'mo_ta': 'Chữ cực lớn, góc vuông, mảng màu đặc, tương phản cao.',
        'mau': [('Nền (kem)', '#f8f3e5'), ('Chữ chính (navy)', '#122347'), ('Nhấn 1 (xanh thép)', '#6e9cb3'),
                ('Nhấn 2 (xanh lime)', '#71d34b'), ('Nhấn 3 (cam)', '#f4a720')],
    },
    'pastel': {
        'ten': 'Pastel Handdrawn',
        'mo_ta': 'Nền off-white, 3 màu pastel, bo tròn lớn, khối mềm.',
        'mau': [('Nền', '#edeeec'), ('Chữ', '#12110e'), ('Pastel 1 (lime)', '#e4efb4'),
                ('Pastel 2 (lilac)', '#dfb9e3'), ('Pastel 3 (butter)', '#fed760'), ('Nhấn trầm (teal)', '#569195')],
    },
    'notebook': {
        'ten': 'Notebook / Lined',
        'mo_ta': 'Nền giấy có dòng kẻ, ghi chú, dải highlighter sau từ khoá.',
        'mau': [('Nền giấy', '#e1e6d9'), ('Nền giấy 2', '#f7f3ef'), ('Chữ (mực)', '#281f16'),
                ('Highlighter', '#fbc424'), ('Nhấn xanh', '#6996f3'), ('Đường kẻ', '#c9d2bd')],
    },
    'retro': {
        'ten': 'Retro / Vintage',
        'mo_ta': 'Kem – nâu – cam đất, viền dày, chữ serif đậm.',
        'mau': [('Nền (kem)', '#f5e7d5'), ('Chữ (nâu đậm)', '#3f382f'), ('Nhấn 1 (cam cháy)', '#d07b43'),
                ('Nhấn 2 (đỏ gạch)', '#972e29'), ('Nhấn 3 (mù tạt)', '#f5aa12'), ('Phụ (taupe)', '#776f66')],
    },
    'editorial': {
        'ten': 'Editorial / Opt-Out',
        'mo_ta': 'Serif tiêu đề, nền off-white, đường kẻ mảnh, cột chữ hẹp.',
        'mau': [('Nền', '#fef8e5'), ('Chữ (navy)', '#0d2a4f'), ('Nhấn (vàng)', '#fbd149'), ('Phụ (xanh xám)', '#a6c0d3')],
    },
    'clean': {
        'ten': 'Clean Minimal Academic',
        'mo_ta': 'Trắng/xám nhạt, 1 màu nhấn, nhiều khoảng trắng, biểu đồ là chính.',
        'mau': [('Nền', '#f7f7f7'), ('Chữ', '#332d35'), ('Nhấn (indigo)', '#222069'),
                ('Phụ (xám xanh)', '#9095ad'), ('Nhấn 2 (đất)', '#c38044')],
    },
    'colorful': {
        'ten': 'Colorful Illustrative',
        'mo_ta': 'Nền trắng, 4–5 màu tươi, bo tròn, badge/sticker.',
        'mau': [('Nền', '#f9fafb'), ('Chữ', '#1e3a5c'), ('Nhấn 1 (xanh dương)', '#1e5c92'),
                ('Nhấn 2 (vàng)', '#f9ba58'), ('Nhấn 3 (xanh lá)', '#96ac43'), ('Nhấn 4 (hồng)', '#ea639a')],
    },
    'dem-dong-a': {
        'ten': 'Minh hoạ đêm Đông Á',
        'mo_ta': 'Nền trời đêm teal, chủ thể công trình giữa trang, tiền cảnh sóng/mây, 1 điểm sáng đối trọng.',
        'mau': [('Trời đêm (nền)', '#042a3e'), ('Trời đêm 2', '#0a3549'), ('Trời đêm 3', '#0f3c52'),
                ('Xanh chàm (sóng tối)', '#33477f'), ('Xanh chàm 2', '#354f81'), ('Xanh chàm 3', '#445b8a'),
                ('Xanh tím sáng', '#5b78a6'), ('Xanh tím sáng 2', '#6f86c4'), ('Xanh tím sáng 3', '#728ec7'),
                ('Teal ngọc', '#6fa3a4'), ('Teal ngọc 2', '#7b9cb6'), ('Teal ngọc 3', '#a8cad5'),
                ('Kem – vàng', '#e9e4cb'), ('Kem – vàng 2', '#e1ddc2'), ('Trăng', '#fff4a8'), ('Vàng nhạt', '#fbe59d'),
                ('Cam san hô', '#f07a4f'), ('Cam san hô 2', '#ee8259'), ('Cam san hô 3', '#c48163'),
                ('Hồng anh đào', '#f18fb6'), ('Hồng anh đào 2', '#ee8cb8'), ('Hồng nhạt', '#f7b0cc')],
    },
    'tech-hud': {
        'ten': 'Đêm xanh công nghệ (HUD)',
        'mo_ta': 'Nền navy gần đen, 1 vật phát sáng giữa trang, tiêu đề in hoa khổng lồ đè lên, topbar + HUD dưới, nhấn cyan.',
        'mau': [('Nền đen navy', '#060d19'), ('Nền navy 2', '#0a1c30'), ('Nền navy 3', '#0d233b'),
                ('Quầng teal', '#0d5873'), ('Quầng teal 2', '#167186'), ('Quầng teal 3', '#1c7384'),
                ('Cầu lõi', '#06296a'), ('Cầu giữa', '#0a4a94'), ('Cầu giữa 2', '#0c7fb2'),
                ('Cầu viền', '#22c6e0'), ('Cầu sáng', '#9df6ff'),
                ('Vòng vỡ', '#d3dadc'), ('Bụi sáng', '#c7dde2'), ('Trắng chữ', '#ffffff'), ('Trắng chữ 2', '#f2fbfd'),
                ('Xám xanh chữ phụ', '#a9b9c4'), ('Xám xanh 2', '#c9d6de'),
                ('Cyan nhấn', '#3fe0ec'), ('Cyan HUD', '#2fd3e6')],
    },
}

def slug(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    out = []
    for c in s.lower():
        if c.isalnum():
            out.append(c)
        elif c in ' -–—/':
            out.append('-')
    t = ''.join(out)
    while '--' in t:
        t = t.replace('--', '-')
    return t.strip('-')

def gpl(name, colors):
    lines = ['GIMP Palette', f'Name: {name}', 'Columns: 6', '#']
    for role, hx in colors:
        r, g, b = int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)
        lines.append(f'{r:3d} {g:3d} {b:3d}\t{role}')
    return '\n'.join(lines) + '\n'

def css(colors):
    lines = [':root {']
    used = {}
    for role, hx in colors:
        key = '--' + slug(role)
        used[key] = used.get(key, 0) + 1
        if used[key] > 1:
            key = f'{key}-{used[key]}'
        lines.append(f'  {key}: {hx};')
    lines.append('}')
    return '\n'.join(lines) + '\n'


DOCS = {
    'dem-dong-a': 'phong-cach-dem-dong-a.md',
    'tech-hud': 'phong-cach-tech-hud.md',
}
EXTRA = {
    'dem-dong-a': {
        'assets': [
            ('assets/dem-dong-a-art.png', 'Ảnh nền 1920×1080 (raster) — sinh bằng mô hình tạo ảnh từ ảnh thiết kế Canva gốc; 7 lớp: trời, sao, trăng, cành hoa, lầu, én, sóng'),
        ],
        'mau_slide': ['dem-dong-a-art.slide', 'dem-dong-a-cover.slide'],
        'pptx': 'dem-dong-a.pptx (2 trang: hình thuần + bìa có chữ)',
    },
    'tech-hud': {
        'assets': [
            ('assets/tech-hud-bg.png', 'Ảnh nền bìa 1920×1080 (raster) — quầng sáng, mạng lưới, quả cầu, vòng vỡ, bụi sáng + thanh HUD dưới; sinh bằng mô hình tạo ảnh từ ảnh tham chiếu của template'),
            ('assets/tech-hud-content-bg.png', 'Ảnh nền trang nội dung 1920×1080 (raster) — nền navy, mạng lưới mờ, quầng teal, HUD dưới'),
            ('assets/tech-hud-orb.png', 'Quả cầu tách riêng 640×640, nền trong suốt (viền alpha mờ) — dùng cho trang nội dung'),
            ('assets/tech-hud-img-city.png', 'Ảnh thẻ "đô thị số" 1920×1080 (raster) — thành phố thông minh về đêm, sinh bằng mô hình tạo ảnh'),
            ('assets/tech-hud-img-device.png', 'Ảnh thẻ "thiết bị" 1920×1080 (raster) — tablet + đồng hồ thông minh, giao diện HUD cyan'),
            ('assets/tech-hud-img-community.png', 'Ảnh thẻ "minh hoạ chủ đề" 1600×1600 (raster) — học sinh với tablet và hình chiếu số'),
            ('assets/tech-hud-hud.svg', 'Thanh HUD dưới tách riêng (1280×64, vector, nền trong suốt)'),
            ('assets/tech-hud-hud.png', 'Bản PNG của thanh HUD'),
        ],
        'mau_slide': ['tech-hud-cover.slide', 'tech-hud-content.slide', 'tech-hud-split.slide', 'tech-hud-section.slide'],
        'pptx': 'tech-hud.pptx (4 trang: bìa, nội dung 2 cột, nội dung ảnh trái, chuyển mục)',
    },
}

def write_readme(sid, data):
    d = os.path.join(STYLES, sid)
    L = [f'# {data["ten"]} (`{sid}`)', '', data['mo_ta'], '', '## Palette', '',
         '| Vai trò | Hex |', '|---|---|']
    for role, hx in data['mau']:
        L.append(f'| {role} | `{hx}` |')
    L += ['', 'Tệp: `palette.gpl` (GIMP/Inkscape/Krita), `palette.css` (biến CSS), `palette.txt` (hex trần, dán vào Canva/Office), `palette.json` (có tên vai trò).', '']
    doc = DOCS.get(sid, 'phong-cach-canva.md')
    L += ['## Hướng dẫn', '',
          f'- Phân tích & cách dùng: `../../canva-presentation/references/{doc}`']
    ex = EXTRA.get(sid)
    if ex:
        L += ['- Mẫu slidep: ' + ', '.join(f'`../../canva-presentation/references/mau-slide/{x}`' for x in ex['mau_slide']),
              f'- Mẫu PowerPoint: `../../templates/{ex["pptx"]}`', '', '## Tài nguyên', '']
        for f, mo in ex['assets']:
            L.append(f'- `{f}` — {mo}')
    if os.path.exists(os.path.join(d, 'preview.png')):
        L += ['', 'Ảnh xem trước: `preview.png` (mô phỏng bố cục có chữ, 1280×720).', '']
    else:
        L += ['']
    open(os.path.join(d, 'README.md'), 'w', encoding='utf-8').write('\n'.join(L))

def main():
    index = []
    for sid, data in PALETTES.items():
        d = os.path.join(STYLES, sid)
        os.makedirs(d, exist_ok=True)
        colors = data['mau']
        open(os.path.join(d, 'palette.gpl'), 'w', encoding='utf-8').write(gpl(f'{sid} — {data["ten"]}', colors))
        open(os.path.join(d, 'palette.css'), 'w', encoding='utf-8').write(css(colors))
        open(os.path.join(d, 'palette.txt'), 'w', encoding='utf-8').write('\n'.join(hx for _, hx in colors) + '\n')
        json.dump({'id': sid, 'ten': data['ten'], 'mo_ta': data['mo_ta'],
                   'mau': [{'vai_tro': r, 'hex': hx} for r, hx in colors]},
                  open(os.path.join(d, 'palette.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        write_readme(sid, data)
        assets = []
        ad = os.path.join(d, 'assets')
        if os.path.isdir(ad):
            assets = sorted(os.listdir(ad))
        index.append({'id': sid, 'ten': data['ten'], 'mo_ta': data['mo_ta'], 'so_mau': len(colors),
                      'palette': f'styles/{sid}/palette.json', 'assets': [f'styles/{sid}/assets/{a}' for a in assets],
                      'so_do': f'styles/{sid}/README.md'})
    json.dump({'ten': 'Kho tai nguyen da phan tich', 'cap_nhat': '2026-12-31',
               'dinh_dang': {'palette': ['json', 'gpl (GIMP/Inkscape/Krita)', 'css', 'txt (hex tran)'],
                             'hinh': ['svg (vector)', 'png (1280x720)'],
                             'slide': ['pptx (PowerPoint/Google Slides/Keynote)', 'slide (slidep)']},
               'styles': index},
              open(os.path.join(KHO, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('styles:', len(index), '| assets:', sum(len(s['assets']) for s in index))

if __name__ == '__main__':
    main()
