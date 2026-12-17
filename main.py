#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, at most 160 characters.

An alibi is courtroom language, so the pillow testifies like a
defendant who has rehearsed this.  Its whole defence is one small,
precise act -- it fluffed itself once, at 6:58 -- after which every
choice belonged to the owner, who looked at employment and at the
pillow and chose the pillow.  The closing argument is anatomical:
blame his neck.  A pillow has no hands; it cannot push anyone out of
bed, and it knows exactly how innocent that makes it sound.

Writes the line to /output/entry.txt.  Standard library only.
"""

import os

ENTRY = (
    "Your honor, I fluffed myself once at 6:58. He chose me over "
    "employment. Blame his neck; I have no hands to push him off."
)


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry is {len(line)} characters"
    assert "\n" not in line, "the alibi is one line"
    # Testimony, not narration: it opens by addressing the court.
    assert line.startswith("Your honor,")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
