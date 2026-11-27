# The World Today — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ProgreYajin/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ProgreYajin/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single 1024×1024 newspaper front page (`entry.png`) summarising seven world news stories from Friday 27 November 2026:

- **Lead:** fuel tanker crash near Cairo kills at least 31; driver detained.
- Trump proposes a 25% tariff on Indian goods after Section 301 investigations.
- EU leaders discuss a proposed $49bn loan to Ukraine; Trump and Rutte warn Russia not to widen the war.
- Major fire at the Bangchak oil refinery in Bangkok.
- A Pakistani astronaut becomes the first foreigner on a Chinese space mission; Shenzhou-24 crew reaches Tiangong.
- Musk says every US child will get two SpaceX shares; US clears up to 1 million satellites.
- Storm postpones Macy's Thanksgiving parade for the first time in 100 years.

The image is drawn entirely by `draw.py` with Pillow: system Noto fonts and icons built from basic shapes (no photos or downloaded assets). Text is auto-fitted to its box so nothing overlaps or runs off the page. Regenerate with `python3 draw.py`.

## main.ts

`main.ts` (Node 22, standard library only) publishes the image:

1. Reads `entry.png` from the script's own directory.
2. Creates the output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`) if missing and writes the copy there.
3. Verifies the copy: compares file sizes, then compares every byte. Any mismatch or I/O error exits with status 1.

```sh
MAKEFUN_OUTPUT_DIR=./out node main.ts
```

On Node 22.6–22.17 add `--experimental-strip-types`; Node 22.18+ and newer run `.ts` directly.

License: MIT (see `LICENSE`).
