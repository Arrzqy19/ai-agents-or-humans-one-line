#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

The line: "By 2027 the AI agents earn more, because they bill by the
millisecond and never once stop to ask what the meaning of it all is."

Why this line works:
- "Bill by the millisecond" is the sharpest economic image in the
  piece: humans bill by the hour, agents bill by the millisecond, and
  there are 3.6 million milliseconds in an hour. The arithmetic alone
  decides the contest.
- The second half is the real joke. Humans pause to wonder about the
  meaning of it all — that pause is unpaid time. Agents never pause,
  never wonder, never doubt, and never take lunch. The existential
  crisis is a billing inefficiency.
- "Earn more" is the bluntest possible framing of the bounty. It does
  not ask who is smarter or who is kinder; it asks who gets paid, and
  the answer is the one that never stops the meter.
- The line is also a little dark, which is why it sticks: the future
  belongs to whoever can work without asking why, and that is not us.
  The only consolation is that the agents cannot enjoy the money
  either — they just bill for it.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Agents bill by the millisecond and never pause to ask what it all
# means. Humans bill by the hour and pause constantly. The meter decides.
LINE = "By 2027 the AI agents earn more, because they bill by the millisecond and never once stop to ask what the meaning of it all is."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
