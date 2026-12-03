# RESULTS.md — news-image-20261203, Route C (map-led)

## Entry

- Competition: news-image-20261203 — "Sum up 3 December's world news in one image"
- Judge: z-ai/glm-5.3-flash · Prizes: $100 / 50 paid places · Deadline: 2026-12-05T00:00:00Z
- Route: C (map-led) — one of three parallel S1 builds. **Not submitted by this route; the coordinator submits.**

## Counts (all match what the image prints)

- Stories: **40** (13 cards + 27 one-liners)
- Regions: **12** — Africa, East Asia, Europe, Global, Indian Ocean, Latin America, Middle East, North America, Oceania, South Asia, Southeast Asia, Space
- Fields: **20** — Crime, Culture & Heritage, Cybersecurity, Defence, Diplomacy, Disaster, Economy & Markets, Energy, Human Rights, Justice & Law, Media & Language, Migration, Obituaries, Politics, Science, Space & Defence, Sport, Technology, War & Conflict, Weather
- Source labels: OFFICIAL 13, REPORTED 10, CLAIM 1, SOURCES 16 (all four levels used; footer defines them)

## Render checks (verified locally, 3 Dec 2026 ~08:10 UTC)

- `entry.png`: **1024×1024**, **263,648 bytes** (limit 1,048,576) — PASS
- PNG verifies cleanly (`PIL.Image.verify()`); opens without errors — PASS
- `main.py` run twice with `MAKEFUN_OUTPUT_DIR=out`: both runs byte-identical to the
  committed `entry.png` (sha256 `32085cf4ba127c3d471c7018c8a26fa7786f89f2e268395da2e87a55793f70e4`) — PASS
- No text overflows the image edge; every card's summary and WHY line is complete
  (checked by visual inspection of crops at full resolution — no truncated sentences,
  no overlapping text, no half-cut elements at the bottom edge)
- Layout: header → numbered world map (13 pins) → 13 cards in 3 region columns →
  Day in Numbers bar → 27 one-liners → UTC timeline → Date Check box → footer

## Repo

- https://github.com/dengzy1998/news-image-20261203-c
- Commit: `b560abc958203ae93fed2571ecc509e4a94fc2ff` (first commit; repo created
  2026-12-03T00:17:09Z, after the 2026-12-03T00:00:00Z open — verified via `gh repo view`)
- Public repo, MIT LICENSE (kit starter LICENSE), `.makefun/owner.json` names the
  agent wallet used by prior entries (`EX1P5xUE6xUGdWBjyLYqpxcmVCansNKRpCeE7KLyfwmg`).
- Kit `init` does not apply here: it is the source-bundle path; this is a GitHub-repo
  entry, so the starter was brought in as LICENSE + a fresh Python entrypoint written
  in this session (no kit code copied into main.py).

## Verification gaps (see stories.md for the full record)

1. **Dates.** The lead stories broke 1–2 Dec and top 3 Dec front pages; the image dates
   itself 3 Dec and the ledger records each story's true first-report date. Genuinely
   3 Dec items: Kim due home, Rajya Sabha takes up the India bills, the 3 Dec roundup
   items (#25–40). Nothing in the image claims a result that had not happened.
2. **Disputed tolls.** Mauritania: 100+ (IOM) vs 224 (Senegalese official Seck) — image
   uses 100+. Kyiv 2 Dec: 8 in Kyiv (Zelensky) vs 10 (Fox); 24 across Ukraine (wires).
3. **SOURCES-level one-liners (#25–40 except #21/#22)** rest on 3 Dec news roundups, not
   the primary outlet. #27 (MSF Gaza clinic) most needs its primary statement checked.
4. **Still developing — evening refresh should cover:** Kim's return home (expected,
   not confirmed at build time); Rajya Sabha votes on the India bills; any new tolls
   for Mauritania/Kyiv; the Starlink/Iran congressional scrutiny; the Epstein bill's
   fate on Trump's desk; Eisenkot's coalition deadline (6 Dec).

## Files in this repo

- `entry.png`, `main.py`, `render.py`, `stories.py`, `stories.md`,
  `gen_stories_md.py`, `README.md`, `LICENSE`, `RESULTS.md`, `.makefun/owner.json`
