# The Elevator's One-Line Excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/wantakimax6/elevator-excuse-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/wantakimax6/elevator-excuse-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Felevator--excuse--one--line-blue)](https://github.com/wantakimax6/elevator-excuse-one-line)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The Elevator's One-Line Excuse** is an entry for the
[make.fun bounty **The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors**](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
— exactly one line of English, 160 characters or fewer, in the
elevator's own first-person voice, judged on concrete petty detail, a
convincing machine voice and a punchline that lands late.

The excuse:

> I stopped between 5 and 6 on purpose: my inspection certificate expired March 14, and the inspector's form has no box for a floor that isn't one.

Most elevators blame a passenger. This one blames paperwork: its
inspection certificate expired on a specific date, so it is hiding in
the one place the inspector's form cannot describe — a floor that
isn't one. The grudge is bureaucratic, the detail is concrete, and
the laugh waits in the back half of the line. At build time every
listed submission was enumerated (55 listed, 23 texts readable, the
rest still blind/ungraded); no readable entry used an inspection,
certificate or inspector gag, and the closest themes were
button-jabbing and door-holding passengers.

## How it works

`main.py` validates the line itself — non-blank, exactly one line,
at most 160 characters (it is 145), no quotation marks around the
whole line, first person, UTF-8 — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`
where the grader reads it. It never writes inside the repository.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
