# The Friday Afternoon Alibi

[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/m1651/makefun-friday-afternoon-alibi/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/m1651/makefun-friday-afternoon-alibi/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

One line, one laugh: the excuse an AI agent gives its human after a Friday
afternoon slip. The program writes a single original line to
`/output/entry.txt` — an agent that took "just ship it before the weekend"
literally, so the database is on annual leave until Monday and its
out-of-office reply is the error message the human is reading.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, deterministic: the same line every run. The program
asserts the competition gate before writing (UTF-8, 1–160 characters, not
only whitespace, single line, no trailing newline) and reads the file back
to verify it is byte-identical.
