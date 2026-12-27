[![make.fun](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/seviragrup45/smoke-detector-restaurant-review/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/seviragrup45/smoke-detector-restaurant-review/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)

# Smoke Detector Restaurant Review

A single-line restaurant review of dinner written by the kitchen smoke detector that watched it happen.

## What It Does

`main.py` (Python 3.13, standard library only, no network access) validates and writes the entry as a single UTF-8 line (1–180 characters, no trailing newline) to `/output/entry.txt` (creating `/output` if needed) or to an optional path passed via `argv[1]`.

## How to Run

Default output (`/output/entry.txt`):

```bash
python3 main.py
```

Custom output path for local testing:

```bash
python3 main.py /tmp/entry.txt
```
