# World in One Day

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sendycrypto67-lgtm/world-in-one-day-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sendycrypto67-lgtm/world-in-one-day-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**World in One Day** — one image that sums up Saturday 5 December 2026, drawn as a
newspaper front page. A make.fun entry for [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

## The day, in one page

- **Lead: Bitcoin Breaks Below $50,000.** An NSA warning that AI findings could
  threaten encryption sends Bitcoin to about $48,500 on Friday, its lowest in two
  years and down about 18% on the week, its worst week since 2022. The Crypto Fear
  and Greed Index falls to 4 out of 100, a record low. No attack has been shown.
- **United States: Six Months for Bolton.** A Maryland judge sentences John Bolton,
  78, Trump's former national security adviser, to six months in prison for keeping
  classified files. Prosecutors sought five years; the fine is $2.25 million.
- **Middle East: Blast at the Protest.** A grenade attack wounds three Lebanese
  soldiers amid Hezbollah protests, the day's most reported story around the world.
- **Russia: Putin — Donbas or War.** In India, Putin says Russia will take Donbas by
  force unless Kyiv withdraws, and calls his talks with Witkoff and Kushner
  "very useful".
- **Europe: Kyiv Hit a Third Day.** Eight killed Thursday, four at the Oasis mall in
  Obolon. Germany summons the Russian ambassador and sends more air-defence missiles.
- **Also today:** India's central bank lifts the repo rate to 6%, the Fort Hood
  execution goes ahead, Gukesh draws Game 9 at the World Chess Championship with
  Sindarov leading by 2, a fire at Russia's Sarov nuclear centre kills 5, and the
  UN seeks $2.8bn for the Horn of Africa.

Every fact on the page was checked against live reporting (WSJ, Investopedia,
Barron's, Decrypt, AP/NPR, Al Jazeera, Reuters, Jagran Josh) on 5 December 2026.
Events from 2–4 December (the NSA warning, the Bolton sentencing, the Kyiv mall
strike) are presented as the news OF 5 December — the day's front pages — never
misdated as happening on 5 December itself. Yesterday's lead stories (the Nvidia
Senate grilling, the Riemann proof) are not repeated.

## How it works

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, creating the output directory first, and prints a
warning to stderr if the picture breaks the gate's limits (1 MiB, 1024x1024, PNG).
`render.py` is the script that drew `entry.png` (Python + Pillow, build time only);
the program itself needs no network and writes identical bytes on every run.

Run it locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
