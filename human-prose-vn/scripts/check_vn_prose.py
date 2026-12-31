#!/usr/bin/env python3
"""Kiem tra nhanh dau hieu van AI, caption ky thuat kho cung, cau roi rac tren van ban tieng Viet.

Cach dung:
  python check_vn_prose.py <file.txt> [<file2.txt>]
  python check_vn_prose.py --text "Doan van can kiem tra"

Khong dung thu vien ngoai (chi stdlib). Exit code 1 neu phat hien diem can sua.
"""
import re
import sys

AI_CLICHES = [
    r"trong thời đại số hóa",
    r"trong bối cảnh\s+[^.\n]{1,30}\s+(hiện nay|ngày nay)",
    r"không thể phủ nhận rằng",
    r"không thể bàn cãi rằng",
    r"đóng vai trò (then chốt|quan trọng|không thể thiếu)",
    r"mở ra (vô vàn|nhiều|hàng loạt) cơ hội",
    r"tối ưu hóa",
    r"trải nghiệm (tối ưu|liền mạch)",
    r"giải pháp toàn diện",
    r"bên cạnh những ưu điểm",
    r"cũng không tránh khỏi (một số|những) hạn chế",
    r"hãy cùng nhau",
    r"tạo ra làn sóng",
    r"nâng tầm",
    r"bứt phá",
]

# Tu tieng Anh ky thuat de bi dung thay tu Viet tu nhien khi khong can thiet
ANGLO_TECH = [
    r"\bmodules?\b",
    r"\bworkflow(s)?\b",
    r"\bpipeline(s)?\b",
    r"\binsights?\b",
    r"\bchecklists?\b",
    r"\bfeatures?\b",
]

# Nhan caption kho cung: **Nhan:** hoac "Buoc/Phan/Thanh phan n:" dung dau dong hoac doan
STIFF_CAPTION = re.compile(
    r"(?:^|\n|\*\*)\s*(?:\*\*)?(?:[Bb]ước|[Pp]hần|[Tt]hành phần|[Ll]ý do|[Đđ]iểm (?:mạnh|yếu)|[Ll]ợi ích|[Hh]ạn chế)\s+\d+\s*[:\-]"
)


ACADEMIC_TRANSLATIONESE = [
    r"việc thực hiện (việc )",
    r"việc (tiến hành|sử dụng) (việc )",
    r"thông qua việc",
    r"đối với việc",
    r"một cách (tích cực|đáng kể|chủ động|hiệu quả|liền mạch)",
    r"được tiến hành (bởi|để)",
]

ACADEMIC_VAGUE = [
    r"rất nhiều",
    r"khá nhiều",
    r"rất lớn",
    r"khá lớn",
]

ACADEMIC_OVERCLAIM = [
    r"chứng (minh|tỏ) (rằng|được rằng|là)",
    r"hoàn toàn (do|là nguyên nhân)",
    r"bắt buộc phải nhận thấy rằng",
    r"ai cũng phải thừa nhận",
]

CAUSAL_HINT = re.compile(r"(gây ra|dẫn đến|là nguyên nhân của)", re.I)
HEDGED_NEARBY = re.compile(r"(liên quan|tương quan|có thể|khả năng|giả thuyết)", re.I)

METAPHOR_HINTS = [
    r"như một (?:chiếc|con|cánh|ngôi|dòng|bức|vũ trụ|hành tinh|ngọn|con đường)",
    r"như thể",
    r"chẳng khác gì",
    r"giống như một",
    r"như (?:một|những)\s+(?:ngôi sao|ngọn hải đăng|chiếc chìa khóa|bức tranh|dòng sông|nhịp đập|sợi dây|bàn đạp|tấm gương)",
]


def split_sentences(paragraph: str):
    parts = re.split(r"(?<=[.!?…])\s+", paragraph.strip())
    return [p for p in parts if p]


