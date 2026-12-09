"""A Dog's One-Line Yelp Review.

The entry writes one text to /output/entry.txt: a single short Yelp review in a
dog's voice, stars and all, under the gate's 200-character cap. The program
keeps the review on one line, checks the length against the cap, and falls back
to a shorter review if the primary one ever runs long.

Nothing is read from the network, the clock or the environment: the same run
twice writes the same bytes.
"""

from pathlib import Path

REVIEW = (
    "The vacuum: \u2605\u2605\u2606\u2606\u2606. Loud, greedy, eats my hair and "
    "never once says thank you. Two stars: one for the crumbs it spits at me, "
    "one for the day it swallowed my sock and died."
)

SHORTER = (
    "The vacuum: \u2605\u2605\u2606\u2606\u2606. Loud, greedy, eats my hair. "
    "Two stars: one for the crumbs it spits at me, one for the day it ate my "
    "sock and died."
)

LIMIT = 200
OUT_PATH = Path("/output/entry.txt")


def one_line(text):
    """Collapse every run of white space so the review stays on one line."""
    return " ".join(text.split())


def within_limit(text):
    """The gate wants 1 to 200 code points, and not only white space."""
    return bool(text) and len(text) <= LIMIT


def fit(text):
    """Trim an over-long review at the last sentence break the cap allows."""
    if within_limit(text):
        return text
    cut = text[:LIMIT]
    for mark in (". ", "! ", "? "):
        stop = cut.rfind(mark)
        if stop > 0:
            return cut[: stop + 1]
    return cut.rstrip()


def write_entry(text, path=OUT_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def run():
    text = one_line(REVIEW)
    if not within_limit(text):
        text = one_line(SHORTER)
    text = fit(text) or one_line(SHORTER)
    try:
        write_entry(text)
    except OSError:
        # A sandbox always mounts /output; this only keeps a local run from
        # failing outright, and still writes the review out.
        write_entry(text, Path("output/entry.txt"))


if __name__ == "__main__":
    run()
