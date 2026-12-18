"""make.fun entry: "One Line: The Fridge at Midnight".

The scene is exact before it is funny: 12:04, meatloaf, a
14-year-old's Tupperware taped shut and labeled 'DO NOT EAT —
science' in red marker. The narrator opens it "out of parental
duty" -- the respectable excuse every parent reaches for -- and
the twist reframes the whole line: there is no food and no
experiment, only a note logging the parent as the subject. "Day
3: subject caved in 4 seconds" turns three nights of restraint
into data, and "tell Mom she owes me twenty dollars" reveals the
bet behind it, so the last words land on a specific person, a
specific loss, and a kid who planned this better than the adult.
"""

import os

ENTRY = (
    "At 12:04 I opened the fridge for meatloaf, found my 14-year-old's "
    "Tupperware taped shut and labeled 'DO NOT EAT — science' in red "
    "marker, opened it out of parental duty, and found a note inside: "
    "'Day 3: subject caved in 4 seconds, tell Mom she owes me twenty "
    "dollars.'"
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
