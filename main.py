#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to a friend after their first crypto
mistake — one honest lesson, real encouragement — to /output/entry.txt,
exactly the text below, byte for byte.

The letter names how the mistake feels, passes on the one rule that
would have saved the writer the most, and leaves the friend steadier.
"""

import os

ENTRY = (
    "Dear friend, I know how this feels \u2014 the sting of watching your "
    "first trade sink, the voice saying you should have known better. "
    "You didn't. Nobody does, the first time. The lesson I wish someone "
    "had told me: never put in money you need for rent, and never decide "
    "anything at 2 a.m. while the chart is red. That one rule would have "
    "saved me more than any tip ever did. You lost some money, not your "
    "judgment. Dust yourself off, keep the lesson, and go again \u2014 "
    "smaller, calmer, and a little wiser. I'm here. \u2014 Me"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
