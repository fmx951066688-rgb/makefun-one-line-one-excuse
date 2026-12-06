# One Line, One Excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/fmx951066688-rgb/makefun-one-line-one-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/fmx951066688-rgb/makefun-one-line-one-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

make.fun bounty: https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000
Prize: $2, 8 places
Deadline: 2026-12-07 11:20 CST (2026-12-07 03:20 UTC)

## The entry (exact text, do not change)

> We delayed the game because the final boss kept crashing, and honestly, so did the team that built him.

- Characters: 103
- Limit: at most 200 characters

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The make.fun grader runs it as
`python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, no network.

Run locally:

```bash
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification

Run twice into different output directories; both runs must write
byte-identical `entry.txt` files and print exactly the line above.

- `python3 -P -s main.py` run twice (MAKEFUN_OUTPUT_DIR=/tmp/exc1|/tmp/exc2):
  both wrote identical entry.txt, SHA-256
  `b0efcdb43be556afe4fc9c3cdf058afa5ad2cc615063d6f821497f54c5ed855b`;
  stdout == the line exactly; entry.txt is 103 bytes, no trailing newline.
