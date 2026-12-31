#!/usr/bin/env python3
"""Anti-Echo linter for text deliverables.

Scans plain-text content (markdown, html, txt, extracted slide/report text) for
patterns that leak the user's instructions into the finished artifact:

  instruction-leakage  : sentences that only restate requirements, format rules,
                         audience context, or self-assessment of the work
  filler               : meta-narration openers ("Sau đây là...", "This section covers...")
  semantic-duplicate   : sentence pairs that carry the same information in different words
  stat-without-source  : numeric claims that need a traceable source (review only)

Usage:
    python check_anti_echo.py <path> [<path> ...] [--lang vi|en|all] [--json]
                                     [--threshold 0.6] [--no-duplicates]
                                     [--fail-on-findings]

Paths may be files or directories (recurses over .md .txt .html .htm .csv).
For .docx/.pptx/.pdf, extract text first, then run this linter on the text.

The output is a review list, not a verdict. Read the surrounding context before
deleting a flagged line.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata

TEXT_EXT = {".md", ".markdown", ".txt", ".html", ".htm", ".csv", ".tsv"}

# (pattern, category, note) — patterns are case-insensitive, applied per line.
PATTERNS: list[tuple[str, str, str]] = [
    # --- self-assessment of the deliverable -------------------------------
    (r"bám sát (yêu cầu|đề bài|nội dung)", "instruction-leakage", "Tự nhận xét về sản phẩm"),
    (r"(đáp ứng|thỏa mãn|phù hợp) (đầy đủ|toàn bộ|mọi) (yêu cầu|tiêu chí)", "instruction-leakage", "Khẳng định chung chung, thiếu căn cứ"),
    (r"theo (đúng )?yêu cầu (của )?(đề bài|đề tài|giảng viên)", "instruction-leakage", "Nhắc lại đề bài"),
    (r"được (tinh gọn|rút gọn|cô đọng)", "instruction-leakage", "Tự nhận xét cách biên tập"),
    (r"(ngắn gọn|súc tích) (mà|nhưng) (đầy đủ|vẫn đủ)", "instruction-leakage", "Tự nhận xét cách biên tập"),
    (r"(trình bày|thể hiện) (trực quan|sinh động|khoa học)", "instruction-leakage", "Tự nhận xét về hình thức"),
    (r"dễ (hiểu|nắm bắt|theo dõi) (cho|đối với) (người|giáo viên|hội đồng)", "audience-leakage", "Nhắc đến người nghe"),
    (r"(hoàn thiện|hoàn hảo|chất lượng cao)", "instruction-leakage", "Tự đánh giá chất lượng"),
    (r"meets? (all|the) requirements?", "instruction-leakage", "Self-assessment"),
    (r"(concise|well-structured|fully addresses)", "instruction-leakage", "Self-assessment"),

    # --- structure narration ---------------------------------------------
    (r"\b(gồm|bao gồm|được chia thành)\s+\w+\s+(phần|chương|mục|nội dung) (chính|sau)", "self-description", "Tự mô tả cấu trúc"),
    (r"(sắp xếp|bố cục) (theo )?(trình tự|thứ tự) (logic|hợp lý|khoa học)", "self-description", "Tự mô tả cấu trúc"),
    (r"^\s*(sau đây|dưới đây|tiếp theo|phần tiếp theo)\s+(là|sẽ|chúng ta)", "filler", "Câu dẫn chỗ trống — đi thẳng vào nội dung"),
    (r"^\s*(như (đã )?(trình bày|nêu|đề cập)|quay lại phần|như chúng ta đã biết)", "filler", "Nhắc lại ý cũ"),
    (r"^\s*(in this (section|part)|the following (diagram|slide|table) (shows|illustrates|describes))", "filler", "Meta-narration"),
    (r"(sơ đồ|hình|bảng) (dưới đây|trên đây) (mô tả|trình bày|thể hiện)", "filler", "Mô tả sơ đồ bằng lời — hiển thị sơ đồ là đủ"),
    (r"(hệ thống|công trình|đề tài) (có|cung cấp) (nhiều|rất nhiều) (chức năng|tính năng) (quan trọng|hữu ích)", "filler", "Câu rỗng, không có thông tin"),

    # --- format-rule leakage ---------------------------------------------
    (r"mỗi (slide|trang|trang chiếu)", "instruction-leakage", "Quy tắc thiết kế lọt vào nội dung"),
    (r"tối đa \d+ (dòng|chữ|từ|gạch đầu dòng)", "instruction-leakage", "Quy tắc định dạng lọt vào nội dung"),
    (r"(hạn chế|không (dùng|sử dụng)) (mô tả|số liệu|chữ)", "instruction-leakage", "Lặp lại chỉ dẫn của người dùng"),
    (r"ưu tiên (sơ đồ|hình ảnh|bảng)", "instruction-leakage", "Quy tắc định dạng lọt vào nội dung"),
    (r"each slide (focuses|contains)", "instruction-leakage", "Format rule leakage"),

    # --- audience leakage -------------------------------------------------
    (r"(bài|buổi) (báo cáo|trình bày|thuyết trình) (dành|dùng) cho (giáo viên|hội đồng|lớp)", "audience-leakage", "Bối cảnh lọt vào nội dung"),
    (r"phù hợp với (buổi|đối tượng) (báo cáo|người nghe|giáo viên)", "audience-leakage", "Bối cảnh lọt vào nội dung"),
    (r"kính thưa (quý )?hội đồng", "audience-leakage", "Chỉ dùng khi thực sự bảo vệ trước hội đồng"),
    (r"optimized for the audience", "audience-leakage", "Audience leakage"),
]

COMPILED = [(re.compile(p, re.IGNORECASE), cat, note) for p, cat, note in PATTERNS]

SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+|\n{2,}")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
MIN_DUP_TOKENS = 6
WORD = re.compile(r"\w+", re.UNICODE)

STOP = set(
    "và của là các những cho với trong một được có để khi như này đó thì mà nên "
    "the a an of and for to in on with is are be this that it its".split()
)


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    return re.sub(r"[^\w\s]", " ", text)


def tokens(text: str) -> set[str]:
    return {w for w in WORD.findall(normalize(text)) if len(w) > 1 and w not in STOP}


def overlap(a: set[str], b: set[str]) -> float:
    """Containment coefficient: share of the smaller sentence's content covered.

    Chosen over Jaccard because the spec's own example pair ("Hệ thống quản lý
    lớp học, học phí..." vs "Giải pháp hỗ trợ quản lý lớp học, học phí...") only
    scores 0.41 on Jaccard but 0.64 on containment.
    """
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def iter_files(paths: list[str]) -> list[str]:
    out: list[str] = []
    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in files:
                    if os.path.splitext(f)[1].lower() in TEXT_EXT:
                        out.append(os.path.join(root, f))
        elif os.path.isfile(p):
            out.append(p)
        else:
            print(f"[warn] not found: {p}", file=sys.stderr)
    return sorted(out)


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def strip_markup(text: str) -> str:
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<br\s*/?>|</p>|</li>|</h[1-6]>|</tr>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return text


def scan_lines(text: str) -> list[dict]:
    findings: list[dict] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        for rx, cat, note in COMPILED:
            m = rx.search(line)
            if m:
                findings.append(
                    {
                        "line": lineno,
                        "category": cat,
                        "match": m.group(0),
                        "note": note,
                        "text": line[:200],
                    }
                )
    return findings


def scan_stats(text: str) -> list[dict]:
    findings: list[dict] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if re.search(r"\d+\s*%|tỷ lệ|tỉ lệ|\d+\s*/\s*\d+", line):
            if not re.search(r"(nguồn|theo|log|báo cáo|đo được|kết quả chạy|test)", line, re.I):
                findings.append(
                    {
                        "line": lineno,
                        "category": "stat-without-source",
                        "match": line[:80],
                        "note": "Số liệu cần truy được về nguồn — xác nhận hoặc xóa",
                        "text": line[:200],
                    }
                )
    return findings


def scan_duplicates(text: str, threshold: float, max_sentences: int = 4000) -> list[dict]:
    body = strip_markup(text)
    sents: list[tuple[int, str]] = []
    for lineno, raw in enumerate(body.splitlines(), 1):
        if not raw.strip() or HEADING.match(raw):
            continue
        line = raw.strip().lstrip("-*+>| ").strip()
        for part in SENT_SPLIT.split(line):
            clean = part.strip().strip("|").strip()
            # Very short lines (labels, diagram chains, slide titles) carry too
            # few content words for a meaningful comparison.
            if len(tokens(clean)) >= MIN_DUP_TOKENS:
                sents.append((lineno, clean))
        if len(sents) >= max_sentences:
            break

    findings: list[dict] = []
    seen_pairs: set[tuple[int, int]] = set()
    toks = [tokens(s) for _, s in sents]
    for i in range(len(sents)):
        for j in range(i + 1, len(sents)):
            shared = toks[i] & toks[j]
            score = overlap(toks[i], toks[j])
            # Require both a high containment ratio and at least 4 shared content
            # words, so short unrelated lines sharing a verb are not flagged.
            if score >= threshold and len(shared) >= 4 and (i, j) not in seen_pairs:
                seen_pairs.add((i, j))
                findings.append(
                    {
                        "line": sents[j][0],
                        "category": "semantic-duplicate",
                        "match": f"{score:.0%} trùng ý với dòng {sents[i][0]}",
                        "note": "Giữ một câu; câu còn lại phải mang thông tin khác",
                        "text": f"{sents[i][1][:110]}  ||  {sents[j][1][:110]}",
                    }
                )
    findings.sort(key=lambda f: f["line"])
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="Anti-Echo linter for text deliverables")
    ap.add_argument("paths", nargs="+", help="files or directories to scan")
    ap.add_argument("--lang", choices=["vi", "en", "all"], default="all")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of text")
    ap.add_argument("--threshold", type=float, default=0.6, help="duplicate containment ratio 0-1 (default 0.6)")
    ap.add_argument("--no-duplicates", action="store_true", help="skip semantic duplicate detection")
    ap.add_argument("--no-stats", action="store_true", help="skip numeric-claim review")
    ap.add_argument("--fail-on-findings", action="store_true", help="exit 1 when findings exist")
    args = ap.parse_args()

    files = iter_files(args.paths)
    if not files:
        print("[warn] no scannable files found", file=sys.stderr)
        return 2

    report: dict = {"files": [], "total": 0}
    for path in files:
        text = read_text(path)
        if path.lower().endswith((".html", ".htm")):
            text = strip_markup(text)
        findings = scan_lines(text)
        if not args.no_stats:
            findings += scan_stats(text)
        if not args.no_duplicates:
            findings += scan_duplicates(text, args.threshold)
        findings.sort(key=lambda f: (f["line"], f["category"]))
        report["files"].append({"path": path, "findings": findings})
        report["total"] += len(findings)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for entry in report["files"]:
            fs = entry["findings"]
            print(f"\n=== {entry['path']}  ({len(fs)} mục cần xem lại) ===")
            if not fs:
                print("  sạch")
                continue
            for f in fs:
                print(f"  L{f['line']:<5} [{f['category']}] {f['note']}")
                print(f"         → {f['text']}")
        print(f"\nTổng: {report['total']} mục cần xem lại trong {len(report['files'])} tệp.")
        print("Đây là danh sách rà soát, không phải phán quyết. Đọc ngữ cảnh trước khi xóa.")

    if args.fail_on_findings and report["total"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