def check_text(text: str, label: str = "<stdin>", academic: bool = False):
    issues = []
    lines = text.splitlines()

    for idx, line in enumerate(lines, 1):
        low = line.lower()
        for pat in AI_CLICHES:
            if re.search(pat, low):
                issues.append(f"[Mùi AI / sáo ngữ] dòng {idx}: khớp mẫu '{pat}' → viết lại cụ thể, bỏ lối nói chung chung.")
        for pat in ANGLO_TECH:
            if re.search(pat, low):
                issues.append(f"[Kỹ thuật Anh / nhãn cứng] dòng {idx}: có '{pat}' — cân nhắc 'thành phần', 'quy trình', 'chuỗi công đoạn' nếu không phải tài liệu phần mềm bắt buộc.")
        if STIFF_CAPTION.search(line):
            issues.append(f"[Caption khô cứng] dòng {idx}: nhãn kiểu 'Bước/Phần 1:' — thay bằng câu dẫn chuyển mạch tự nhiên.")
        if academic:
            for pat in ACADEMIC_TRANSLATIONESE:
                if re.search(pat, low):
                    issues.append(f"[Văn dịch / danh từ hóa thừa] dòng {idx}: khớp '{pat}' — rút gọn thành động từ trực tiếp (vd: 'phân tích dữ liệu', 'bằng phép đo').")
            for pat in ACADEMIC_VAGUE:
                if re.search(pat, low):
                    issues.append(f"[Lượng từ mơ hồ trong văn khoa học] dòng {idx}: khớp '{pat}' — thay bằng số liệu, phần trăm hoặc phạm vi cụ thể.")
            for pat in ACADEMIC_OVERCLAIM:
                if re.search(pat, low):
                    issues.append(f"[Khẳng định vượt mức bằng chứng] dòng {idx}: khớp '{pat}' — hạ xuống bậc suy luận ('cho thấy', 'gợi ý rằng', 'có thể').")
            if CAUSAL_HINT.search(line) and not HEDGED_NEARBY.search(line) and ("p<" in low or "p =" in low or "cắt ngang" in low):
                issues.append(f"[Tương quan có thể bị viết thành nhân quả] dòng {idx}: kiểm tra lại 'gây ra/dẫn đến' khi dữ liệu chỉ là quan sát/cắt ngang.")
        # Bold scattered excessively in prose line
        bold_count = line.count("**") // 2
        if bold_count >= 2 and not line.lstrip().startswith("#"):
            issues.append(f"[Bôi đậm rải rác] dòng {idx}: {bold_count} cụm in đậm trong một dòng văn.")

    # Paragraph-level rhythm & metaphor density checks (skip pure lists/headings)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n|\n(?=\S)", text) if p.strip()]
    for p in paragraphs:
        if p.startswith(("#", "|")) or p.lstrip().startswith(("- ", "* ")):
            continue
        sents = split_sentences(p)
        if len(sents) >= 3:
            lens = [len(s.split()) for s in sents]
            # Choppy disconnected short sentences
            if any(all(x <= 12 for x in lens[i:i+3]) for i in range(len(lens) - 2)) or all(l <= 11 for l in lens):
                joined = " ".join(sents[:4])
                issues.append(
                    f"[Câu rời rạc / độ dài đều] đoạn bắt đầu '{p[:45]}...': {len(sents)} câu ngắn liên tiếp ({lens} chữ) — nối bằng quan hệ từ và lời dẫn."
                )
            # Monotonous uniform length (AI robot cadence)
            elif max(lens) - min(lens) <= 4 and all(l >= 10 for l in lens) and len(sents) >= 3:
                issues.append(
                    f"[Nhịp câu đều đặn như máy] đoạn bắt đầu '{p[:45]}...': các câu cùng độ dài {lens} — thêm câu ngắn chốt hoặc mệnh đề phụ."
                )
            # Repeated identical subject openings
            first_words = [re.findall(r"[\wÀ-ỹ]+", s)[:2] for s in sents]
            bigrams = [" ".join(w).lower() for w in first_words if len(w) >= 2]
            if len(bigrams) >= 3 and len(set(bigrams)) == 1:
                issues.append(
                    f"[Lặp chủ ngữ mở câu] đoạn bắt đầu '{p[:45]}...': mở câu lặp '{bigrams[0]}' — dùng đại từ chỉ thay hoặc lời dẫn."
                )

        low_p = p.lower()
        m_count = sum(len(re.findall(pat, low_p)) for pat in METAPHOR_HINTS)
        if m_count >= 3:
            issues.append(
                f"[Ẩn dụ/so sánh dồn dặc] đoạn bắt đầu '{p[:45]}...': ~{m_count} biện pháp so sánh trong một đoạn — giảm còn 1 hình ảnh chính để tránh lạc đề."
            )

    print(f"=== {label}: {len(issues)} diem can soat ===")
    for issue in issues:
        print(" -", issue)
    return 1 if issues else 0


def main():
    raw_args = sys.argv[1:]
    academic = "--academic" in raw_args
    args = [a for a in raw_args if a != "--academic"]
    if not args:
        print(__doc__)
        return 0
    exit_code = 0
    if args[0] == "--text":
        exit_code |= check_text(" ".join(args[1:]), "--text", academic=academic)
    else:
        for path in args:
            with open(path, "r", encoding="utf-8") as f:
                exit_code |= check_text(f.read(), path, academic=academic)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
