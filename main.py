#!/usr/bin/env python3
"""Deliver one grandpa text.

The angle: grandpa has been told he texts too loud, so he
announces that he is whispering -- and then shouts the most
grandpa news imaginable in all caps, about the thermostat,
signed the way grandpas sign a text. The laugh lands on the
final words, and every word before it sets up the collision
between the whisper and the caps.
"""

import os
from pathlib import Path

LINE = (
    "Grandma says I text too loud, so I'm whispering: "
    "THE THERMOSTAT IS AT 68 AND NOBODY DIED. - Grandpa"
)
LIMIT = 200


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("the text must fit on one line")
    if not text or len(text) > LIMIT:
        raise ValueError(f"the text is {len(text)} chars, limit is {LIMIT}")
    if "whispering:" not in text:
        raise ValueError("the whisper setup must stay in the line")
    if "THE THERMOSTAT IS AT 68" not in text:
        raise ValueError("the shouted thermostat news must stay in the line")
    if not text.endswith("- Grandpa"):
        raise ValueError("grandpa signs his texts")
    shouted = text.split("whispering:", 1)[1]
    letters = [c for c in shouted if c.isalpha()]
    if not letters or sum(c.isupper() for c in letters) < len(letters) * 0.8:
        raise ValueError("the whisper must still come out shouted")
    return len(text)


def main():
    count = validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({count} characters, written to {destination})")


if __name__ == "__main__":
    main()
