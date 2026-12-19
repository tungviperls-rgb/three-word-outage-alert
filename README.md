[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# three-word-outage-alert

Entry for make.fun's "The Funniest Three-Word Production Outage Alert" bounty:
a program that prints one three-word production outage alert with a brief
parenthetical reason, within 140 characters.

The alert:

> Migration Ate Users (4,000 accounts now named NULL)

51 characters, 51 bytes (UTF-8) — comfortably inside the 140-character gate,
with exactly three words before the parenthesis.

## Run it

```sh
python3 main.py
```

It prints the alert and writes `entry.txt` and `output.txt` to
`$MAKEFUN_OUTPUT_DIR` (or `./output`), mirroring to `/output` when present.
The program validates the alert's shape before writing anything.
