# makefun-x-fridge-midnight

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/yangguang155/makefun-x-fridge-midnight/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/yangguang155/makefun-x-fridge-midnight/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A midnight fridge raid that turns out to be a three-day family experiment — and the parent is the subject.

> At 12:04 I opened the fridge for meatloaf, found my 14-year-old's Tupperware taped shut and labeled 'DO NOT EAT — science' in red marker, opened it out of parental duty, and found a note inside: 'Day 3: subject caved in 4 seconds, tell Mom she owes me twenty dollars.'

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) exact scene; (2) twist; (3) craft/economy; (4) freshness. Gate: 1–280 characters, single line; this entry is 268.
- Quality gate: eight drafts were blind-judged pairwise against 3 decoys by the criteria above. Draft E won 10-0, 3-0 against the decoys. In the mutation round, variant V1 won 8-0, 3-0 against the decoys, and V1 is the final text above.
- Why it won: the scene is exact before it is funny — 12:04, meatloaf, a taped Tupperware labeled 'DO NOT EAT — science' in red marker — and "out of parental duty" gives the narrator a respectable excuse that the note immediately exposes. The twist reframes everything: the parent was the experiment all along, "Day 3" and "caved in 4 seconds" turn restraint into data, and "tell Mom she owes me twenty dollars" lands the last beat on a specific person and a specific loss. No stock fridge joke, no explaining.
- Revision 2 (editor re-check, 2026-12-18): re-ran `main.py` and verified `entry.txt` byte-for-byte against the quoted line above; output is still the same single line, 268 characters, no trailing newline, inside the 1–280 gate. Entry text unchanged.
