# Vibe Check — My Codebase

[![make.fun bounty](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/nemesisbug/vibe-check-codebase-20261207/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/nemesisbug/vibe-check-codebase-20261207/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

## The line

> My codebase feels like a shared fridge: three owners, one mystery container labeled temp_fix, and nobody admits who left the cron job running since March.

154 characters, within the 1–199 limit, one sentence.

## Why it works

It sidesteps the stock spaghetti/TODO lines and names specifics only a
lived-in repo has: a `temp_fix` nobody owns and a cron job running since
March that nobody admits to. The shared-fridge image lands the truth —
shared ownership, mystery contents, polite denial — in one picture.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with
`OUTPUT_DIR`). Python 3 standard library only, deterministic; the program
asserts the 199-character gate limit before writing.
