"""Fetch CORD-v2 test receipts (CC BY 4.0) and turn each into (OCR text, ground-truth fields).

The OCR text is rebuilt from CORD's word boxes: words with the same row_id form a line, lines are
ordered top to bottom, words left to right. This is human-checked OCR, i.e. the best case; the
backtest also runs a degraded copy to show what real scans do.
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

URL = "https://datasets-server.huggingface.co/rows?dataset=naver-clova-ix/cord-v2&config=default&split=test&offset={o}&length={n}"
OUT = Path(__file__).resolve().parent.parent / "data" / "receipts.jsonl"


def ocr_text(gt: dict) -> str:
    rows: dict[int, list[tuple[float, float, str]]] = {}
    for line in gt["valid_line"]:
        for w in line["words"]:
            q = w["quad"]
            rows.setdefault(w["row_id"], []).append((min(q["y1"], q["y2"]), min(q["x1"], q["x4"]), w["text"]))
    ordered = sorted(rows.values(), key=lambda ws: sum(y for y, _, _ in ws) / len(ws))
    return "\n".join(" ".join(t for _, _, t in sorted(ws, key=lambda w: w[1])) for ws in ordered)


def fields(gt_parse: dict) -> dict:
    menu = gt_parse.get("menu", [])
    items = menu if isinstance(menu, list) else [menu]
    sub = gt_parse.get("sub_total", {}) or {}
    tot = gt_parse.get("total", {}) or {}
    if isinstance(sub, list): sub = sub[0]
    if isinstance(tot, list): tot = tot[0]
    return {
        "total": tot.get("total_price"),
        "subtotal": sub.get("subtotal_price"),
        "tax": sub.get("tax_price"),
        "n_items": len([i for i in items if isinstance(i, dict) and i.get("nm")]),
    }


def main(n: int) -> None:
    rows = []
    for offset in range(0, n, 25):
        with urllib.request.urlopen(URL.format(o=offset, n=min(25, n - offset)), timeout=60) as r:
            rows += json.load(r)["rows"]
        time.sleep(1)
    with OUT.open("w") as f:
        for r in rows:
            gt = json.loads(r["row"]["ground_truth"])
            f.write(json.dumps({"id": f"cord-test-{r['row_idx']:03d}", "text": ocr_text(gt),
                                "truth": fields(gt["gt_parse"])}) + "\n")
    print(f"{len(rows)} receipts -> {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 50)
