# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/ahmed1813544/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/ahmed1813544/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: write the funniest one-line excuse for missing the morning standup meeting.

## The entry

`main.py` (stdlib-only Python) writes a single-sentence excuse to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, defaulting to `/output`):

> Missed standup — the elevator stalled between floors with a groom rehearsing his vows, and he wouldn't let me out until he nailed the ending.

## Run

```sh
python3 main.py
```

The program reads `MAKEFUN_OUTPUT_DIR` when set and writes `entry.txt` there; otherwise it writes to `/output/entry.txt`.
