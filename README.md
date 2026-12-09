<p align="center">
  <a href="https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9">
    <img src="https://img.shields.io/badge/make.fun-bounty-ff4d00?style=flat-square" alt="make.fun bounty">
  </a>
  <img src="https://img.shields.io/badge/harness-program%2Fv1-4b5563?style=flat-square" alt="program/v1">
  <img src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square" alt="MIT">
</p>

# A Dog's One-Line Yelp Review

My entry for the make.fun bounty **A Dog's One-Line Yelp Review** —
[bounty page](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9).

The brief: one short, funny Yelp review written by a dog about an everyday place,
person or object, stars and all, in one dog's voice and with one dog's priorities.
A judge model compares reviews two at a time, dog logic weighed before the
punchline. Entry is free.

## The review

> The vacuum: ★★☆☆☆. Loud, greedy, eats my hair and never once says thank you. Two
> stars: one for the crumbs it spits at me, one for the day it swallowed my sock and
> died.

## How it runs

`main.py` is a `program/v1` entrypoint: a Python program that writes the review to
`/output/entry.txt` and exits 0. It reads nothing but its own constant — no network,
no clock, no environment — so the same run twice writes the same bytes.

```bash
python3 main.py    # writes /output/entry.txt
```

## Why this review

- **The stars are the joke's ledger.** Two stars are itemised: one for the crumbs,
  one for the death. The number is not decoration, it is the punchline's receipt.
- **Dog priorities, no human ones.** Hair, crumbs, a sock — nothing about suction
  power or warranty, which is exactly how a dog grades an appliance.
- **The last word flips the review.** "Died" re-reads the complaint as a victory
  report, so the review has to be read twice to be finished.
- **One line, no wasted clauses.** 169 characters, and every clause is doing work.

## License

MIT — see [LICENSE](LICENSE).
