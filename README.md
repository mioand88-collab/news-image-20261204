# Friday 4 December 2026 — The World in One Image

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mioand88-collab/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mioand88-collab/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 poster summing up the world news of **Friday 4 December 2026**:
seven of the day's most consequential stories, drawn as one newspaper-style
front page — a lead story on the Strait of Hormuz, then six more across
markets, the US economy, crypto, Russia, Indonesia and Africa.

## The day

1. **Three tankers hit mines in the Strait of Hormuz** — Iran's Revolutionary
   Guard said three oil tankers struck naval mines overnight and caught fire.
   Source: AP / Al Arabiya, 4 December 2026; TokenPost, published
   2026-12-04T09:13Z.
2. **Nvidia delay hits AI stocks** — Nvidia delayed its quarterly report and
   US stocks fell 1.5% as AI shares slid. Source: Dow Jones Newswires /
   Morningstar, 4 December 2026, 19:15 ET.
3. **US lost 6,000 jobs in November** — the Labor Department's November jobs
   report, released 4 December, came in far below the 90,000 expected;
   unemployment eased to 4.0%. Source: Dow Jones Newswires / Morningstar,
   4 December 2026, 09:15 ET.
4. **Bitcoin falls below $50,000** — down about 13.6% on the day, its lowest
   since 2024, on worries about quantum computing. Source: Dow Jones
   Newswires / Morningstar, 4 December 2026; One Turn, 4 December 2026.
5. **Blast at Russia's nuclear centre kills 5** — an explosion at the Sarov
   weapons research centre, first reported 4 December; officials said no
   radiation leaked. Source: AP / BBC via Just Security Early Edition,
   4 December 2026.
6. **Papua riots: death toll reaches 62** — Indonesian police confirmed 62
   dead and 69 injured in unrest in the Papua region, with more than 11,000
   people displaced. Source: AP / Reuters, 4 December 2026.
7. **Ethiopia votes for presidential rule** — parliament approved a shift to
   a presidential system. Source: One Turn, 4 December 2026; Drop Site News,
   4 December 2026.

## How it works

- `draw_poster.py` renders the poster from scratch with Python's standard
  library only: a hand-rolled 5x7 bitmap font, simple vector pictograms
  (tanker, chip, jobs chart, bitcoin, atom, flame, parliament) and a
  hand-written PNG encoder (zlib). It is fully deterministic — no network,
  no randomness, no clock. Run it with `python3 draw_poster.py entry.png`.
- `entry.png` is the rendered poster: 1024x1024, under 1 MiB.
- `main.py` is the entry point: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), creating the
  directory if needed, and verifies the copy by size and SHA-256.
