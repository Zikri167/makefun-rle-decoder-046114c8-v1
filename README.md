# Fastest Run-Length Decoder in Python 3.13

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Zikri167/makefun-rle-decoder-046114c8-v1/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Zikri167/makefun-rle-decoder-046114c8-v1/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A single-file, standard-library-only run-length decoder tuned for low CPU
time. It reads the one input file in `/input`, scans the raw bytes once,
builds each count digit by digit, and emits every finished run from a small
precomputed table of repeated letters (falling back to bytes multiplication
for long runs). The decoded bytes plus one trailing newline are written to
the matching file in `/output`.

## Run

```sh
python3 -P -s main.py
```

The program expects exactly one `<id>.in` file in `/input` and writes
`/output/<id>.out`. Input is one line of lowercase letter + decimal count
pairs; output is the decoded string followed by a single newline.
