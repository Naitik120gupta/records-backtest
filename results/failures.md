# Every failure

| Variant | Extractor | Receipt | Field | Verdict | Predicted | Truth |
|---|---|---|---|---|---|---|
| clean | rules | cord-test-000 | total | missed | `None` | `60.000` |
| clean | rules | cord-test-004 | subtotal | missed | `None` | `194,000` |
| clean | rules | cord-test-005 | subtotal | missed | `None` | `28.182` |
| clean | rules | cord-test-005 | tax | missed | `None` | `2.818` |
| clean | rules | cord-test-009 | subtotal | missed | `None` | `36000` |
| clean | rules | cord-test-012 | total | wrong | `0` | `120,000` |
| clean | rules | cord-test-013 | subtotal | missed | `None` | `['46.636', '46.636']` |
| clean | rules | cord-test-018 | total | missed | `None` | `156000` |
| clean | rules | cord-test-019 | total | missed | `None` | `176000` |
| clean | rules | cord-test-019 | subtotal | missed | `None` | `160000` |
| clean | rules | cord-test-028 | tax | missed | `None` | `38,745` |
| clean | rules | cord-test-029 | total | wrong | `132,636` | `145,900` |
| clean | rules | cord-test-029 | subtotal | missed | `None` | `132,636` |
| clean | rules | cord-test-031 | subtotal | missed | `None` | `85,500` |
| clean | rules | cord-test-032 | total | missed | `None` | `24.000` |
| clean | rules | cord-test-033 | subtotal | missed | `None` | `117,500` |
| clean | rules | cord-test-036 | subtotal | missed | `None` | `40,000` |
| clean | rules | cord-test-038 | subtotal | missed | `None` | `561,800` |
| clean | rules | cord-test-042 | tax | missed | `None` | `1,500` |
| clean | rules | cord-test-047 | total | wrong | `3` | `63,000.00` |
| clean | rules | cord-test-049 | total | missed | `None` | `23,000` |
| clean | openai/gpt-oss-20b | cord-test-009 | total | invented | `36000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-011 | subtotal | invented | `230,000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-014 | tax | missed | `None` | `25,585` |
| clean | openai/gpt-oss-20b | cord-test-018 | subtotal | invented | `156000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-030 | tax | missed | `None` | `2,864` |
| clean | openai/gpt-oss-20b | cord-test-038 | subtotal | wrong | `13 561,800` | `561,800` |
| clean | openai/gpt-oss-20b | cord-test-038 | tax | missed | `None` | `60,394` |
| clean | openai/gpt-oss-20b | cord-test-039 | total | invented | `3,112,800` | `None` |
| clean | openai/gpt-oss-20b | cord-test-048 | tax | missed | `None` | `2,272` |
| clean | qwen/qwen3.8-27b | cord-test-009 | total | invented | `36000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-018 | subtotal | invented | `156000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-039 | total | invented | `3,112,800` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-009 | total | invented | `36000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-011 | subtotal | invented | `230,000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-014 | tax | missed | `None` | `25,585` |
| clean | openai/gpt-oss-20b + repair | cord-test-018 | subtotal | invented | `156000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-030 | tax | missed | `None` | `2,864` |
| clean | openai/gpt-oss-20b + repair | cord-test-038 | subtotal | wrong | `13 561,800` | `561,800` |
| clean | openai/gpt-oss-20b + repair | cord-test-038 | tax | missed | `None` | `60,394` |
| clean | openai/gpt-oss-20b + repair | cord-test-039 | total | invented | `3,112,800` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-048 | tax | missed | `None` | `2,272` |
| clean | qwen/qwen3.8-27b + repair | cord-test-009 | total | invented | `36000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-018 | subtotal | invented | `156000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-039 | total | invented | `3,112,800` | `None` |
| degraded | rules | cord-test-000 | total | missed | `None` | `60.000` |
| degraded | rules | cord-test-001 | total | missed | `None` | `91000` |
| degraded | rules | cord-test-002 | total | wrong | `00` | `28,000` |
| degraded | rules | cord-test-002 | subtotal | wrong | `00` | `28,000` |
| degraded | rules | cord-test-004 | subtotal | missed | `None` | `194,000` |
| degraded | rules | cord-test-005 | subtotal | missed | `None` | `28.182` |
| degraded | rules | cord-test-005 | tax | missed | `None` | `2.818` |
| degraded | rules | cord-test-007 | tax | wrong | `091` | `10,091` |
| degraded | rules | cord-test-008 | total | wrong | `0` | `50,000` |
| degraded | rules | cord-test-009 | subtotal | missed | `None` | `36000` |
| degraded | rules | cord-test-012 | total | wrong | `0` | `120,000` |
| degraded | rules | cord-test-013 | subtotal | missed | `None` | `['46.636', '46.636']` |
| degraded | rules | cord-test-013 | tax | missed | `None` | `4.664` |
| degraded | rules | cord-test-016 | subtotal | missed | `None` | `63,636` |
| degraded | rules | cord-test-017 | subtotal | wrong | `000` | `91,000` |
| degraded | rules | cord-test-018 | total | missed | `None` | `156000` |
| degraded | rules | cord-test-019 | total | missed | `None` | `176000` |
| degraded | rules | cord-test-019 | subtotal | missed | `None` | `160000` |
| degraded | rules | cord-test-019 | tax | missed | `None` | `16000` |
| degraded | rules | cord-test-020 | total | wrong | `9` | `377,859` |
| degraded | rules | cord-test-022 | total | wrong | `0` | `40,000` |
| degraded | rules | cord-test-025 | total | missed | `None` | `43,000` |
| degraded | rules | cord-test-028 | tax | missed | `None` | `38,745` |
| degraded | rules | cord-test-029 | total | wrong | `132,636` | `145,900` |
| degraded | rules | cord-test-029 | subtotal | missed | `None` | `132,636` |
| degraded | rules | cord-test-029 | tax | missed | `None` | `13,264` |
| degraded | rules | cord-test-030 | tax | missed | `None` | `2,864` |
| degraded | rules | cord-test-031 | subtotal | missed | `None` | `85,500` |
| degraded | rules | cord-test-032 | total | missed | `None` | `24.000` |
| degraded | rules | cord-test-033 | subtotal | missed | `None` | `117,500` |
| degraded | rules | cord-test-036 | subtotal | missed | `None` | `40,000` |
| degraded | rules | cord-test-037 | total | wrong | `00` | `20.000` |
| degraded | rules | cord-test-038 | subtotal | missed | `None` | `561,800` |
| degraded | rules | cord-test-042 | total | missed | `None` | `16,500` |
| degraded | rules | cord-test-042 | tax | missed | `None` | `1,500` |
| degraded | rules | cord-test-043 | subtotal | wrong | `5000.00` | `Rp 165000.00` |
| degraded | rules | cord-test-043 | tax | missed | `None` | `Rp 15000.00` |
| degraded | rules | cord-test-047 | total | wrong | `3` | `63,000.00` |
| degraded | rules | cord-test-049 | total | missed | `None` | `23,000` |
| degraded | openai/gpt-oss-20b | cord-test-002 | total | wrong | `28,O00` | `28,000` |
| degraded | openai/gpt-oss-20b | cord-test-002 | subtotal | wrong | `28,O00` | `28,000` |
| degraded | openai/gpt-oss-20b | cord-test-005 | subtotal | wrong | `28.l82` | `28.182` |
| degraded | openai/gpt-oss-20b | cord-test-007 | tax | wrong | `1O,091` | `10,091` |
| degraded | openai/gpt-oss-20b | cord-test-008 | total | wrong | `50,O0O` | `50,000` |
| degraded | openai/gpt-oss-20b | cord-test-009 | total | invented | `50000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-012 | tax | invented | `0` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-014 | tax | missed | `None` | `25,585` |
| degraded | openai/gpt-oss-20b | cord-test-016 | subtotal | missed | `None` | `63,636` |
| degraded | openai/gpt-oss-20b | cord-test-016 | tax | missed | `None` | `6,364` |
| degraded | openai/gpt-oss-20b | cord-test-017 | subtotal | wrong | `9l,000` | `91,000` |
| degraded | openai/gpt-oss-20b | cord-test-018 | subtotal | invented | `156000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-020 | total | wrong | `377,8S9` | `377,859` |
| degraded | openai/gpt-oss-20b | cord-test-022 | total | wrong | `40,0O0` | `40,000` |
| degraded | openai/gpt-oss-20b | cord-test-030 | tax | missed | `None` | `2,864` |
| degraded | openai/gpt-oss-20b | cord-test-031 | subtotal | wrong | `85,S00` | `85,500` |
| degraded | openai/gpt-oss-20b | cord-test-033 | subtotal | wrong | `117,5O0` | `117,500` |
| degraded | openai/gpt-oss-20b | cord-test-036 | subtotal | missed | `None` | `40,000` |
| degraded | openai/gpt-oss-20b | cord-test-037 | total | wrong | `2O.00O` | `20.000` |
| degraded | openai/gpt-oss-20b | cord-test-038 | tax | missed | `None` | `60,394` |
| degraded | openai/gpt-oss-20b | cord-test-039 | total | invented | `3,112,800` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-040 | subtotal | invented | `68,000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-041 | tax | invented | `48982.68` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-043 | subtotal | wrong | `Rp 1b5000.00` | `Rp 165000.00` |
| degraded | openai/gpt-oss-20b | cord-test-048 | tax | missed | `None` | `2,272` |
| degraded | qwen/qwen3.8-27b | cord-test-002 | total | wrong | `28,O00` | `28,000` |
| degraded | qwen/qwen3.8-27b | cord-test-002 | subtotal | wrong | `28,O00` | `28,000` |
| degraded | qwen/qwen3.8-27b | cord-test-005 | subtotal | wrong | `28.l82` | `28.182` |
| degraded | qwen/qwen3.8-27b | cord-test-007 | tax | wrong | `1O,091` | `10,091` |
| degraded | qwen/qwen3.8-27b | cord-test-008 | total | wrong | `50,O0O` | `50,000` |
| degraded | qwen/qwen3.8-27b | cord-test-009 | total | invented | `36000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-016 | subtotal | missed | `None` | `63,636` |
| degraded | qwen/qwen3.8-27b | cord-test-017 | subtotal | wrong | `9l,000` | `91,000` |
| degraded | qwen/qwen3.8-27b | cord-test-018 | subtotal | invented | `156000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-020 | total | wrong | `377,8S9` | `377,859` |
| degraded | qwen/qwen3.8-27b | cord-test-022 | total | wrong | `40,0O0` | `40,000` |
| degraded | qwen/qwen3.8-27b | cord-test-030 | tax | missed | `None` | `2,864` |
| degraded | qwen/qwen3.8-27b | cord-test-031 | subtotal | wrong | `85,S00` | `85,500` |
| degraded | qwen/qwen3.8-27b | cord-test-033 | subtotal | wrong | `117,5O0` | `117,500` |
| degraded | qwen/qwen3.8-27b | cord-test-037 | total | wrong | `2O.00O` | `20.000` |
| degraded | qwen/qwen3.8-27b | cord-test-039 | total | invented | `3,112,800` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-043 | subtotal | wrong | `Rp 1b5000.00` | `Rp 165000.00` |
| degraded | qwen/qwen3.8-27b | cord-test-047 | total | wrong | `63,000.0O` | `63,000.00` |
| degraded | qwen/qwen3.8-27b | cord-test-048 | tax | missed | `None` | `2,272` |
| degraded | openai/gpt-oss-20b + repair | cord-test-009 | total | invented | `50000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-012 | tax | invented | `0` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-014 | tax | missed | `None` | `25,585` |
| degraded | openai/gpt-oss-20b + repair | cord-test-016 | subtotal | missed | `None` | `63,636` |
| degraded | openai/gpt-oss-20b + repair | cord-test-016 | tax | missed | `None` | `6,364` |
| degraded | openai/gpt-oss-20b + repair | cord-test-018 | subtotal | invented | `156000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-030 | tax | missed | `None` | `2,864` |
| degraded | openai/gpt-oss-20b + repair | cord-test-036 | subtotal | missed | `None` | `40,000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-038 | tax | missed | `None` | `60,394` |
| degraded | openai/gpt-oss-20b + repair | cord-test-039 | total | invented | `3,112,800` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-040 | subtotal | invented | `68,000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-041 | tax | invented | `48982.68` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-048 | tax | missed | `None` | `2,272` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-009 | total | invented | `36000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-016 | subtotal | missed | `None` | `63,636` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-018 | subtotal | invented | `156000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-030 | tax | missed | `None` | `2,864` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-039 | total | invented | `3,112,800` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-048 | tax | missed | `None` | `2,272` |
