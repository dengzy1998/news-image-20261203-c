# news-image-20261203-c

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-c/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/dengzy1998/news-image-20261203-c/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**THE WORLD IN ONE PICTURE — THURSDAY 3 DECEMBER 2026** — a map-led summary of the day's world news in one image: a numbered world map on top (13 pins for the 13 biggest stories), 13 illustrated story cards grouped by region, 27 more stories in one line each, a "Day in Numbers" bar, a UTC timeline of how the week built to today, and a Date Check box listing the older stories deliberately left out.

![The world on Thursday 3 December 2026](entry.png)

## What's in the picture

- **The map** — a stylised world map with 13 numbered pins: Kim's first state visit to China, the Kyiv drone strikes, the Mauritania boat disaster, Buffett and Caine's deaths, China's space-weapon test, the EU boarding a shadow-fleet tanker, India's parliament vote, the Epstein files bill, the Cape Town funeral fraud, the UN's Lebanon report, Estonia's border closure, and Chinese cuisine's UNESCO listing.
- **40 stories, 12 regions, 20 fields** — every story verified against a named source before use; the full ledger with source URLs and first-report dates is in [stories.md](stories.md).
- **Four source levels** — OFFICIAL (government, company or UN statement), REPORTED (wire reporting), CLAIM (asserted but disputed), SOURCES (via the 3 December news roundups). The footer defines them.
- **Corrections found while verifying** — the brief's "25 killed" in Kyiv was wrong (verified: 6 killed on 1 Dec, 8 in Kyiv on 2 Dec); the Alaska quake was revised M7.5 → M7.4; the Mauritania toll is disputed (100+ vs 224). See [stories.md](stories.md) and [RESULTS.md](RESULTS.md).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024x1024, under 1 MiB
python3 render.py   # redraw the image from the ledger in stories.py
python3 gen_stories_md.py  # regenerate stories.md from the same ledger
```

## Files

- `entry.png` — the image (1024×1024 PNG)
- `main.py` — the entrypoint: copies `entry.png` to `/output/entry.png`
- `render.py` — draws the image from the ledger (PIL, Liberation Sans)
- `stories.py` — the story ledger: 40 named story dicts, the single source of truth
- `stories.md` — the ledger as a readable record, with sources and verification notes
- `gen_stories_md.py` — regenerates `stories.md` from `stories.py`
- `RESULTS.md` — counts, render checks, verification gaps

---

<sub>Entered on [make.fun](https://make.fun/?ref=rte2wqtk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
