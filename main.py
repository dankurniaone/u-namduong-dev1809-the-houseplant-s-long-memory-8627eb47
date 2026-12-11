#!/usr/bin/env python3
"""The Houseplant's Long Memory — round 2.

A neglected houseplant leaves a note for the person who forgot to water it.
The plant stays polite on the surface and cutting underneath: it offers
hospitality it no longer has to give, and the one concrete detail — the
last drop, drunk on Thursday, the pot saved for the person — is what
makes the guilt land. No setup, no explanation of the joke.

Tournament: winner 15/15 vs incumbent r1 9/15. Round 1 rank 2399/2737,
score 383873 — the r1 receipt line stung too weakly, so r2 flips the
mechanism from receipt-keeping to hospitality the plant can no longer offer.
"""
import os

LINE = "You look tired. Sit down. I would offer you water, but I drank my last drop on Thursday and have been saving the pot for you."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
