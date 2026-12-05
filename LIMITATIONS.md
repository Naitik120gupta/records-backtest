# What broke

Everything here was found by reading the failures in `results/failures.md`, not guessed in advance.

## 1. The past records were wrong, and the model got blamed

The first run scored qwen3.8-27b at 45/50 on clean text. Reading its 5 failures:

- **One was my own scoring bug.** CORD stores one subtotal as a list (`['46.636', '46.636']`); the parser turned it into 4663646636.
- **One was a wrong label.** Receipt 037 prints `TOTAL 20.000`, but CORD has no total for it, so a correct answer counted as "invented". Corrected in `data/label_fixes.json`, with the reason.
- **Three are ambiguous and left as failures:** the only payable amount printed as `BAYAR CREDIT CARD 3,112,800` ("pay by credit card"); a total line OCR'd as `Sub Tofal` that CORD labels as the total; and a total inferred from a printed subtotal when no total is printed.

**Lesson for a client backtest:** when the AI and the historical records disagree, check the record first. Here 2 of 5 "AI errors" were errors in the answer key or the harness. Only one label was corrected, and only where the receipt prints the value. The held-out 50 were not audited at all.

## 2. Look-alike characters in amounts

On degraded OCR, most model failures were amounts copied faithfully with a letter inside: `28,O00`, `28.l82`, `1O,091`. The prompt says "copy exactly as printed", and the models did. A 10-line post-processor (`repair_amount`) maps O→0, l→1, S→5, B→8 only inside values that are mostly digits. It was designed on receipts 0–49, then checked on the untouched 50–99:

| qwen3.8-27b, degraded OCR | receipts 0–49 (dev) | receipts 50–99 (held out) |
|---|---|---|
| model output as is | 32/50 | 36/50 |
| + repair | 44/50 | 44/50 |

## 3. Local vocabulary

gpt-oss-20b missed the tax on 4 of the first 50 clean receipts, and on all 4 the tax line reads `PB1` (the Indonesian restaurant tax), for example `PB1 (10%) 2,864`. The model did not treat it as tax; qwen did. An Indian client's records would have the same problem with `CGST`, `SGST`, `IGST`, `cess` and round-off lines. A deployment needs the client's own field vocabulary in the prompt and in the test set.

## 4. Merged tokens

`ITEMS: 13 561,800` (item count, then subtotal) came back from gpt-oss-20b as a subtotal of `13 561,800`. Degraded text merges tokens more often, and no character repair fixes that.

## 5. What the rules baseline shows

The rules extractor ("today's process": keyword lines plus the last number on the line) is instant and never invents a value, but misses 10 of 50 subtotals on clean text because shops write `SUB TOTAL`, `Sub Tofal`, `ITEMS:` and so on. It falls to 36–40% on degraded text, because its number pattern stops at the first letter.

## Not covered

- **Degraded OCR is simulated.** These are deterministic character confusions on human-checked OCR, not real phone photos. A real test needs the client's own scans and OCR engine.
- **Indonesian retail receipts, not Indian invoices.** CORD is the best public set with labels; formats, taxes and languages differ.
- **Only three money fields**, no line items, dates or vendor names.
- **Hosted models only.** Both are open-weight, so the same test could run on-premises with a local server; latency would then depend on the client's hardware.
- **No cost in rupees.** Tokens per receipt are reported; multiply by the provider's current price.
