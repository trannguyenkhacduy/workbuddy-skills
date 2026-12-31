#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quet tho dau hieu van phong AI trong loi thoai video.

Dung:  python scan_ai_tells.py <file.txt|file.srt|->  [--json]

Chi la so lieu tho de chong bo sot, khong thay the viec doc loi thoai.
"""
import json
import re
import statistics
import sys
from pathlib import Path

PATTERNS = {
    "0.2 Mo dau sao rong": [
        r"bạn có biết", r"hãy tưởng tượng", r"trong thế giới ngày nay",
        r"không phải ai cũng biết", r"bạn đã bao giờ", r"xin chào (các )?bạn",
        r"chào mừng (các )?bạn",
    ],
    "A1 Cap doi lap sao": [
        r"không chỉ .{0,45} mà còn", r"không phải .{0,35} mà là",
        r"đây không chỉ là", r"chẳng những .{0,30} mà còn",
    ],
    "A2 Tu noi sach vo": [
        r"\btuy nhiên\b", r"\bhơn nữa\b", r"\bbên cạnh đó\b", r"\bngoài ra\b",
        r"\bdo đó\b", r"\bvì vậy\b", r"\btóm lại\b", r"\bnhìn chung\b",
        r"\bđáng chú ý là\b", r"\bđiều quan trọng (cần lưu ý )?là\b",
    ],
    "A3 Tinh tu rong / hype": [
        r"\btuyệt vời\b", r"\bđáng kinh ngạc\b", r"\bvô cùng\b", r"\bcực kỳ\b",
        r"\bthực sự\b", r"\bđột phá\b", r"\bthay đổi cuộc chơi\b", r"\bbùng nổ\b",
        r"\btoàn diện\b", r"\bnâng tầm\b", r"\bấn tượng\b",
    ],
    "A4 Tu AI-ese": [
        r"\bhành trình\b", r"\bbức tranh\b", r"\bchìa khóa\b", r"\bbí mật\b",
        r"\bsức mạnh\b", r"\bgiải pháp toàn diện\b", r"\btối ưu hóa\b",
        r"\blan tỏa\b", r"\btruyền cảm hứng\b", r"\bgiá trị cốt lõi\b",
        r"\bnền tảng vững chắc\b", r"\bmảnh ghép\b", r"\btrải nghiệm\b",
    ],
    "B1 Liet ke doi xung": [
        r"\bthứ nhất\b", r"\bthứ hai\b", r"\bthứ ba\b", r"\bđầu tiên\b",
        r"\btiếp theo\b", r"\bcuối cùng\b",
    ],
    "B4 Ket bai dao ly": [
        r"\btóm lại\b", r"\bhãy nhớ rằng\b", r"\bđừng quên rằng\b",
        r"\bchính là chìa khóa\b", r"\bbài học\b",
    ],
    "B5 CTA may moc": [
        r"\bđăng ký kênh\b", r"\blike\b", r"\bshare\b", r"\bsubscribe\b",
        r"\bđể lại bình luận\b", r"\btheo dõi kênh\b",
    ],
    "C2 Danh tu chung": [
        r"\bnhiều người\b", r"\bcác chuyên gia\b", r"\bmột nghiên cứu\b",
        r"\bxu hướng\b", r"\bcộng đồng mạng\b", r"\bai cũng biết\b",
    ],
}

PRESENCE = {
    "A5 Khau ngu (co = tot)": [
        r"\bnày\b", r"\bấy\b", r"\bthì\b", r"\bmà\b", r"\bchứ\b", r"\bnhỉ\b",
        r"\bnhé\b", r"\bkiểu\b", r"\bthật ra\b", r"\bđại khái\b", r"\bờ\b",
    ],
    "A6 Thai do (co = tot)": [
        r"\btôi nghĩ\b", r"\btheo tôi\b", r"\btôi cho rằng\b", r"\btôi ghét\b",
        r"\btệ nhất\b", r"\bdở\b", r"\bđáng lẽ\b", r"\bmình thấy\b",
    ],
}


def read_text(path: str) -> str:
    raw = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8", errors="ignore")
    raw = re.sub(r"^\d+\s*$", "", raw, flags=re.M)                 # so dong SRT
    raw = re.sub(r"\d{1,2}:\d{2}:\d{2}[.,]\d{3}\s*-->.*$", "", raw, flags=re.M)
    raw = re.sub(r"<[^>]+>", "", raw)
    return raw


def sentences(text: str):
    parts = re.split(r"(?<=[.!?…])\s+|\n+", text)
    return [p.strip() for p in parts if len(re.findall(r"\w+", p)) >= 2]


def wc(s: str) -> int:
    return len(re.findall(r"\w+", s, flags=re.U))


def scan(text: str):
    low = text.lower()
    res = {"hits": {}, "quotes": {}}
    for cat, pats in PATTERNS.items():
        found, quotes = 0, []
        for p in pats:
            for m in re.finditer(p, low):
                found += 1
                if len(quotes) < 2:
                    a, b = max(0, m.start() - 30), min(len(text), m.end() + 30)
                    quotes.append(text[a:b].replace("\n", " ").strip())
        res["hits"][cat] = found
        res["quotes"][cat] = quotes

    sents = sentences(text)
    lens = [wc(s) for s in sents] or [0]
    mean = statistics.mean(lens) if lens else 0
    sd = statistics.pstdev(lens) if len(lens) > 1 else 0
    run = best = 1
    for i in range(1, len(lens)):
        if abs(lens[i] - lens[i - 1]) <= 2:
            run += 1
            best = max(best, run)
        else:
            run = 1

    res["rhythm"] = {
        "so_cau": len(sents),
        "tu_moi_cau_trung_binh": round(mean, 1),
        "do_lech_chuan": round(sd, 1),
        "he_so_deu": round(sd / mean, 2) if mean else 0,
        "chuoi_cau_deu_dai_nhat": best,
        "so_cau_cut_duoi_7_chu": sum(1 for x in lens if x < 7),
    }
    stop = {"Tuy", "Hơn", "Ngoài", "Nhưng", "Như", "Hoặc", "Đây", "Không", "Chính",
            "Điều", "Chúng", "Các", "Một", "Trong", "Theo", "Sau", "Trước", "Trên",
            "Dưới", "Còn", "Rồi", "Và", "Để", "Tại", "Được", "Đang", "Nhìn", "Tóm"}
    nouns = [w for w in re.findall(r"(?<=[a-zà-ỹ]\s)([A-ZÀ-Ỹ][a-zà-ỹ]{2,})", text)
             if w not in stop]
    res["chi_tiet"] = {
        "so_con_so": len(re.findall(r"\d+", text)),
        "ten_rieng_giua_cau": len(nouns),
    }
    res["presence"] = {}
    for cat, pats in PRESENCE.items():
        res["presence"][cat] = sum(len(re.findall(p, low)) for p in pats)
    return res


def report(res):
    lines = ["== DIEM DANH (cang cao cang lo AI) =="]
    hit_cats = 0
    for cat, n in res["hits"].items():
        mark = "x" if n else "."
        hit_cats += 1 if n else 0
        lines.append(f"  [{mark}] {cat}: {n}")
        for q in res["quotes"][cat]:
            lines.append(f"        ...{q}...")
    lines.append("== DIEU NEN CO (cang thap cang lo AI) ==")
    for cat, n in res["presence"].items():
        lines.append(f"  [{'ok' if n else '!'}] {cat}: {n}")
    r = res["rhythm"]
    lines.append("== NHIP CAU ==")
    lines.append(f"  so cau: {r['so_cau']} | tu/cau TB: {r['tu_moi_cau_trung_binh']} | "
                 f"do lech chuan: {r['do_lech_chuan']} | he so deu: {r['he_so_deu']}")
    lines.append(f"  chuoi cau dai gan bang nhau dai nhat: {r['chuoi_cau_deu_dai_nhat']} "
                 f"| so cau cut (<7 chu): {r['so_cau_cut_duoi_7_chu']}")
    c = res["chi_tiet"]
    lines.append("== CHI TIET KIEM CHUNG DUOC ==")
    lines.append(f"  so con so: {c['so_con_so']} | ten rieng giua cau: {c['ten_rieng_giua_cau']}")
    lines.append("== UOC LUONG THO ==")
    flags = hit_cats + (1 if r["he_so_deu"] < 0.35 else 0) + (1 if c["so_con_so"] == 0 else 0)
    lines.append(f"  so tang co dau hieu: {flags}/11 -> muc lo ~ {min(10, flags + 2)}/10")
    return "\n".join(lines)


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    path = args[0] if args else "-"
    text = read_text(path)
    res = scan(text)
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(report(res))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()
