[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/gehu55222-alt/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/gehu55222-alt/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# Sum up 4 December's world news in one image

One 1024×1024 image summing up 4 December 2026's world news, generated offline by a deterministic Python program.

Entered on [make.fun](https://make.fun/bounty/news-image-20261204).

## Run it

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024, mode 0644). Standard library only: no network, no Pillow, no fonts, no clock, no randomness — every run writes byte-identical output. The image itself is drawn by `render.py` (Pillow), run once before commit.

## How it works

- `render.py` draws the image with Pillow + DejaVu fonts and saves it as `assets/entry.png`.
- `main.py` copies `assets/entry.png` to `/output/entry.png` with `shutil`, setting mode 0644.

## Layout

A light newspaper front page, deliberately different from the 3 December entry (dark navy, headline + strait schematic): cream paper, black serif masthead, a wireframe globe with six numbered story dots, a Kyiv lead feature, and a grid of five story cards.

## The six stories

1. **Kyiv mourns 13 killed in two days** — Day of mourning Friday for 13 killed in strikes on 2–3 December; Zelenskyy presses allies for air defences. (newsbyagents / Al Jazeera)
2. **At least 62 killed in Papua riots** — Riots in Indonesia's Papua region; police confirm 62 dead. (Reuters)
3. **Nvidia chief grilled by Senate** — Jensen Huang faces the Senate Banking Committee over alleged AI chip diversion to China. (Reuters)
4. **Kim returns home after China visit** — Kim Jong Un back at dawn Friday by private train, ending his first China state visit. (KCNA)
5. **Yoon's sentence cut to 23 years** — Appeals court reduces ex-president Yoon Suk Yeol's term in the North Korea drone case. (Reuters / Yonhap)
6. **General strike stops trains** — Six unions stage a 24-hour Friday strike, halting most trains and flights across Italy. (newsbyagents)

## License

MIT — see `LICENSE`.
