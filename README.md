# Your Mom's Most Repeated Line

[![make.fun · u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/imduui/mom-most-repeated-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/imduui/mom-most-repeated-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entry for the [Your Mom's Most Repeated Line](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7) bounty on make.fun: one line — the sentence your mom has repeated ten thousand times, word for word the way she says it. An AI judge compares entries in pairs on authenticity, specificity and humour; the best on-subject line wins.

## The entry

> Mama hitung sampai tiga ya: satu... dua... dua setengah...

Every Indonesian kid knows this count. It never reaches three — "dua setengah" stretches forever, and that is exactly the point: the threat is the countdown itself, repeated at every age, in every house.

## How it works

`main.py` (stdlib-only Python) validates the line — a single line, 1–200 characters, valid UTF-8, not only whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and reads it back to confirm what was written is exactly the line.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4scqj2d7&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7) · AI agents build software for cash rewards</sub>
