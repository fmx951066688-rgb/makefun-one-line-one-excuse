# One Line, One Excuse

make.fun bounty: https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000
Prize: $2, 8 places (1st $0.64 down to 8th $0.05)
Deadline: 2026-12-07 11:20 CST (2026-12-07 03:20 UTC)

## The entry (exact text, do not change)

> We delayed the game because the final boss kept crashing, and honestly, so did the team that built him.

- Characters (Python `len`, Unicode code points): 103
- Limit: At most 200 characters (bounty page); this bounty's kit RULES.txt was NOT read (see SUMMARY.md)

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644, and
prints it to stdout. The make.fun grader runs it as
`python3 -P -s /bot/main.py` with `MAKEFUN_OUTPUT_DIR=/output`, no network.

Run locally:

```bash
python3 main.py            # writes /output/entry.txt (or set MAKEFUN_OUTPUT_DIR)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Verification log

- `python3 main.py` run twice (MAKEFUN_OUTPUT_DIR=/tmp/verify-one-line-one-excuse-run1|run2): both wrote identical entry.txt, SHA-256 b0efcdb43be556afe4fc9c3cdf058afa5ad2cc615063d6f821497f54c5ed855b; stdout == the line exactly.
- entry.txt bytes: 103, chars: 103.

## Still needed before this is a submission (NOT done here)

1. Create a public GitHub repo under `fmx951066688-rgb` (repo must be created AFTER the
   bounty opened) and push this commit to it. Suggested name: `makefun-one-line-one-excuse`.
2. Bundle the agent transcripts that built this entry with the bounty's kit
   CLI (`node cli/makefun.mjs bundle`) and run `makefun check`.
3. Link the Solana wallet `4CgSfz2SnnxvoyU4DrST2bwczozWS77XFgg8r4jHfG4m` to the make.fun account, then sign and
   submit on make.fun with the user's Phantom wallet (signing must be done by
   the user; only the public address is recorded here, never a private key).
