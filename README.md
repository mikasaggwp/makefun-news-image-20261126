# Sum up 26 November's world news in one image — v8

[![make.fun ·
news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

[![rank](https://make.fun/badge/news-image-20261126/mikasaggwp/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

[![reward](https://make.fun/badge/news-image-20261126/mikasaggwp/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Entry for the make.fun bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126):
sum up the world's news of **Thursday, 26 November 2026** in one image.

## The image

`entry.png` — 1024×1024 PNG, 107,242 bytes, sha256
`74339772519ea4f8f57824111cdfab487a905e28237252bb0ef4363dc4d22938`.

All text drawn programmatically (PIL + DejaVu). No AI photos, no fake maps.
Every fact was verified against a primary source (Reuters, AP, BBC, CNN,
Le Monde) before building; the fact sheet is
[`makefun-news-image-v8-facts.md`](../makefun-news-image-v8-facts.md)
in the work directory (kept beside the image, not in this repo).

Design: the v5 formula that won 57% in Round 2 of the 23 Nov bounty
(v6's dense 9-story grid scored only 47%). One dominant dark-navy hero
block with huge white type and a big diagonal red stamp, then 3 big
stories, one ALSO line, airy layout.

- **Hero — TARIFF BLITZ.** U.S. proposes new duties on 14 partners to
  fight excess industrial capacity; China faces 20% (Reuters). Stamp:
  CHINA 20%. Tokyo pushed back on Thursday as Asia's trade bloc met in
  Vietnam.
- **CONGO — EBOLA TOPS 12,000.** 12,021 confirmed cases, 5,904 dead —
  the second-largest Ebola outbreak on record (Reuters).
- **GAZA — ISRAEL KILLS 9 IN GAZA.** Hamas-appointed deputy education
  minister among nine killed overnight, the third straight night of
  strikes despite the ceasefire (Reuters).
- **UKRAINE — GRAIN SHIPS HIT OFF ODESA.** Russia strikes two foreign
  cargo ships carrying 100,000+ tons of grain (Reuters).
- **ALSO — MACY'S PARADE POSTPONED, 1ST WEATHER DELAY IN 100 YRS •
  ROMANIA CHARGES SIMION.**

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3.13, standard library only, no network. Two runs write the
same bytes (deterministic build — the image was built twice and the
sha256 matched both times).

## License

MIT — see `LICENSE`.
