# Every failure

| Variant | Extractor | Receipt | Field | Verdict | Predicted | Truth |
|---|---|---|---|---|---|---|
| clean | rules | cord-test-050 | subtotal | missed | `None` | `17,727` |
| clean | rules | cord-test-051 | subtotal | missed | `None` | `303,646` |
| clean | rules | cord-test-052 | total | missed | `None` | `40.000` |
| clean | rules | cord-test-056 | total | missed | `None` | `8,999` |
| clean | rules | cord-test-066 | tax | missed | `None` | `3,636` |
| clean | rules | cord-test-070 | total | missed | `None` | `1,565,938` |
| clean | rules | cord-test-071 | total | missed | `None` | `198000` |
| clean | rules | cord-test-072 | tax | wrong | `1` | `1,591` |
| clean | rules | cord-test-073 | total | missed | `None` | `22.000` |
| clean | rules | cord-test-074 | subtotal | missed | `None` | `278,000` |
| clean | rules | cord-test-079 | total | missed | `None` | `22.000` |
| clean | rules | cord-test-086 | total | missed | `None` | `22,000` |
| clean | rules | cord-test-089 | subtotal | missed | `None` | `40,000` |
| clean | rules | cord-test-091 | total | missed | `None` | `21.000` |
| clean | rules | cord-test-092 | total | missed | `None` | `240.000` |
| clean | rules | cord-test-095 | subtotal | missed | `None` | `56,181` |
| clean | rules | cord-test-096 | total | missed | `None` | `41,000` |
| clean | rules | cord-test-096 | subtotal | missed | `None` | `41,000` |
| clean | rules | cord-test-098 | subtotal | missed | `None` | `215,000` |
| clean | rules | cord-test-099 | tax | wrong | `0` | `['6,818', '0']` |
| clean | openai/gpt-oss-20b | cord-test-050 | tax | missed | `None` | `1,773` |
| clean | openai/gpt-oss-20b | cord-test-057 | total | invented | `42,000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-071 | subtotal | invented | `198000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-072 | tax | missed | `None` | `1,591` |
| clean | openai/gpt-oss-20b | cord-test-076 | total | invented | `110000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-079 | subtotal | invented | `22.000` | `None` |
| clean | openai/gpt-oss-20b | cord-test-089 | subtotal | missed | `None` | `40,000` |
| clean | openai/gpt-oss-20b | cord-test-096 | tax | invented | `0` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-057 | total | invented | `42,000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-071 | subtotal | invented | `198000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-073 | subtotal | invented | `22.000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-076 | total | invented | `110000` | `None` |
| clean | qwen/qwen3.8-27b | cord-test-079 | subtotal | invented | `22.000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-050 | tax | missed | `None` | `1,773` |
| clean | openai/gpt-oss-20b + repair | cord-test-057 | total | invented | `42,000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-071 | subtotal | invented | `198000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-072 | tax | missed | `None` | `1,591` |
| clean | openai/gpt-oss-20b + repair | cord-test-076 | total | invented | `110000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-079 | subtotal | invented | `22.000` | `None` |
| clean | openai/gpt-oss-20b + repair | cord-test-089 | subtotal | missed | `None` | `40,000` |
| clean | openai/gpt-oss-20b + repair | cord-test-096 | tax | invented | `0` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-057 | total | invented | `42,000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-071 | subtotal | invented | `198000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-073 | subtotal | invented | `22.000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-076 | total | invented | `110000` | `None` |
| clean | qwen/qwen3.8-27b + repair | cord-test-079 | subtotal | invented | `22.000` | `None` |
| degraded | rules | cord-test-050 | subtotal | missed | `None` | `17,727` |
| degraded | rules | cord-test-051 | subtotal | missed | `None` | `303,646` |
| degraded | rules | cord-test-052 | total | missed | `None` | `40.000` |
| degraded | rules | cord-test-053 | total | wrong | `123.58` | `123.585` |
| degraded | rules | cord-test-056 | total | missed | `None` | `8,999` |
| degraded | rules | cord-test-059 | tax | missed | `None` | `61,849` |
| degraded | rules | cord-test-060 | total | wrong | `250` | `26.250` |
| degraded | rules | cord-test-063 | subtotal | missed | `None` | `57.000` |
| degraded | rules | cord-test-065 | total | missed | `None` | `13.000` |
| degraded | rules | cord-test-066 | tax | missed | `None` | `3,636` |
| degraded | rules | cord-test-068 | total | wrong | `0` | `20,000` |
| degraded | rules | cord-test-070 | total | missed | `None` | `1,565,938` |
| degraded | rules | cord-test-070 | subtotal | wrong | `00` | `1,343,000` |
| degraded | rules | cord-test-071 | total | missed | `None` | `198000` |
| degraded | rules | cord-test-072 | subtotal | wrong | `9` | `15,909` |
| degraded | rules | cord-test-072 | tax | wrong | `1` | `1,591` |
| degraded | rules | cord-test-073 | total | missed | `None` | `22.000` |
| degraded | rules | cord-test-074 | subtotal | missed | `None` | `278,000` |
| degraded | rules | cord-test-077 | total | wrong | `00` | `17,000` |
| degraded | rules | cord-test-079 | total | missed | `None` | `22.000` |
| degraded | rules | cord-test-080 | total | missed | `None` | `25.000` |
| degraded | rules | cord-test-082 | total | wrong | `00` | `385,000` |
| degraded | rules | cord-test-083 | tax | missed | `None` | `2,091` |
| degraded | rules | cord-test-084 | total | missed | `None` | `Rp 39.600` |
| degraded | rules | cord-test-086 | total | missed | `None` | `22,000` |
| degraded | rules | cord-test-086 | subtotal | wrong | `00` | `22,000` |
| degraded | rules | cord-test-087 | tax | missed | `None` | `3,650` |
| degraded | rules | cord-test-089 | subtotal | missed | `None` | `40,000` |
| degraded | rules | cord-test-091 | total | missed | `None` | `21.000` |
| degraded | rules | cord-test-092 | total | missed | `None` | `240.000` |
| degraded | rules | cord-test-093 | total | missed | `None` | `17,999` |
| degraded | rules | cord-test-095 | subtotal | missed | `None` | `56,181` |
| degraded | rules | cord-test-096 | total | missed | `None` | `41,000` |
| degraded | rules | cord-test-096 | subtotal | missed | `None` | `41,000` |
| degraded | rules | cord-test-098 | subtotal | missed | `None` | `215,000` |
| degraded | rules | cord-test-099 | tax | wrong | `0` | `['6,818', '0']` |
| degraded | openai/gpt-oss-20b | cord-test-050 | tax | missed | `None` | `1,773` |
| degraded | openai/gpt-oss-20b | cord-test-053 | total | wrong | `123.58S` | `123.585` |
| degraded | openai/gpt-oss-20b | cord-test-057 | total | invented | `42,000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-058 | tax | missed | `None` | `5,500` |
| degraded | openai/gpt-oss-20b | cord-test-060 | total | wrong | `2b.250` | `26.250` |
| degraded | openai/gpt-oss-20b | cord-test-063 | subtotal | missed | `None` | `57.000` |
| degraded | openai/gpt-oss-20b | cord-test-064 | subtotal | invented | `16.000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-065 | total | missed | `None` | `13.000` |
| degraded | openai/gpt-oss-20b | cord-test-068 | total | wrong | `20,0O0` | `20,000` |
| degraded | openai/gpt-oss-20b | cord-test-070 | subtotal | wrong | `1,343,O00` | `1,343,000` |
| degraded | openai/gpt-oss-20b | cord-test-071 | subtotal | invented | `198000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-072 | subtotal | wrong | `15,9O9` | `15,909` |
| degraded | openai/gpt-oss-20b | cord-test-072 | tax | missed | `None` | `1,591` |
| degraded | openai/gpt-oss-20b | cord-test-076 | total | invented | `110000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-077 | total | wrong | `17,O00` | `17,000` |
| degraded | openai/gpt-oss-20b | cord-test-079 | subtotal | invented | `22.000` | `None` |
| degraded | openai/gpt-oss-20b | cord-test-082 | total | wrong | `385,O00` | `385,000` |
| degraded | openai/gpt-oss-20b | cord-test-086 | subtotal | wrong | `22,O00` | `22,000` |
| degraded | openai/gpt-oss-20b | cord-test-089 | subtotal | missed | `None` | `40,000` |
| degraded | openai/gpt-oss-20b | cord-test-090 | tax | missed | `None` | `2,681` |
| degraded | openai/gpt-oss-20b | cord-test-096 | total | missed | `None` | `41,000` |
| degraded | openai/gpt-oss-20b | cord-test-096 | tax | invented | `0` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-053 | total | wrong | `123.58S` | `123.585` |
| degraded | qwen/qwen3.8-27b | cord-test-057 | total | invented | `42,000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-060 | total | wrong | `2b.250` | `26.250` |
| degraded | qwen/qwen3.8-27b | cord-test-063 | subtotal | missed | `None` | `57.000` |
| degraded | qwen/qwen3.8-27b | cord-test-068 | total | wrong | `20,0O0` | `20,000` |
| degraded | qwen/qwen3.8-27b | cord-test-070 | subtotal | wrong | `1,343,O00` | `1,343,000` |
| degraded | qwen/qwen3.8-27b | cord-test-071 | subtotal | invented | `198000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-072 | subtotal | wrong | `15,9O9` | `15,909` |
| degraded | qwen/qwen3.8-27b | cord-test-073 | subtotal | invented | `22.000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-076 | total | invented | `110000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-077 | total | wrong | `17,O00` | `17,000` |
| degraded | qwen/qwen3.8-27b | cord-test-079 | subtotal | invented | `22.000` | `None` |
| degraded | qwen/qwen3.8-27b | cord-test-082 | total | wrong | `385,O00` | `385,000` |
| degraded | qwen/qwen3.8-27b | cord-test-086 | subtotal | wrong | `22,O00` | `22,000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-050 | tax | missed | `None` | `1,773` |
| degraded | openai/gpt-oss-20b + repair | cord-test-057 | total | invented | `42,000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-058 | tax | missed | `None` | `5,500` |
| degraded | openai/gpt-oss-20b + repair | cord-test-063 | subtotal | missed | `None` | `57.000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-064 | subtotal | invented | `16.000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-065 | total | missed | `None` | `13.000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-071 | subtotal | invented | `198000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-072 | tax | missed | `None` | `1,591` |
| degraded | openai/gpt-oss-20b + repair | cord-test-076 | total | invented | `110000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-079 | subtotal | invented | `22.000` | `None` |
| degraded | openai/gpt-oss-20b + repair | cord-test-089 | subtotal | missed | `None` | `40,000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-090 | tax | missed | `None` | `2,681` |
| degraded | openai/gpt-oss-20b + repair | cord-test-096 | total | missed | `None` | `41,000` |
| degraded | openai/gpt-oss-20b + repair | cord-test-096 | tax | invented | `0` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-057 | total | invented | `42,000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-063 | subtotal | missed | `None` | `57.000` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-071 | subtotal | invented | `198000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-073 | subtotal | invented | `22.000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-076 | total | invented | `110000` | `None` |
| degraded | qwen/qwen3.8-27b + repair | cord-test-079 | subtotal | invented | `22.000` | `None` |
