# The World in One Day — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/lixiong8703/ops-today-news/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/lixiong8703/ops-today-news/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Sum up 6 December's world news in one image — a newspaper front page drawn
entirely in code (PIL, no AI-generated pixels, no network).

![The World in One Day — 6 December 2026](entry.png)

## The stories

| Story | What happened | Source |
|---|---|---|
| **Ukraine hits Redkino plant** (lead) | Ukrainian missiles and drones strike the sanctioned Redkino chemical plant in Tver region overnight; monitoring channels report at least 10 blasts at the site, which makes cruise-missile fuel. The plant was previously attacked on 9 October. | The Kyiv Independent, 6 Dec 2026 |
| **Firing squad at Fort Hood** | Ex-Army major Nidal Hasan, who killed 13 people in the 2009 Fort Hood shooting, is executed by firing squad on Saturday — the first US military execution since 1961, and the first by firing squad since the Second World War. He was pronounced dead at 1:17 p.m. CST; 55 victims and family members witnessed it. | AP / CNN, 5 Dec 2026 |
| **Eight killed at Reko Diq** | Separatist gunmen storm Barrick's Reko Diq copper-gold mine in Balochistan on Saturday, killing eight hostages — one Australian, two South Africans and five Pakistanis. All seven gunmen and one soldier died; the Balochistan Liberation Front claimed responsibility. | AP / Reuters, 5 Dec 2026 |
| **MI6 warns of 'unpeace'** | MI6 chief Blaise Metreweli tells the Doha Forum on Saturday that Russia is stepping up sabotage, assassinations and cyber attacks across Europe, and puts Russian casualties at 1.6 million, with more than 600,000 killed. Her verdict on Moscow's war: "It's not working." | BBC / Reuters, 5 Dec 2026 |
| **Also today** | Russia fires 25 cruise missiles and 123 drones at Ukraine from Friday night into Saturday; at least 12 killed across the two days. | Voice from Ukraine, 6 Dec 2026 |
| **Also today** | A truck fire traps a bus in Fujian's Jikeng Tunnel late Friday; 26 people killed. | CCTV, 5 Dec 2026 |

Dates are stated honestly on the image: the lead is a genuine Sunday event
(the overnight Redkino strike); the three columns are Saturday events,
labelled "on Saturday" in their decks and dated in their source lines, and
the dateline reads "as reported 5–6 December 2026". Disputed or
official-statement numbers are attributed ("monitors report", "she puts…at").
Full verification notes: SOURCES.md in the work directory (not part of this
repository).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# copy verified byte-identical: entry.png sha256 785fb8c36a007aa4ba7a711c7f292795f810343d18c80b340c63c8c5d22a4c26 (145559 bytes)
```

`main.ts` (Node 22, standard library only) copies the repository's `entry.png`
to `/output/entry.png` and verifies the copy byte for byte, logging both
sha256 digests. It also refuses to copy a file whose first bytes are not the
PNG magic, or one over the 1 MiB gate cap. The image is 1024×1024 PNG,
145,559 bytes (< 1 MiB), drawn by `draw.py` in this repository (PIL
vector/text drawing, deterministic — two runs produce the same sha256).

## License

MIT — see [LICENSE](LICENSE).
