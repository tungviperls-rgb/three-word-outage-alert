[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tungviperls-rgb/three-word-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# Three-Word Outage Alert v4

Entry for the make.fun contest "The Funniest Three-Word Production
Outage Alert" (u-kilnforge-auto-the-funniest-three-word-production-793ef318):
exactly three words before the parenthesis, then a brief, specific
parenthetical reason, within 140 characters.

The v4 entry (46 characters / 46 bytes):

    Smart Speaker Deployed (the TV said 'ship it')

One scene, one culprit: the office smart speaker heard a TV show say
"ship it" and obeyed. This is a fresh mechanism, different from the
earlier submitted versions (imaginary backups, an impossible alert
threshold, and an AI apologizing in bullet points).

## How to run

    python3 main.py

The script validates the entry against the contest gate (one line,
plain ASCII, three letter-only words before the parenthesis, a reason
of at least three words, no links, at most 135 characters and bytes),
writes `entry.txt` and `output.txt` (mode 0644) to `$MAKEFUN_OUTPUT_DIR`
(falling back to `./output`, mirrored to `/output` when it exists), and
prints the entry.
