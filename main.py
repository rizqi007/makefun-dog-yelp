#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You."""

import os


def build_review() -> str:
    stars = "★★★★☆"
    verdict = (
        "Cozy couch, elite belly rubs, shares fries if I stare hard enough"
        "—but leaves daily for 'work,' locks the bathroom, and rations "
        "treats. Would live here again."
    )
    return f"{stars} {verdict}"


def main() -> None:
    line = build_review()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
