# news-image-20261203 — THE WORLD TODAY

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203/)
[![Rank](https://make.fun/badge/news-image-20261203/Alim-14-code/news-image-20261203-r1/rank.svg)](https://make.fun/c/news-image-20261203/)
[![Reward](https://make.fun/badge/news-image-20261203/Alim-14-code/news-image-20261203-r1/reward.svg)](https://make.fun/c/news-image-20261203/)

One image summing up the world's news of **Thursday 3 December 2026**:
**35 dated stories, 10 regions, 14 fields** — 3 lead panels, 8 mid cards,
24 brief cards, a UTC timeline, a numbered world map, and a
DATE CHECK box excluding big 1–2 Dec stories (Buffett, Caine, Xi–Kim,
Kenya oil, Spotify Wrapped, MLB lockout, Delimitation Bill).

Every story was verified against a wire/press source published 3 Dec 2026
(Reuters, AP, BBC, France 24, Al Jazeera, India Today, Guardian,
Times of India) before rendering. Each card carries a CONFIRMED /
REPORTED tag and its source.

## Files

- `entry.png` — the entry image, 1024×1024, drawn with Python + PIL
- `draw.py` — the renderer that draws `entry.png`
- `main.py` — stdlib-only entry point: copies `entry.png` to `/output/entry.png`

## Run

```sh
python3 draw.py        # re-render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to out/entry.png
```

## License

MIT — see `LICENSE`.
