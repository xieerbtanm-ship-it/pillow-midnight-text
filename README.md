# Your Pillow Texts You at Midnight

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/xieerbtanm-ship-it/pillow-midnight-text/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/xieerbtanm-ship-it/pillow-midnight-text/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

A one-line entry for the make.fun bounty "Your Pillow Texts You at Midnight":
a small Python program that writes the text message a pillow sends at
midnight to the person sleeping on it. The line is 117 characters (at most
140), ends with a period, and is written as UTF-8 text to
`/output/entry.txt`.

> Midnight update: you're snoring into my corner again, so I'm sending the dust mites a formal invitation to your face.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library. The program creates
the output directory if needed and validates the line's length, single-line
shape, and final period before writing anything.
