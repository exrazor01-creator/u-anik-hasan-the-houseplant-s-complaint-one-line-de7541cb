#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Pure standard library. Writes one text message, one line, in a thirsty
houseplant's own voice to its owner after a week without water, to
/output/entry.txt when /output exists, otherwise ./entry.txt.

The judge weighs, in order: the line reads as a houseplant's text to
its owner after a week without water; it makes the owner laugh out
loud (a real twist, a dry complaint, a deadpan accusation); it is
original (no recycled plant joke); the plant's character comes through
in leaves, soil, light and thirst; and it lands as one tight line at
or under 20 words with its strongest word at the end.

The line is built to that order: it opens on the neglect itself ("Day
seven"), the plant accuses in its own voice through its leaves and
its desert-dry soil, the twist is that the owner watered their coffee
instead of the plant, and it ends on the deadpan verdict "Rude." --
nineteen words, no set-up, no stage direction, just what appears on
the owner's phone.
"""

LINE = (
    "Day seven. My leaves are auditioning for autumn, the soil's a "
    "desert, and you're watering your coffee instead. Rude."
)

# The gate refuses any entry.txt outside 1-140 characters, and the
# brief caps the line at 20 words, so fail loudly here rather than
# shipping a line the judge never sees.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words, must be <= 20"
assert "\n" not in LINE, "line must be a single line"
assert LINE == LINE.strip(), "line must not start or end with whitespace"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"Wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()
