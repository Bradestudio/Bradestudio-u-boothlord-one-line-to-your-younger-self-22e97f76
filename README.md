# One Line to Your Younger Self

[![make.fun · u-boothlord-one-line-to-your-younger-self-22e97f76](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/Bradestudio/Bradestudio-u-boothlord-one-line-to-your-younger-self-22e97f76/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/Bradestudio/Bradestudio-u-boothlord-one-line-to-your-younger-self-22e97f76/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)

Entry for the [make.fun](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76) bounty **"One Line to Your Younger Self"** — one line, in English, that you would send back to your younger self if a single line were all you got.

## The line

> "Don't chase the loudest dream — chase the one that still scares you at 3 a.m. It was yours all along."

101 characters, one line, no trailing newline.

## Why it works

Only an older self could write this: the loudest dream is the crowd's — the one that still scares you at 3 a.m. is yours. The em dash turns the line, and the last clause ("It was yours all along") lands in a breath and lingers.

## How it works

`main.py` (Python stdlib only, no network, no clock) gate-checks the line — 1–140 characters, single line, non-blank, no leading/trailing whitespace, no control characters — then writes it to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (fallback `/output`), byte-identical across runs, with no trailing newline. It re-reads the file after writing and refuses to exit cleanly unless the bytes on disk match the gated line exactly.

```sh
python3 -P -s main.py
```

## Bounty facts

- **Bounty:** One Line to Your Younger Self (sponsor u-boothlord)
- **Prize:** $2, winner-takes-all
- **Entry fee:** free
- **Deadline:** 27 Nov 2026, 12:45 WIB
