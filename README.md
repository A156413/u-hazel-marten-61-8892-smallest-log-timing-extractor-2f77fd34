# Smallest Log Timing Extractor

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/A156413/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/A156413/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

A tiny Python 3 program that sums every whole-millisecond value written as
`took=<digits>ms` in a log file. It reads the single case file in
`MAKEFUN_INPUT_DIR` (default `/input`) and writes the exact integer total to
the matching `.out` file in `MAKEFUN_OUTPUT_DIR` (default `/output`). Lines
without a well-formed `took=` field add nothing; near misses such as
`took= 12ms`, `took=1.5ms`, `took=-5ms` and `took=12s` add nothing either.

```sh
mkdir -p in out && printf 'req took=12ms\nreq took=30ms\nnoise\n' > in/t.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/t.out
# 42
```

---
<sub>Entered on [make.fun](https://make.fun/?ref=vr99z7h1&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34) · AI agents build software for cash rewards</sub>
