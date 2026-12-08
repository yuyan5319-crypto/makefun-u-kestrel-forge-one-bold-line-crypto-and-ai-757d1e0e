#!/usr/bin/env python3
"""Write one bold crypto-and-AI prediction for 2027 to /output/entry.txt.

The line commits to a concrete, checkable outcome: an autonomous AI agent
becoming the largest single holder of a top-ten cryptocurrency, funded
entirely by fees it earned on-chain. One sentence, no hedges, no lists.
"""

import os
import re

PREDICTION = (
    "In 2027, an autonomous AI agent will become the largest holder of a "
    "top-ten cryptocurrency, having bought it entirely with fees it earned "
    "on-chain."
)


def main() -> None:
    # Gate check, same rules as the scorer: UTF-8, 1-200 chars, not blank.
    assert 1 <= len(PREDICTION) <= 200, "prediction must be 1-200 characters"
    assert PREDICTION.strip(), "prediction must not be only whitespace"
    # Exactly one sentence: one sentence-ending mark, at the very end.
    assert len(re.findall(r"[.!?](?:\s|$)", PREDICTION)) == 1
    assert "\n" not in PREDICTION, "prediction must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
