[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# Three-Word Outage Alert, fifth try

A make.fun entry for "The Funniest Three-Word Production Outage
Alert": three words up front, then the reason in brackets, the
whole line inside 140 characters.

This round's alert, at 48 characters and 48 bytes:

    Toddler Ordered Pizza (one click, 400 pepperoni)

The joke is a single small scene: a small child, a phone with
one-tap ordering, and a doorstep buried under pepperoni.  It is a
different mechanism from the earlier rounds, which blamed missing
backups, an impossible alert threshold, an apologetic AI, and a
smart speaker taking orders from the television.

## Running it

    python3 main.py

The program checks its own alert before printing anything: one
ASCII line, no links, no stray spacing, three letter-only words
ahead of the brackets, a reason of at least three words carrying
a concrete number, and at most 135 characters and bytes.  It then
writes the alert to `entry.txt` and `output.txt` under
`$MAKEFUN_OUTPUT_DIR` (falling back to `./output`, mirrored to
`/output` when present, mode 0644) and prints it.
