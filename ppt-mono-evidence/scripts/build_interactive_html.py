#!/usr/bin/env python3
"""Tao ban HTML tuong tac tu manifest deck_plan.json (cung du lieu voi PPT).

Tinh nang HTML:
- Giao dien monochrom tuyet doi (den - trang - xam), anh chup deu hien thi grayscale.
- Dieu huong ban phim (mũi tên trái/phải, Space), thanh tien do, muc luc nhay trang, toan man hinh, ghi chu thuyet trinh.
- Trang bang chung (evidence): xem song song TRUOC | SAU, keo thanh so sanh (compare slider), phong to vung cho A,
  bam vao khung cho A de xem ghi chu loi, nut hien ket qua dan dan.
- Trang dung/sai (right_wrong): bam thu tung phuong an -> hien ngay ket qua thuc te tuong ung (dung hay sai, hau qua, so lieu).
- Simulator tuong tac: nut bat/tat hoac lua chon tham so -> tinh trang thai va hien ket qua tuong ung theo rules trong JSON.

Chi dung Python thu vien chuan. Anh local duoc nhung base64 de file HTML mo doc lap moi noi.

Cach dung:
  python build_interactive_html.py --plan deck_plan.json --out deck_interactive.html
"""
import argparse
import base64
import html
import json
import mimetypes
import os
import sys

MIME_FALLBACK = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif"}


