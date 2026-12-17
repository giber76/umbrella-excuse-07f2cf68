"""The funniest one-line excuse your umbrella gave for vanishing.

Draft pass: inside-out in public, broken ribs, dignity, new life
in a taxi -- concrete umbrella detail, in the umbrella's own voice.

Python 3, standard library only. Writes /output/entry.txt.
"""
import os
import sys

LINE = (
    "I didn't vanish: one gust flipped me inside-out in front of "
    "everyone, so I did what any umbrella with broken ribs and a "
    "shred of dignity would do -- I moved into the back of a taxi."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote entry.txt (%d chars)" % len(LINE), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
