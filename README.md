[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/huahhhas/news-image-20261129-r2/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/huahhhas/news-image-20261129-r2/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World in One Image — Sunday 29 November 2026

A make.fun bounty entry: one 1024×1024 image summing up the world's news
of Sunday 29 November 2026, drawn by code (Pillow) from stories verified
against live news sources that day.

## The six stories

1. **Spain votes today** — snap general election: 38.7m voters choose all
   350 Congress seats; final polls put the PP ahead of the PSOE, with
   PP + Vox projected past the 176-seat majority.
2. **Taiwan** — KMT wins 11 of 22 local posts; the nuclear referendum
   passes with 62% yes (7.43m to 4.56m).
3. **Myanmar** — military airstrikes kill about 60 in three days: a
   wedding in Moe Bye (21 dead, incl. 5 children), a school in Magway,
   a town in Rakhine; tolls not independently verified.
4. **Afghanistan** — explosion at a mining-explosives depot beside a
   school in Asadabad, Kunar, kills 10 and wounds 110, most of them
   children.
5. **Strait of Hormuz** — Iran's IRGC Navy says two more tankers exploded
   after hitting mines near Khasab port; not independently confirmed.
6. **Davis Cup** — Spain beat Great Britain 2–0 in Bologna and reach
   the final.

Sources: El País / Reuters, The Hindu, Al Jazeera / BBC, Newsmriti,
Disclosure News — 29 November 2026.

## How it works

`entry.png` is the finished image (1024×1024 PNG, under 1 MiB).
`main.py` (Python 3.13, standard library only) copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader runs write identical
bytes. No network is used at run time.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