def img_to_data_uri(path, base_dir):
    if not path:
        return ""
    if path.startswith("data:"):
        return path
    full = path if os.path.isabs(path) else os.path.join(base_dir, path)
    if not os.path.isfile(full):
        raise FileNotFoundError(f"Khong tim thay anh trong manifest: {path} (duong dan giai quyet: {full})")
    mime = mimetypes.guess_type(full)[0]
    if not mime:
        mime = MIME_FALLBACK.get(os.path.splitext(full)[1].lower(), "image/png")
    with open(full, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def embed_images(node, base_dir):
    """Walk manifest recursively and inline local image paths into base64 data URIs."""
    image_keys = {"image", "before_image", "after_image", "zoom_image", "out_image", "result_image"}
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            if k in image_keys and isinstance(v, str) and v:
                out[k] = img_to_data_uri(v, base_dir)
            else:
                out[k] = embed_images(v, base_dir)
        return out
    if isinstance(node, list):
        return [embed_images(x, base_dir) for x in node]
    return node


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>__TITLE__ — Ban thuyet trinh tuong tac</title>
<style>
:root {
  --bg: #ffffff; --ink: #111111; --sub: #444444; --muted: #6b6b6b;
  --line: #d8d8d8; --line-dark: #8a8a8a; --soft: #f3f3f3; --soft2: #eaeaea; --black: #000000;
}
* { box-sizing: border-box; }
html, body { margin: 0; height: 100%; background: #ececec; color: var(--ink);
  font-family: "Segoe UI", "Be Vietnam Pro", Arial, sans-serif; }
button { font-family: inherit; cursor: pointer; }
.app { display: flex; flex-direction: column; height: 100vh; }
.topbar { background: var(--bg); border-bottom: 1px solid var(--line); padding: 8px 20px;
  display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-shrink: 0; }
.top-left { display: flex; align-items: center; gap: 12px; min-width: 0; }
.brand { font-weight: 700; font-size: 14px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 46vw; }
.counter { font-variant-numeric: tabular-nums; font-size: 13px; background: var(--ink); color: #fff;
  padding: 3px 9px; border-radius: 3px; }
.btn { background: #fff; color: var(--ink); border: 1px solid var(--line-dark); border-radius: 4px;
  padding: 6px 12px; font-size: 13px; font-weight: 600; transition: background .15s, color .15s; }
.btn:hover { background: var(--soft2); }
.btn.active, .btn.primary { background: var(--ink); color: #fff; border-color: var(--ink); }
.btn.big { font-size: 16px; padding: 13px 24px; border-width: 2px; }
.progress { height: 3px; background: var(--line); flex-shrink: 0; }
.progress > div { height: 100%; background: var(--ink); width: 0%; transition: width .25s ease; }
.stage { flex: 1; overflow: auto; display: flex; align-items: center; justify-content: center; padding: 20px; }
.slide { background: var(--bg); width: min(1280px, 100%); min-height: 600px; max-height: calc(100vh - 140px);
  overflow-y: auto; border: 1px solid var(--line); box-shadow: 0 10px 34px rgba(0,0,0,0.10);
  padding: 42px 50px 38px; display: flex; flex-direction: column; }
.kicker { font-size: 12px; letter-spacing: 2px; text-transform: uppercase; color: var(--muted); font-weight: 700; margin-bottom: 8px; }
h1.slide-title { font-size: 30px; line-height: 1.2; margin: 0 0 14px; letter-spacing: -0.3px; }
.rule { height: 4px; width: 76px; background: var(--black); margin-bottom: 20px; }
.cover { justify-content: center; background: linear-gradient(135deg, #ffffff 0%, #ffffff 72%, #f2f2f2 72%, #f2f2f2 100%); }
.cover h1 { font-size: 54px; line-height: 1.1; margin: 0 0 18px; letter-spacing: -1px; max-width: 950px; }
.cover .sub { font-size: 23px; color: var(--sub); margin-bottom: 34px; max-width: 900px; line-height: 1.35; }
.meta-pills { display: flex; flex-wrap: wrap; gap: 10px; }
.pill { border: 1.5px solid var(--ink); padding: 6px 14px; font-size: 14px; font-weight: 600; background: #fff; }
.pill.invert { background: var(--ink); color: #fff; }
.bullets { list-style: none; margin: 6px 0 0; padding: 0; display: flex; flex-direction: column; gap: 12px; }
.bullets li { display: flex; align-items: flex-start; gap: 16px; font-size: 22px; line-height: 1.38;
  padding: 11px 16px; background: var(--soft); border-left: 5px solid var(--ink); }
.bullets li .num { font-weight: 800; font-size: 17px; color: var(--muted); min-width: 30px; padding-top: 4px; font-variant-numeric: tabular-nums; }
.claim-box { background: var(--soft); border-left: 5px solid var(--ink); padding: 12px 16px; margin-bottom: 16px; font-size: 18px; line-height: 1.4; }
.toolbar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 14px; }
.toolbar .spacer { flex: 1; }
.evidence-panels { display: flex; gap: 18px; width: 100%; }
.ev-card { flex: 1; min-width: 0; display: flex; flex-direction: column; border: 1.5px solid var(--line-dark); background: #fff; }
.ev-card.before { border-style: dashed; }
.ev-card.after { border: 3px solid var(--black); }
.ev-head { padding: 8px 12px; font-weight: 700; font-size: 14px; letter-spacing: .4px; border-bottom: 1px solid var(--line);
  display: flex; justify-content: space-between; align-items: center; }
.ev-card.before .ev-head { background: var(--soft); }
.ev-card.after .ev-head { background: var(--ink); color: #fff; }
.ev-media { position: relative; background: #fafafa; display: flex; align-items: center; justify-content: center;
  min-height: 250px; max-height: 360px; overflow: hidden; }
.ev-media img { width: 100%; height: 100%; max-height: 360px; object-fit: contain; display: block; filter: grayscale(100%); }
.ev-media pre, pre.code-panel { margin: 0; padding: 16px; font-family: Consolas, "Courier New", monospace; font-size: 15px;
  line-height: 1.45; white-space: pre-wrap; word-break: break-word; background: #f7f7f7; color: #111; max-height: 340px; overflow: auto; width: 100%; }
.ev-cap { padding: 9px 12px; font-size: 14px; color: var(--sub); border-top: 1px solid var(--line); background: #fff; line-height: 1.35; }
.hotspot { position: absolute; border: 2.5px dashed #000; background: rgba(0,0,0,0.07); cursor: pointer; transition: background .2s; }
.hotspot:hover, .hotspot.pulse { background: rgba(0,0,0,0.20); border-style: solid; }
.hotspot span { position: absolute; top: -24px; left: -3px; background: #000; color: #fff; font-size: 11px; font-weight: 700; padding: 2px 6px; white-space: nowrap; }
.hotspot-note { font-size: 14px; background: #fff; border-left: 4px solid #000; padding: 8px 12px; margin-top: 8px; display: none; }
.hotspot-note.visible { display: block; }
.zoom-wrap { display: flex; gap: 16px; align-items: stretch; margin-bottom: 12px; }
.compare-box { position: relative; width: 100%; max-height: 400px; overflow: hidden; background: #f5f5f5; border: 2px solid #111; }
.compare-box img { width: 100%; display: block; object-fit: contain; max-height: 400px; filter: grayscale(100%); }
.compare-box .after-layer { position: absolute; inset: 0; background: #fff; }
.compare-handle { position: absolute; top: 0; bottom: 0; width: 4px; background: #000; pointer-events: none; }
.compare-handle::after { content: "◂ ▸"; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
  background: #000; color: #fff; font-size: 12px; padding: 8px 6px; border-radius: 20px; white-space: nowrap; font-weight: 700; }
input[type="range"].compare-slider { width: 100%; accent-color: #000; margin: 10px 0 4px; }
.result-box { margin-top: 16px; border: 2px solid var(--black); background: #fff; }
.result-head { background: var(--black); color: #fff; padding: 8px 14px; font-weight: 700; font-size: 15px; display: flex; justify-content: space-between; }
.result-body { padding: 14px 16px; }
.metrics { display: flex; flex-wrap: wrap; gap: 12px; margin: 10px 0; }
.metric { flex: 1; min-width: 150px; background: var(--soft); border: 1px solid var(--line); padding: 10px 14px; }
.metric .m-label { font-size: 13px; color: var(--sub); font-weight: 600; }
.metric .m-val { font-size: 21px; font-weight: 800; margin-top: 4px; font-variant-numeric: tabular-nums; }
.metric .m-sub { font-size: 13px; color: var(--muted); margin-top: 2px; }
.options-grid { display: flex; flex-wrap: wrap; gap: 14px; margin: 14px 0 16px; }
.opt-card { flex: 1; min-width: 250px; text-align: left; background: #fff; border: 2px solid var(--line-dark); padding: 16px 18px; border-radius: 4px;
  font-size: 17px; line-height: 1.38; color: var(--ink); transition: all .15s; position: relative; }
.opt-card:hover { border-color: #000; background: var(--soft); }
.opt-card.selected { border: 3.5px solid #000; background: var(--soft); }
.opt-card .opt-tag { display: block; font-size: 12px; letter-spacing: 1px; text-transform: uppercase; color: var(--muted); font-weight: 700; margin-bottom: 8px; }
.opt-card .opt-state { display: inline-block; margin-top: 12px; font-weight: 800; font-size: 14px; padding: 4px 10px; border: 1.5px solid #000; }
.opt-card .opt-state.bad { background: #fff; border-style: dashed; }
.opt-card .opt-state.good { background: #000; color: #fff; }
.outcome-console { border: 2px solid #000; background: #fafafa; }
.outcome-console .oc-bar { background: #000; color: #fff; padding: 8px 14px; font-weight: 700; font-size: 13px; letter-spacing: .6px; display: flex; justify-content: space-between; }
.outcome-console .oc-body { padding: 14px 18px; font-size: 17px; line-height: 1.45; }
.context-box { font-size: 18px; background: var(--soft); padding: 12px 16px; border-left: 5px solid #000; margin-bottom: 6px; line-height: 1.4; }
.status-line { font-size: 13px; color: var(--muted); margin-top: 10px; display: flex; justify-content: space-between; align-items: center; }
.sim-box { margin-top: 18px; border: 2px solid #000; background: #fff; }
.sim-head { background: #000; color: #fff; padding: 8px 14px; font-weight: 700; font-size: 14px; }
.sim-controls { padding: 14px 16px; display: flex; flex-wrap: wrap; gap: 20px; border-bottom: 1px solid var(--line); }
.sim-ctrl { display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600; }
.seg { display: inline-flex; border: 1.5px solid #000; }
.seg button { background: #fff; color: #000; border: none; padding: 6px 12px; font-size: 13px; font-weight: 600; border-right: 1px solid #000; }
.seg button:last-child { border-right: none; }
.seg button.active { background: #000; color: #fff; }
select.sim-select { border: 1.5px solid #000; background: #fff; padding: 6px 10px; font-size: 14px; font-family: inherit; }
.notes-drawer { background: #f3f3f3; border-top: 1px solid var(--line); padding: 12px 22px; font-size: 15px; line-height: 1.45;
  max-height: 150px; overflow-y: auto; display: none; flex-shrink: 0; }
.notes-drawer.visible { display: block; }
.bottombar { background: var(--bg); border-top: 1px solid var(--line); padding: 8px 20px; display: flex; align-items: center; justify-content: space-between; flex-shrink: 0; }
.hint { font-size: 12px; color: var(--muted); }
.nav-group { display: flex; gap: 8px; align-items: center; }
.modal { position: fixed; inset: 0; background: rgba(0,0,0,0.55); display: none; align-items: center; justify-content: center; z-index: 50; padding: 24px; }
.modal.open { display: flex; }
.modal-inner { background: #fff; border: 3px solid #000; width: min(1100px, 95vw); max-height: 88vh; overflow-y: auto; padding: 24px; }
.toc-grid { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 16px; }
.toc-item { width: 230px; text-align: left; background: #fff; border: 1.5px solid #999; padding: 12px; min-height: 84px; }
.toc-item:hover, .toc-item.current { border: 3px solid #000; background: var(--soft); }
.toc-item .t-num { font-weight: 800; font-size: 12px; color: var(--muted); }
.toc-item .t-title { font-weight: 700; font-size: 14px; margin-top: 4px; line-height: 1.3; }
.slide-enter { animation: fadeSlide .32s ease; }
@keyframes fadeSlide { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
@media (max-width: 900px) { .slide { padding: 24px; } .evidence-panels, .zoom-wrap { flex-direction: column; } .cover h1 { font-size: 34px; } h1.slide-title { font-size: 23px; } .bullets li { font-size: 18px; } }
</style>
</head>
<body>
<div class="app">
  <div class="topbar">
    <div class="top-left">
      <span class="counter" id="counter">1 / 1</span>
      <span class="brand" id="brand"></span>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <button class="btn" id="btn-toc" title="Phím M">Mục lục</button>
      <button class="btn" id="btn-notes" title="Phím N">Ghi chú</button>
      <button class="btn" id="btn-fs" title="Phím F">Toàn màn hình</button>
    </div>
  </div>
  <div class="progress"><div id="prog"></div></div>
  <div class="stage"><div class="slide" id="slide"></div></div>
  <div class="notes-drawer" id="notes"></div>
  <div class="bottombar">
    <span class="hint">Phím ← → / Space chuyển trang · R hiện bước tiếp · M mục lục · F toàn màn hình</span>
    <div class="nav-group">
      <button class="btn" id="btn-prev">← Trước</button>
      <button class="btn primary" id="btn-next">Tiếp theo →</button>
    </div>
  </div>
</div>
<div class="modal" id="modal">
  <div class="modal-inner">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <h2 style="margin:0;font-size:20px">Mục lục trình chiếu</h2>
      <button class="btn" id="btn-close-modal">Đóng ✕</button>
    </div>
    <div class="toc-grid" id="toc-grid"></div>
  </div>
</div>
<script type="application/json" id="deck-data">__DATA_JSON__</script>
<script>
const DECK = JSON.parse(document.getElementById('deck-data').textContent);
const slides = DECK.slides || [];
let cur = 0;
const attempted = {};
let notesOpen = false;
const slideEl = document.getElementById('slide');

function esc(s) {
  if (s === null || s === undefined) return '';
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function slideTitle(s, i) {
  return s.title || s.headline || (s.type === 'cover' ? (DECK.title || 'Trang bìa') : 'Trang ' + (i + 1));
}
function renderMetrics(metrics, mode) {
  if (!metrics || !metrics.length) return '';
  return '<div class="metrics">' + metrics.map(m => {
    if (m.before !== undefined && m.after !== undefined) {
      return `<div class="metric"><div class="m-label">${esc(m.label)}</div><div class="m-val">${esc(m.before)} → ${esc(m.after)}</div>${m.note ? `<div class="m-sub">${esc(m.note)}</div>` : ''}</div>`;
    }
    return `<div class="metric"><div class="m-label">${esc(m.label)}</div><div class="m-val">${esc(m.value)}</div>${m.note ? `<div class="m-sub">${esc(m.note)}</div>` : ''}</div>`;
  }).join('') + '</div>';
}
function renderMediaPanel(item, side) {
  const label = side === 'before' ? '✕ TRƯỚC KHI SỬA' : '✓ SAU KHI SỬA';
  const sub = side === 'before' ? 'Dữ liệu gốc' : 'Đã áp dụng thay đổi';
  let inner = '';
  if (item && item.image) {
    inner = `<img src="${esc(item.image)}" alt="${label}" />`;
    if (item.hotspot) {
      const h = item.hotspot;
      inner += `<div class="hotspot" data-note="${esc(item.hotspot_note || '')}" style="left:${h.x}%;top:${h.y}%;width:${h.w}%;height:${h.h}%"><span>${esc(item.target_label || DECK.target_label || 'Vùng A')}</span></div>`;
    }
  } else {
    inner = `<pre>${esc((item && item.text) || 'Chưa có nội dung minh họa')}</pre>`;
  }
  const cap = (item && item.caption) ? `<div class="ev-cap">${esc(item.caption)}</div>` : '';
  const noteKey = `hs-${side}-${Math.random().toString(36).slice(2,7)}`;
  const noteBox = `<div class="hotspot-note" id="${noteKey}"></div>`;
  return {
    html: `<div class="ev-card ${side}"><div class="ev-head"><span>${label}</span><span style="font-weight:500;font-size:12px">${sub}</span></div><div class="ev-media">${inner}</div>${cap}</div>`,
    noteKey
  };
}

function renderEvidence(s) {
  let htmlOut = '';
  htmlOut += `<div class="kicker">DẪN CHỨNG · ${esc(s.target_label || 'TRƯỚC — SAU — KẾT QUẢ')}</div>`;
  htmlOut += `<h1 class="slide-title">${esc(s.title)}</h1><div class="rule"></div>`;
  if (s.claim) htmlOut += `<div class="claim-box">${esc(s.claim)}</div>`;

  const hasImages = !!(s.before && s.before.image && s.after && s.after.image);
  const hasZoom = !!((s.before && s.before.zoom_image) || (s.after && s.after.zoom_image));

  htmlOut += `<div class="toolbar" id="ev-toolbar">
    <button class="btn active" data-view="split">Song song</button>
    ${hasImages ? '<button class="btn" data-view="compare">Kéo so sánh</button>' : ''}
    ${hasZoom ? '<button class="btn" data-view="zoom">Phóng to chỗ A</button>' : ''}
    <button class="btn" data-view="before">Chỉ xem Trước</button>
    <button class="btn" data-view="after">Chỉ xem Sau</button>
    <span class="spacer"></span>
    <button class="btn" id="btn-flash-hs">Khoanh vùng A</button>
  </div>`;

  htmlOut += `<div id="ev-view-split" class="ev-view"><div class="evidence-panels">${renderMediaPanel(s.before, 'before').html}${renderMediaPanel(s.after, 'after').html}</div></div>`;

  if (hasImages) {
    htmlOut += `<div id="ev-view-compare" class="ev-view" style="display:none">
      <div class="compare-box">
        <img src="${esc(s.before.image)}" alt="Trước" />
        <div class="after-layer" id="cmp-layer" style="clip-path: inset(0 50% 0 0);"><img src="${esc(s.after.image)}" alt="Sau" /></div>
        <div class="compare-handle" id="cmp-handle" style="left:50%"></div>
      </div>
      <input type="range" min="0" max="100" value="50" class="compare-slider" id="cmp-range" />
      <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700"><span>← SAU (mới)</span><span>Kéo thanh để so sánh trực tiếp →</span><span>TRƯỚC (cũ) →</span></div>
    </div>`;
  }

  if (hasZoom) {
    const bz = s.before.zoom_image || s.before.image || '';
    const az = s.after.zoom_image || s.after.image || '';
    htmlOut += `<div id="ev-view-zoom" class="ev-view" style="display:none">
      <div class="zoom-wrap">
        <div class="ev-card before"><div class="ev-head"><span>✕ PHÓNG TO CHỖ A — TRƯỚC</span></div><div class="ev-media"><img src="${esc(bz)}" style="object-fit:contain" /></div><div class="ev-cap">${esc((s.before && s.before.caption) || '')}</div></div>
        <div class="ev-card after"><div class="ev-head"><span>✓ PHÓNG TO CHỖ A — SAU</span></div><div class="ev-media"><img src="${esc(az)}" style="object-fit:contain" /></div><div class="ev-cap">${esc((s.after && s.after.caption) || '')}</div></div>
      </div>
    </div>`;
  }

  htmlOut += `<div id="ev-view-before" class="ev-view" style="display:none"><div class="evidence-panels" style="max-width:860px;margin:0 auto;width:100%">${renderMediaPanel(s.before, 'before').html}</div></div>`;
  htmlOut += `<div id="ev-view-after" class="ev-view" style="display:none"><div class="evidence-panels" style="max-width:860px;margin:0 auto;width:100%">${renderMediaPanel(s.after, 'after').html}</div></div>`;

  if (s.result) {
    htmlOut += `<div id="ev-reveal-wrap" style="text-align:center;margin-top:16px;${s.mode === 'reveal' ? '' : 'display:none'}">
      <button class="btn primary big" id="btn-reveal-result">Hiện kết quả sau khi sửa (phím R)</button>
    </div>`;
    htmlOut += `<div class="result-box" id="ev-result" style="${s.mode === 'reveal' ? 'display:none' : ''}">
      <div class="result-head"><span>KẾT QUẢ · TÁC ĐỘNG SAU KHI SỬA</span><span>${esc(s.result.headline || '')}</span></div>
      <div class="result-body">
        ${s.result.summary ? `<div style="font-size:17px;line-height:1.45">${esc(s.result.summary)}</div>` : ''}
        ${renderMetrics(s.result.metrics)}
      </div>
    </div>`;
  }

  if (s.simulator) htmlOut += renderSimulatorHTML(s.simulator, 'sim-inline');
  return htmlOut;
}

function bindEvidenceEvents(s) {
  const btns = document.querySelectorAll('#ev-toolbar [data-view]');
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const v = b.getAttribute('data-view');
    document.querySelectorAll('.ev-view').forEach(el => el.style.display = 'none');
    const target = document.getElementById('ev-view-' + v);
    if (target) target.style.display = 'block';
  }));

  document.querySelectorAll('.hotspot').forEach(hs => {
    hs.addEventListener('click', (e) => {
      e.stopPropagation();
      const txt = hs.getAttribute('data-note');
      if (!txt) return;
      // Show nearest note under the view
      const view = hs.closest('.ev-view');
      let noteBox = view.querySelector('.hotspot-note');
      if (!noteBox) {
        noteBox = document.createElement('div');
        noteBox.className = 'hotspot-note';
        view.appendChild(noteBox);
      }
      noteBox.textContent = 'Ghi chú tại vị trí A: ' + txt;
      noteBox.classList.toggle('visible');
    });
  });

  const flash = document.getElementById('btn-flash-hs');
  if (flash) {
    flash.addEventListener('click', () => {
      document.querySelectorAll('.hotspot').forEach(hs => {
        hs.classList.add('pulse');
        setTimeout(() => hs.classList.remove('pulse'), 1600);
      });
    });
  }

  const range = document.getElementById('cmp-range');
  if (range) {
    range.addEventListener('input', () => {
      const p = range.value;
      // Slider right = more "Before" visible, left = more "After" visible (handle at p%)
      document.getElementById('cmp-layer').style.clipPath = `inset(0 ${100 - p}% 0 0)`;
      document.getElementById('cmp-handle').style.left = p + '%';
    });
  }

  const revBtn = document.getElementById('btn-reveal-result');
  if (revBtn) revBtn.addEventListener('click', revealEvidenceResult);
}

function revealEvidenceResult() {
  const res = document.getElementById('ev-result');
  const wrap = document.getElementById('ev-reveal-wrap');
  if (res && res.style.display === 'none') {
    res.style.display = 'block';
    if (wrap) wrap.style.display = 'none';
    res.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }
}

function renderRightWrong(s) {
  let h = `<div class="kicker">THỰC HÀNH TƯƠNG TÁC · CÁI ĐÚNG VÀ CÁI SAI</div>`;
  h += `<h1 class="slide-title">${esc(s.title)}</h1><div class="rule"></div>`;
  if (s.context) h += `<div class="context-box">${esc(s.context)}</div>`;
  h += `<div style="font-size:14px;color:var(--muted);margin-top:10px">Bấm vào một phương án để xem kết quả thực tế xảy ra (có thể thử lần lượt cả cách sai và cách đúng để đối chiếu).</div>`;
  h += `<div class="options-grid" id="rw-options">`;
  (s.options || []).forEach((o, idx) => {
    h += `<button class="opt-card" data-idx="${idx}">
      <span class="opt-tag">Phương án ${idx + 1}</span>
      <div>${esc(o.label)}</div>
      <span class="opt-state" style="display:none"></span>
    </button>`;
  });
  h += `</div>`;
  h += `<div class="outcome-console" id="rw-console">
    <div class="oc-bar"><span>KẾT QUẢ THỰC TẾ KHI THỰC HIỆN</span><span id="rw-badge"></span></div>
    <div class="oc-body" id="rw-body"><span style="color:var(--muted)">Chưa chọn phương án nào — hãy bấm một phương án ở trên để quan sát kết quả.</span></div>
  </div>`;
  h += `<div class="status-line"><span id="rw-progress"></span><button class="btn" id="rw-reset">Thử lại từ đầu</button></div>`;
  if (s.simulator) h += renderSimulatorHTML(s.simulator, 'sim-rw');
  return h;
}

function bindRightWrong(s, slideIndex) {
  if (!attempted[slideIndex]) attempted[slideIndex] = new Set();
  const cards = slideEl.querySelectorAll('.opt-card');
  const progress = document.getElementById('rw-progress');

  function updateProgress() {
    const total = (s.options || []).length;
    const done = attempted[slideIndex].size;
    progress.textContent = `Đã thử ${done}/${total} phương án${done === total ? ' — bạn đã quan sát đủ các kết quả.' : ''}`;
  }
  updateProgress();

  cards.forEach(card => {
    card.addEventListener('click', () => {
      const idx = parseInt(card.getAttribute('data-idx'), 10);
      const opt = (s.options || [])[idx];
      if (!opt) return;
      cards.forEach(c => {
        c.classList.remove('selected');
        const st = c.querySelector('.opt-state');
        st.style.display = 'none';
      });
      card.classList.add('selected');
      const st = card.querySelector('.opt-state');
      st.style.display = 'inline-block';
      st.className = 'opt-state ' + (opt.correct ? 'good' : 'bad');
      st.textContent = opt.correct ? '✓ CÁCH LÀM ĐÚNG' : '✕ CÁCH LÀM SAI';

      attempted[slideIndex].add(idx);
      updateProgress();

      document.getElementById('rw-badge').textContent = opt.correct ? '✓ KẾT QUẢ TỐT (ĐÚNG)' : '✕ HẬU QUẢ (SAI)';
      let body = `<div style="font-weight:800;font-size:20px;margin-bottom:8px">${esc(opt.outcome_title || (opt.correct ? 'Kết quả khi làm đúng' : 'Kết quả khi làm sai'))}</div>`;
      body += `<div>${esc(opt.outcome || '')}</div>`;
      body += renderMetrics(opt.metrics);
      if (opt.image) {
        body += `<div style="margin-top:12px;border:1.5px solid #000;background:#fff"><img src="${esc(opt.image)}" style="width:100%;max-height:300px;object-fit:contain;display:block;filter:grayscale(100%)" /></div>`;
      }
      if (opt.text_block) {
        body += `<pre class="code-panel" style="margin-top:12px">${esc(opt.text_block)}</pre>`;
      }
      document.getElementById('rw-body').innerHTML = body;
    });
  });

  const resetBtn = document.getElementById('rw-reset');
  if (resetBtn) resetBtn.addEventListener('click', () => {
    attempted[slideIndex] = new Set();
    cards.forEach(c => {
      c.classList.remove('selected');
      const st = c.querySelector('.opt-state');
      st.style.display = 'none';
    });
    document.getElementById('rw-badge').textContent = '';
    document.getElementById('rw-body').innerHTML = '<span style="color:var(--muted)">Đã xóa lựa chọn. Hãy bấm một phương án để thử lại.</span>';
    updateProgress();
  });
}

function renderSimulatorHTML(sim, prefix) {
  let h = `<div class="sim-box" data-prefix="${prefix}">`;
  h += `<div class="sim-head">${esc(sim.title || 'Mô phỏng tương tác — thử thay đổi điều kiện')}</div>`;
  h += `<div class="sim-controls">`;
  (sim.controls || []).forEach(c => {
    h += `<div class="sim-ctrl"><span>${esc(c.label)}</span>`;
    if (c.type === 'toggle' || (c.options && c.options.length <= 3)) {
      h += `<div class="seg" data-cid="${esc(c.id)}">`;
      (c.options || []).forEach((o, idx) => {
        h += `<button type="button" data-val="${esc(o.value)}" class="${idx === 0 ? 'active' : ''}">${esc(o.label)}</button>`;
      });
      h += `</div>`;
    } else {
      h += `<select class="sim-select" data-cid="${esc(c.id)}">`;
      (c.options || []).forEach((o, idx) => {
        h += `<option value="${esc(o.value)}" ${idx === 0 ? 'selected' : ''}>${esc(o.label)}</option>`;
      });
      h += `</select>`;
    }
    h += `</div>`;
  });
  h += `</div>`;
  h += `<div class="oc-body" id="${prefix}-out"></div>`;
  h += `</div>`;
  return h;
}

function bindSimulator(sim, prefix) {
  const box = slideEl.querySelector(`.sim-box[data-prefix="${prefix}"]`);
  if (!box) return;
  const state = {};
  (sim.controls || []).forEach(c => {
    if (c.options && c.options.length) state[c.id] = c.options[0].value;
  });

  function compute() {
    let matched = null;
    for (const rule of (sim.rules || [])) {
      const when = rule.when || {};
      if (Object.keys(when).every(k => String(state[k]) === String(when[k]))) {
        matched = rule;
        break;
      }
    }
    if (!matched) matched = sim.default || { state: 'Trạng thái', outcome: 'Không có kết quả khớp với tổ hợp này.' };
    let h = `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
      <span style="font-weight:800;font-size:20px">${esc(matched.state || matched.outcome_title || 'Kết quả mô phỏng')}</span>`;
    if (matched.correct !== undefined) {
      h += `<span style="font-weight:700;padding:3px 10px;border:1.5px solid #000;${matched.correct ? 'background:#000;color:#fff' : 'background:#fff;border-style:dashed'}">${matched.correct ? '✓ ĐÚNG / HIỆU QUẢ' : '✕ SAI / CÒN LỖI'}</span>`;
    }
    h += `</div><div style="font-size:16px;line-height:1.45">${esc(matched.outcome || '')}</div>`;
    if (matched.metric) h += `<div class="metrics"><div class="metric"><div class="m-label">Chỉ số đo được</div><div class="m-val">${esc(matched.metric)}</div></div></div>`;
    if (matched.metrics) h += renderMetrics(matched.metrics);
    if (matched.image) h += `<div style="margin-top:10px;border:1.5px solid #000"><img src="${esc(matched.image)}" style="width:100%;max-height:260px;object-fit:contain;display:block;filter:grayscale(100%)" /></div>`;
    if (matched.text_block) h += `<pre class="code-panel" style="margin-top:10px">${esc(matched.text_block)}</pre>`;
    document.getElementById(prefix + '-out').innerHTML = h;
  }

  box.querySelectorAll('.seg').forEach(seg => {
    const cid = seg.getAttribute('data-cid');
    seg.querySelectorAll('button').forEach(btn => {
      btn.addEventListener('click', () => {
        seg.querySelectorAll('button').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state[cid] = btn.getAttribute('data-val');
        compute();
      });
    });
  });
  box.querySelectorAll('select.sim-select').forEach(sel => {
    sel.addEventListener('change', () => {
      state[sel.getAttribute('data-cid')] = sel.value;
      compute();
    });
  });
  compute();
}

function renderBullets(s) {
  let h = `<div class="kicker">${esc(s.kicker || 'NỘI DUNG CHÍNH')}</div>`;
  h += `<h1 class="slide-title">${esc(s.title)}</h1><div class="rule"></div>`;
  if (s.lead) h += `<p style="font-size:19px;color:var(--sub);margin:0 0 18px;line-height:1.45">${esc(s.lead)}</p>`;
  h += `<ul class="bullets">` + (s.bullets || []).map((b, i) =>
    `<li><span class="num">${String(i + 1).padStart(2, '0')}</span><span>${esc(b)}</span></li>`
  ).join('') + `</ul>`;
  if (s.footer_note) h += `<p style="margin-top:20px;font-size:14px;color:var(--muted)">${esc(s.footer_note)}</p>`;
  return h;
}

function renderSlide() {
  if (!slides.length) { slideEl.innerHTML = '<h2>Không có slide nào trong manifest.</h2>'; return; }
  const s = slides[cur];
  slideEl.classList.remove('slide-enter');
  void slideEl.offsetWidth;
  slideEl.classList.add('slide-enter');

  let h = '';
  if (s.type === 'cover') {
    h = `<div class="kicker">${esc(s.kicker || 'THUYẾT TRÌNH NHÓM')}</div>`;
    h += `<h1>${esc(s.title || DECK.title || 'Chủ đề thuyết trình')}</h1><div class="rule" style="width:120px;height:6px"></div>`;
    if (s.subtitle) h += `<div class="sub">${esc(s.subtitle)}</div>`;
    h += `<div class="meta-pills">`;
    [s.meta, s.author || DECK.author, s.date || DECK.date].filter(Boolean).forEach((m, idx) => {
      h += `<span class="pill ${idx === 0 ? 'invert' : ''}">${esc(m)}</span>`;
    });
    h += `</div>`;
  } else if (s.type === 'evidence') {
    h = renderEvidence(s);
  } else if (s.type === 'right_wrong') {
    h = renderRightWrong(s);
  } else if (s.type === 'simulator' && s.simulator) {
    h = `<div class="kicker">MÔ PHỎNG TƯƠNG TÁC</div><h1 class="slide-title">${esc(s.title)}</h1><div class="rule"></div>` + renderSimulatorHTML(s.simulator, 'sim-main');
  } else {
    h = renderBullets(s);
  }

  slideEl.innerHTML = h;
  slideEl.style.justifyContent = s.type === 'cover' ? 'center' : '';

  document.getElementById('counter').textContent = `${cur + 1} / ${slides.length}`;
  document.getElementById('brand').textContent = DECK.title || '';
  document.getElementById('prog').style.width = ((cur + 1) / slides.length * 100) + '%';
  document.getElementById('btn-prev').disabled = cur === 0;
  document.getElementById('btn-next').disabled = cur === slides.length - 1;

  const notesEl = document.getElementById('notes');
  notesEl.textContent = s.notes || '';
  notesEl.classList.toggle('visible', notesOpen && !!s.notes);

  if (s.type === 'evidence') bindEvidenceEvents(s);
  if (s.type === 'right_wrong') bindRightWrong(s, cur);
  if (s.simulator && s.type !== 'simulator') bindSimulator(s.simulator, s.type === 'evidence' ? 'sim-inline' : 'sim-rw');
  if (s.type === 'simulator' && s.simulator) bindSimulator(s.simulator, 'sim-main');

  renderToc();
}

function go(d) {
  const next = Math.max(0, Math.min(slides.length - 1, cur + d));
  if (next !== cur) { cur = next; renderSlide(); }
}
function renderToc() {
  const grid = document.getElementById('toc-grid');
  grid.innerHTML = slides.map((s, i) =>
    `<button class="toc-item ${i === cur ? 'current' : ''}" data-i="${i}"><div class="t-num">TRANG ${String(i + 1).padStart(2, '0')}</div><div class="t-title">${esc(slideTitle(s, i))}</div></button>`
  ).join('');
  grid.querySelectorAll('.toc-item').forEach(b => b.addEventListener('click', () => {
    cur = parseInt(b.getAttribute('data-i'), 10);
    closeModal();
    renderSlide();
  }));
}
function openModal() { renderToc(); document.getElementById('modal').classList.add('open'); }
function closeModal() { document.getElementById('modal').classList.remove('open'); }

document.getElementById('btn-prev').addEventListener('click', () => go(-1));
document.getElementById('btn-next').addEventListener('click', () => go(1));
document.getElementById('btn-toc').addEventListener('click', openModal);
document.getElementById('btn-close-modal').addEventListener('click', closeModal);
document.getElementById('modal').addEventListener('click', (e) => { if (e.target.id === 'modal') closeModal(); });
document.getElementById('btn-notes').addEventListener('click', () => {
  notesOpen = !notesOpen;
  document.getElementById('btn-notes').classList.toggle('active', notesOpen);
  renderSlide();
});
document.getElementById('btn-fs').addEventListener('click', () => {
  if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {});
  else document.exitFullscreen();
});

document.addEventListener('keydown', (e) => {
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
  if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
    const res = document.getElementById('ev-result');
    if (e.key === ' ' && res && res.style.display === 'none') { e.preventDefault(); revealEvidenceResult(); return; }
    e.preventDefault(); go(1);
  } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
    e.preventDefault(); go(-1);
  } else if (e.key === 'Home') { cur = 0; renderSlide(); }
  else if (e.key === 'End') { cur = slides.length - 1; renderSlide(); }
  else if (e.key === 'm' || e.key === 'M') { document.getElementById('modal').classList.contains('open') ? closeModal() : openModal(); }
  else if (e.key === 'Escape') closeModal();
  else if (e.key === 'n' || e.key === 'N') document.getElementById('btn-notes').click();
  else if (e.key === 'r' || e.key === 'R') revealEvidenceResult();
  else if (e.key === 'f' || e.key === 'F') document.getElementById('btn-fs').click();
});

renderSlide();
</script>
</body>
</html>
"""


def build(plan_path, out_path):
    with open(plan_path, "r", encoding="utf-8") as f:
        plan = json.load(f)
    base_dir = os.path.dirname(os.path.abspath(plan_path))
    data = embed_images(plan, base_dir)
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    title_esc = html.escape(str(data.get("title", "Slide tuong tac")))
    html_out = HTML_TEMPLATE.replace("__TITLE__", title_esc).replace("__DATA_JSON__", data_json)
    out_abs = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_abs), exist_ok=True)
    with open(out_abs, "w", encoding="utf-8", newline="\n") as f:
        f.write(html_out)
    print(f"OK: created {out_abs} ({len(html_out):,} bytes, {len(data.get('slides', []))} slides)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--plan", required=True, help="Duong dan deck_plan.json")
    ap.add_argument("--out", required=True, help="Duong dan file HTML dau ra")
    args = ap.parse_args()
    build(args.plan, args.out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
