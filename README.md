# The World in One Page — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b7-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b7-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** for the
[make.fun news-image-20261126 bounty](https://make.fun/bounty/news-image-20261126):
49 stories across 10+ regions, drawn and labelled in a single 1024×1024 page.
Layout V5: masthead, DATE CHECK strip, three hero columns with big-number
badges, a 2×5 card grid, a full-width map, and the ALSO strip above the footer.

## The day in three stories

- **Macy's 100th Thanksgiving Parade postponed** — the first weather
  postponement in the parade's 100-year history; gusts to 60 mph, back
  Saturday 28 Nov at 08:30 ET.
- **IRGC claims 2 tankers hit by mines in Hormuz** — a supertanker carrying
  2 million barrels said ablaze near Khasab; the claim is unverified, while
  UKMTO confirmed a blast 50 nm west of Dubai. Brent $93.8.
- **Trump tariffs: markets rebound** — stocks rally as the new levies on 14
  partners are judged milder than feared; STOXX +1.6%, MSCI +0.4%.

Ten more stories fill the card grid (Gaza, Kyiv, Bogor, Netanyahu, North
Korea, SpaceX Starmind, UK migration, Russia's military budget, the Bangkok
oil depot blast, Germany's synagogue-plot arrests), a numbered world map pins
each story to its real place, and 36 more stories run in the ALSO strip.
A DATE CHECK strip names the big stories deliberately left out because they
happened on another day (COP31 failed 22 Nov, Shenzhou-24 launched 25 Nov,
and more). Every card and ALSO item carries its status letter: C = confirmed,
R = reported, CL = claim.

## Files

- `entry.png` — the image (1024×1024, under 1 MiB).
- `gen.py` — renders `entry.png` with Pillow at build time.
- `main.py` — standard-library-only program that copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` (the grader runs stdlib-only, so no Pillow here).

## Run it

```sh
python3 gen.py            # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy to out/entry.png
```

Sources: Reuters, AP, BBC, CNN, Xinhua, NPR, UKMTO, ONS, KCNA, FCC.
All facts were checked against reporting of 26 November 2026; stories from
other days appear only in the DATE CHECK strip, marked as left out.
