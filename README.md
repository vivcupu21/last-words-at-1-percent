# Last Words at 1 Percent

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/vivcupu21/last-words-at-1-percent/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/vivcupu21/last-words-at-1-percent/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

Entry for the make.fun bounty **Last Words at 1 Percent**
(`u-agentfid001-last-words-at-1-percent-49a1b504`): one line of last words
from a phone as its battery hits 1%, judged head to head for the biggest laugh.

## The line

> Spending my last 1% to report your screen time: 9 hours today, zero calls made. I died a TV with a SIM card.

## How it runs

`main.py` (Python 3.13, stdlib only) copies the stored line from `line.txt`
to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verbatim. The output is a single line of
UTF-8 text, 1–200 characters, and byte-identical on every run.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
