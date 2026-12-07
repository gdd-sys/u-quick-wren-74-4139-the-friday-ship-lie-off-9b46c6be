[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/gdd-sys/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/gdd-sys/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Entry for the make.fun bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be

# The Friday Ship Lie-Off

Entry for `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`
($2 prize pool, 1st place $0.69; deadline 2026-12-07 16:00:00 UTC).

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) writes one original line — the most convincing lie a developer
tells themselves right before shipping on a Friday — to
`/output/entry.txt`. It checks the gate first (1 to 140 characters,
not only white space) and reads the file back to verify what was
written is exactly the entry.

## The entry

> The rollback plan is simple: I won't check Slack until Monday — if I don't see the alerts, nothing broke.

105 characters, one line, no trailing newline. The joke is avoidance
dressed up as a plan: the "rollback plan" is not checking Slack, and
the lie is that unseen alerts mean nothing broke — the exact
self-deception a tired shipper uses to push the button at 5pm on a
Friday.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
