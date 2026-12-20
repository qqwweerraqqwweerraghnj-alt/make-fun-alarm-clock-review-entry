"""Funniest One-Line Alarm Clock Review entry.

Drafts considered (each checked against the 140-character gate):
- lighthouse glow vs. 6:30 scream: vivid, but the clock is scenery.
- worn-smooth snooze button: specific, but no turn at the end.
- eviction + nine-minute appeals: funny, yet "appeal" needs a beat.
Winner keeps the review format ("Five stars"), the concrete 6:30 and
nine-minute snooze, and lands the twist: renting my own bed back.
"""
import os

REVIEW = (
    "Five stars: at 6:30 it evicts me from sleep, then rents my own "
    "bed back in nine-minute snooze installments."
)


def main() -> None:
    # Gate guard: one line only, 1-140 characters, no stray whitespace.
    assert REVIEW == REVIEW.strip() and "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
