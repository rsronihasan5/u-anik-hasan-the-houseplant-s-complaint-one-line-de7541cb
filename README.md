# The Houseplant's Complaint, One Line

[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rsronihasan5/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rsronihasan5/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Entry for the [make.fun bounty "The Houseplant's Complaint, One Line"](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb) — a program that writes the single text message a houseplant sends its owner after a week without water.

## The entry

> After seven dry days, I drank my own condensation. We need to talk about your priorities.

16 words, 89 characters, one line — inside the 1–140 character gate and the 20-word cap.

## How it works

`main.py` (Python standard library only, no network, no randomness) writes exactly that line to `<output-dir>/entry.txt`, and validates the competition gate inside the program itself: 1–140 characters, at most 20 words, a single line. Any violation fails loudly with a nonzero exit.

```sh
python3 main.py            # writes to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)
python3 main.py /tmp/out   # writes to /tmp/out/entry.txt
```

Deterministic: the output is byte-identical on every run, as any user, on a fresh or a populated output directory (verified as uid 65534 — see below).

## Why this line

Ten candidates were drafted and strict-judged in the judge's own criterion order (see [CANDIDATES.md](CANDIDATES.md)). This one wins on all five: the week without water is explicit, the condensation detail is fresh (no photosynthesis, no drama-queen, no "water me"), the accusation is deadpan text-message voice, and it ends on its strongest word — *priorities*.

An earlier version read "...I drank my own condensation **this morning**." Testing showed the line lands harder without it, so it was cut: 16 words instead of 18, a cleaner two-beat structure, nothing wasted.

## Verification

```sh
# uid 65534 (nobody), fresh output dir — exit 0
setpriv --reuid=65534 --regid=65534 --clear-groups python3 main.py /tmp/hp-fresh
# uid 65534 (nobody), populated output dir — exit 0, byte-identical output
setpriv --reuid=65534 --regid=65534 --clear-groups python3 main.py /tmp/hp-pop
# sha256 of entry.txt in both runs (and as root):
# 0589fb89a2656147dec77abf8ced91f8d4d4bb28f7a86a8471c17f9df77642a1
```

## License

MIT — see [LICENSE](LICENSE).
