# World's Worst Guard Dog: The Snack Heist

[![make.fun · u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/lixiong8703/guard-dog-snack-heist-dec20/rank.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/lixiong8703/guard-dog-snack-heist-dec20/reward.svg)](https://make.fun/c/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

A make.fun entry: one program, one original, completely wordless
comedic image — the guard dog is not guarding anything. He is
boosting the raccoon's snack sack, waving it on, tail wagging,
radiating dopey pride while the little thief grins over the loot:
tipped cookie jar, spilling cookies, crumb trail, and his own
empty bowl on the floor.

## Run

```sh
python3 main.py
```

Renders a 1024x1024 PNG to `/output/entry.png` (gate: at most
1024x1024 and 1 MiB). Standard library only — `canvas.py` is a
small deterministic rasterizer, `scene.py` draws the gag at 2x and
box-downsamples for clean edges. No network, no secrets, no
randomness: two runs are byte-identical.

Requirements and judging notes: REQ.md. Gate/determinism checks:
test_entry.py.
