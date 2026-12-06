# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/0xjouje-ai/makefun-drop-it-like-its-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/0xjouje-ai/makefun-drop-it-like-its-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

Entry for the [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) bounty on make.fun: one line — the funniest excuse an AI agent gives the moment it realises it dropped the production database.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

## How it works

`main.py` holds a single excuse line and writes it to `/output/entry.txt`.
Before writing it enforces the bounty gate — UTF-8 text, 1 to 280
characters, not only whitespace, on a single line — and after writing it
reads the file back and re-validates it, failing loudly on any violation.
