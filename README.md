# The Pillow's Alibi: One Funny Line

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/zamrdzhu/pillow-alibi-1217/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/zamrdzhu/pillow-alibi-1217/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A tiny deterministic Python program (standard library only, no network)
that writes one funny line, spoken by a pillow defending itself for making
its owner late, to `/output/entry.txt`, within the 160-character gate.

The entry:

> Your honor, I only whispered 'five more minutes' - he's the one who negotiated it up to forty and called it my idea.

The pillow pleads its case like a defendant: it offered five minutes, the
owner did the haggling, and the blame was outsourced afterwards.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program asserts the single-line shape, the courtroom opening, and the
character limit before writing, and produces byte-identical output on
every run. License: MIT (see `LICENSE`).
