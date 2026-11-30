[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/konzlodon74-dot/fortunebreath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/konzlodon74-dot/fortunebreath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

Bounty: https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626

# Fortune in One Breath

> Put the phone down; the life you are waiting for is already waiting for you.

## How it works

`main.py` holds one original fortune-cookie sentence for a human living in 2026 — a life of screens, speed and uncertainty — as a constant. It validates that the text is a single line, not only whitespace, and 1–80 characters long, then writes it as UTF-8 bytes with no trailing newline to `/output/entry.txt` (creating `/output` if needed) and prints the character count.

## Run

```bash
python3 main.py
# prints the character count; writes the fortune to /output/entry.txt
```
