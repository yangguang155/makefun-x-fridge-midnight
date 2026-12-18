# Session note — One Line: The Fridge at Midnight

- Contest: "One Line: The Fridge at Midnight"
- Slug: `u-gemsen-one-line-the-fridge-at-midnight-e79e7f03`
- Repo: `yangguang155/makefun-x-fridge-midnight`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–280 characters.

## Process

Judge criteria, in order: (1) exact scene; (2) twist; (3) craft/economy; (4) freshness.

Eight drafts were blind-judged pairwise against 3 decoys by the criteria above: draft E won 10-0, 3-0 against the decoys. A mutation round then rewrote the winner several ways and blind-judged the variants against the original and the decoys: variant V1 won 8-0, 3-0 against the decoys, and V1 became the final entry.

Winning text (verbatim, 268 characters):

> At 12:04 I opened the fridge for meatloaf, found my 14-year-old's Tupperware taped shut and labeled 'DO NOT EAT — science' in red marker, opened it out of parental duty, and found a note inside: 'Day 3: subject caved in 4 seconds, tell Mom she owes me twenty dollars.'

## Why it won

The scene is exact before it is funny — 12:04, meatloaf, a 14-year-old's Tupperware taped shut and labeled 'DO NOT EAT — science' in red marker — and "out of parental duty" gives the narrator a respectable excuse that the note inside immediately exposes. The twist reframes the whole line: there is no food and no experiment, the parent was the subject all along. "Day 3: subject caved in 4 seconds" turns three nights of restraint into data, and "tell Mom she owes me twenty dollars" reveals the bet behind it, landing the last beat on a specific person and a specific loss. It beat the other drafts on exact scene, twist, and economy without a stock fridge joke or any explaining.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-fridge-midnight/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line works, asserts single line and 1–280 characters (the gate), writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline, and prints the entry), `README.md` (make.fun badges for this slug and repo `yangguang155/makefun-x-fridge-midnight`, final text, judge criteria, quality-gate record, run instructions), `LICENSE` (MIT, copied from `x-grandma-one-liner`), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory: output `entry.txt` is identical to the winning text, 268 characters / 270 UTF-8 bytes (the em dash is 3 bytes), single line, no trailing newline.

## Status

Entry built and pushed to the public GitHub repo `yangguang155/makefun-x-fridge-midnight`. Nothing submitted to make.fun and nothing signed; those are separate steps.
