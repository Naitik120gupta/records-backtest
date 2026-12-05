"""records-backtest: test receipt field extraction against past records, today's process next to AI.

    python3 backtest.py                       # rules + both models, clean and degraded OCR
    python3 backtest.py --models openai/gpt-oss-20b --limit 10

Writes results/runs.jsonl (every prediction), results/report.md and results/failures.md.
Every LLM call is cached in .cache/, so a re-run costs nothing and gives the same numbers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import statistics
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent
FIELDS = ("total", "subtotal", "tax")
DEFAULT_MODELS = ("openai/gpt-oss-20b", "qwen/qwen3.8-27b")


# ── money normalisation ────────────────────────────────────────────────────────

def money(value: object) -> int | None:
    """'60.000', '60,000', 'Rp 60.000,00', '60000' -> 60000. Thousand separators vary by shop."""
    if isinstance(value, list):  # CORD sometimes stores one field as a list of identical strings
        value = value[0] if value else None
    if value is None:
        return None
    s = re.sub(r"[^\d.,-]", "", str(value))
    if not re.search(r"\d", s):
        return None
    s = re.sub(r"[.,]\d{2}$", "", s) if re.search(r"[.,]\d{3}[.,]\d{2}$", s) else s  # drop trailing cents
    digits = re.sub(r"\D", "", s)
    return int(digits) if digits else None


AMOUNT_REPAIR = str.maketrans({"O": "0", "o": "0", "l": "1", "I": "1", "S": "5", "B": "8", "b": "6"})


def repair_amount(value: object) -> object:
    """OCR swaps digits for look-alike letters ('28,O00'). Undo that inside an amount only:
    the value must already be mostly digits, so words are never rewritten."""
    if not isinstance(value, str):
        return value
    digits = sum(c.isdigit() for c in value)
    letters = sum(c in "OolISBb" for c in value)
    return value.translate(AMOUNT_REPAIR) if digits and digits >= letters else value


# ── degraded OCR (what a phone photo of a crumpled receipt gives you) ─────────

CONFUSE = {"0": "O", "1": "l", "5": "S", "8": "B", "6": "b"}


def degrade(text: str, seed: str) -> str:
    rng = random.Random(seed)
    lines = []
    for line in text.splitlines():
        if rng.random() < 0.03:
            continue  # a line lost to a fold or glare
        chars = [CONFUSE[c] if c in CONFUSE and rng.random() < 0.04 else c for c in line]
        line = "".join(chars)
        if rng.random() < 0.10:
            line = line.replace(" ", "", 1)  # two tokens run together
        lines.append(line)
    return "\n".join(lines)


# ── today's process: a rules extractor ─────────────────────────────────────────

NUM = r"-?\d[\d.,]*"


def last_number(line: str) -> str | None:
    found = re.findall(NUM, line)
    return found[-1] if found else None


def rules_extract(text: str) -> dict:
    out: dict = {f: None for f in FIELDS}
    for line in text.splitlines():
        low = line.lower()
        if re.search(r"sub\s*-?\s*total", low):
            out["subtotal"] = last_number(line) or out["subtotal"]
        elif re.search(r"\b(tax|ppn|pb1|pajak)\b", low):
            out["tax"] = last_number(line) or out["tax"]
        elif re.search(r"\btotal\b", low) and not re.search(r"item|qty|disc", low):
            out["total"] = last_number(line) or out["total"]
    return out


# ── AI: a hosted open-weight model via an OpenAI-compatible API ────────────────

SYSTEM = (
    "You extract fields from receipt OCR text. Return only JSON: "
    '{"total": str|null, "subtotal": str|null, "tax": str|null}. '
    "Copy each amount exactly as printed. total is the final amount payable; subtotal is the amount "
    "before tax/service; tax is the tax amount. Use null when the receipt does not print that field. "
    "Never compute a value that is not printed."
)


def _env() -> dict:
    env = dict(os.environ)
    path = os.environ.get("BACKTEST_ENV_FILE")
    if path and Path(path).exists():
        for line in Path(path).read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"'))
    return env


def llm_extract(model: str, text: str) -> tuple[dict, dict]:
    """Returns (fields, meta) where meta has latency_ms, tokens and cached."""
    key = hashlib.sha256(f"{model}\n{SYSTEM}\n{text}".encode()).hexdigest()[:24]
    cache = ROOT / ".cache" / f"{key}.json"
    if cache.exists():
        hit = json.loads(cache.read_text())
        return hit["fields"], {**hit["meta"], "cached": True}
    env = _env()
    body = {"model": model, "temperature": 0, "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]}
    for attempt in range(6):
        t0 = time.perf_counter()
        r = httpx.post(env.get("LLM_BASE_URL", "https://api.groq.com/openai/v1") + "/chat/completions",
                       headers={"Authorization": f"Bearer {env['GROQ_API_KEY']}"}, json=body, timeout=120)
        latency = (time.perf_counter() - t0) * 1000
        if r.status_code == 429:
            time.sleep(min(60, 2 ** attempt * 3))
            continue
        r.raise_for_status()
        data = r.json()
        content = data["choices"][0]["message"]["content"] or "{}"
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError:
            m = re.search(r"\{.*\}", content, re.S)
            parsed = json.loads(m.group(0)) if m else {}
        fields = {f: parsed.get(f) for f in FIELDS}
        meta = {"latency_ms": round(latency), "tokens": data.get("usage", {}).get("total_tokens", 0)}
        cache.parent.mkdir(exist_ok=True)
        cache.write_text(json.dumps({"fields": fields, "meta": meta}))
        return fields, {**meta, "cached": False}
    raise RuntimeError(f"{model}: rate limited after retries")


# ── scoring ─────────────────────────────────────────────────────────────────────

def judge(pred: object, truth: object) -> str:
    p, t = money(pred), money(truth)
    if t is None:
        return "ok" if p is None else "invented"  # printed nothing, extractor made something up
    if p is None:
        return "missed"
    return "ok" if p == t else "wrong"


def pct(n: int, d: int) -> str:
    return f"{100 * n / d:.0f}%" if d else "—"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="*", default=list(DEFAULT_MODELS))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--range", default="0:50", help="receipts to use, e.g. 0:50 (dev) or 50:100 (held out)")
    ap.add_argument("--out", default="results")
    args = ap.parse_args()

    receipts = [json.loads(l) for l in (ROOT / "data" / "receipts.jsonl").open()]
    fixes = json.loads((ROOT / "data" / "label_fixes.json").read_text())
    for rec in receipts:
        for field, fix in fixes.get(rec["id"], {}).items():
            rec["truth"][field] = fix["to"]
    start, end = (int(x) for x in args.range.split(":"))
    receipts = receipts[start:end]
    if args.limit:
        receipts = receipts[: args.limit]
    extractors = ["rules"] + args.models + [f"{m} + repair" for m in args.models]
    runs = []
    for variant in ("clean", "degraded"):
        for ex in extractors:
            for i, rec in enumerate(receipts, 1):
                text = rec["text"] if variant == "clean" else degrade(rec["text"], rec["id"])
                if ex.endswith(" + repair"):
                    base, _ = llm_extract(ex.removesuffix(" + repair"), text)
                    pred = {f: repair_amount(v) for f, v in base.items()}
                    meta = {"tokens": 0, "latency_ms": 0.0, "cached": True}
                elif ex == "rules":
                    t0 = time.perf_counter()
                    pred, meta = rules_extract(text), {"tokens": 0}
                    meta["latency_ms"] = round((time.perf_counter() - t0) * 1000, 2)
                else:
                    pred, meta = llm_extract(ex, text)
                verdicts = {f: judge(pred[f], rec["truth"][f]) for f in FIELDS}
                runs.append({"id": rec["id"], "variant": variant, "extractor": ex, "pred": pred,
                             "truth": rec["truth"], "verdicts": verdicts, **meta, "text": text})
                print(f"\r{variant:8} {ex:22} {i}/{len(receipts)}", end="", flush=True)
            print()
    out = ROOT / args.out
    out.mkdir(exist_ok=True)
    with (out / "runs.jsonl").open("w") as f:
        for r in runs:
            f.write(json.dumps({k: v for k, v in r.items() if k != "text"}) + "\n")
    write_report(runs, receipts, extractors, out)


def write_report(runs: list, receipts: list, extractors: list, out: Path) -> None:
    n = len(receipts)
    lines = ["# Receipt extraction backtest", "",
             f"{n} receipts from CORD-v2 (test split, CC BY 4.0). Fields: {', '.join(FIELDS)}. "
             "A field is correct when the amount matches after removing separators; when the receipt does not "
             "print a field, the correct answer is null. *Degraded* = the same OCR text with digit/letter "
             "confusions (0→O, 1→l, 5→S, 8→B), merged tokens and ~3% of lines lost.", ""]
    for variant in ("clean", "degraded"):
        lines += [f"## {variant.capitalize()} OCR", "",
                  "| Extractor | All 3 fields right | total | subtotal | tax | invented | p50 / p95 latency | tokens/receipt |",
                  "|---|---|---|---|---|---|---|---|"]
        for ex in extractors:
            rs = [r for r in runs if r["variant"] == variant and r["extractor"] == ex]
            allok = sum(all(v == "ok" for v in r["verdicts"].values()) for r in rs)
            per = {f: sum(r["verdicts"][f] == "ok" for r in rs) for f in FIELDS}
            inv = sum(v == "invented" for r in rs for v in r["verdicts"].values())
            lat = sorted(r["latency_ms"] for r in rs if not r.get("cached", False)) or sorted(r["latency_ms"] for r in rs)
            p50 = statistics.median(lat)
            p95 = lat[min(len(lat) - 1, int(0.95 * len(lat)))]
            tok = statistics.mean(r["tokens"] for r in rs)
            lat_s = f"{p50:.2f} / {p95:.2f} ms" if ex == "rules" else f"{p50 / 1000:.1f} / {p95 / 1000:.1f} s"
            if ex.endswith(" + repair"):
                lat_s, tok = "same model call", float("nan")
            lines.append(f"| {ex} | **{allok}/{n} ({pct(allok, n)})** | " + " | ".join(f"{per[f]}/{n}" for f in FIELDS)
                         + f" | {inv} | {lat_s} | {'—' if tok != tok else f'{tok:.0f}'} |")
        lines.append("")
    lines += ["Latency is wall-clock per API call from Ghaziabad, including network; cached calls are excluded. "
              "Cost = tokens/receipt × the provider's per-token price. "
              "*+ repair* = the same model output with look-alike letters inside amounts turned back into digits "
              "(O→0, l→1, S→5, B→8); no extra model call.", "",
              "See [failures.md](failures.md) for every miss."]
    (out / "report.md").write_text("\n".join(lines) + "\n")

    fl = ["# Every failure", "", "| Variant | Extractor | Receipt | Field | Verdict | Predicted | Truth |", "|---|---|---|---|---|---|---|"]
    for r in runs:
        for f, v in r["verdicts"].items():
            if v != "ok":
                fl.append(f"| {r['variant']} | {r['extractor']} | {r['id']} | {f} | {v} | `{r['pred'][f]}` | `{r['truth'][f]}` |")
    (out / "failures.md").write_text("\n".join(fl) + "\n")
    print((out / "report.md").read_text())


if __name__ == "__main__":
    main()
