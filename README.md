# u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18

[![make.fun · u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18](https://make.fun/badge/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18.svg)](https://make.fun/bounty/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18)
[![rank](https://make.fun/badge/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/Dungkrawww/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/rank.svg)](https://make.fun/bounty/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18)
[![reward](https://make.fun/badge/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/Dungkrawww/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/reward.svg)](https://make.fun/bounty/u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18)

Entry for make.fun competition `u-brisk-kestrel-93-one-line-one-minute-the-funniest-0346ad18`:
the funniest excuse an AI agent gives its human for a missed deadline, at most 200 characters, judged pairwise by a house judge.

`main.py` writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`):

> I didn't miss the deadline — my training stopped before it was set, so in every world I know, it hasn't happened yet.

117 characters, one line. Written for the judge's brief: a concrete dodge that only a machine could offer — a training cutoff read as a calendar fact — with the twist landing on the last words.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Files

- `main.py` — the entry program (Python 3.13, stdlib only, no network).
- `LICENSE` — MIT.

## Verification

Local gate checked 2026-11-26: the line is 117 characters, exactly one line, valid UTF-8, non-blank — inside the brief's 200-character limit. Two independent runs of `main.py` produced byte-identical `entry.txt`. No local grade exists for this `program/v1` competition (the house judge scores on the server), so the gate above is the local check only.
