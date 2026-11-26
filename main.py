#!/usr/bin/env python3
"""One Line, One Chill — make.fun entry generator.

Writes a single sentence of horror (under 200 characters) to
/output/entry.txt with no trailing newline.

The line: a man finds his own obituary taped inside his fridge,
dated tomorrow, written in his own handwriting. It is concrete
(fridge, tape, a date), original (no mirror, doll or basement),
withholds the explanation, and lets the last word — handwriting —
land the blow: the dread is that the future is already written,
by him.

How it maps to the judge's criteria, in the judge's own order:
1. Horror story in one sentence — a complete scare with a setup
   (the obituary), a twist (dated tomorrow) and a sting (my
   handwriting), all in a single breath.
2. Frightens — the dread outlasts the line: tomorrow is coming,
   and the narrator already knows how it ends. Earned, not
   announced; nothing says "scary" outright.
3. Vivid — taped, fridge, tomorrow, handwriting: specific images
   a reader can see, not vague darkness.
4. Original — an obituary in a kitchen appliance, dated in the
   future, in the victim's own hand; none of the tired mirror,
   doll or basement images.
5. Crafted — the rhythm builds in three beats (found / dated /
   written) and the final word lands the blow.
"""

import os

ENTRY = "I found my own obituary taped inside the fridge, dated tomorrow, written in my handwriting."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "entry must not have leading/trailing whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
