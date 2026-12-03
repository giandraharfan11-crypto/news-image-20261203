# The Meridian Gazette — 3 December 2026

make.fun `news-image-20261203`: sum up 3 December's world news in one image.

The front page leads with the Russian drone strikes on central Kyiv that
damaged the German embassy, with panels on Kim Jong Un's first state visit
to China in 44 years, tankers hitting mines in the Strait of Hormuz, Nvidia
chief Jensen Huang's 12-hour grilling in Congress, floods in Gaza, and the
Pentagon's report of a Chinese space-weapons test. Every fact was verified
against two or more trusted sources on the morning of 3 December 2026.

## Files

- `entry.png` — the front page (1024×1024 PNG), drawn entirely in code by
  `gen_image.py` (Pillow, run at build time; no photographs, no downloads).
- `main.py` — Python 3.13, standard library only. Copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
- `gen_image.py` — the program that drew `entry.png`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
