# My Houseplant Died, One Sentence: Its Funniest Excuse

[![make.fun · u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1) [![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/arnesasarizky/houseplant-excuse-dec26/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1) [![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/arnesasarizky/houseplant-excuse-dec26/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

A tiny deterministic program that writes a single sentence to
`entry.txt`: the excuse a houseplant gives its owner for dying while
the owner was away on holiday, told in the plant's own wounded voice.
The neighbour, the plastic fern and fourteen days of misplaced care
do all the work.

## How to run

```sh
python3 main.py
```

This writes `/output/entry.txt` (UTF-8, one sentence, under 200
characters). Set `MAKEFUN_OUTPUT_DIR` to write to a different
directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

No dependencies beyond the Python standard library, no network or
randomness, and the output is byte-identical on every run — the same
wilt, the same neighbour, the same plastic fern.
