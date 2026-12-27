#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being
Slow on Monday (make.fun).

Writes one original line (<=160 chars) to /output/entry.txt: the
coffee machine's own excuse for dragging on Monday morning.

Three beats, matching the judge's brief:
  1. voice  — the machine speaks through its grinder and beans;
  2. excuse — Monday is the cause, seen on the owner's calendar;
  3. punch  — hazard pay, paid out one drip at a time, last word.
Fresh angle (a labour dispute inside the machine), not the stock
"need a break / warming up / hate Mondays" excuses the brief warns
against. No network, no secrets, deterministic.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

BEATS = {
    "voice": "Sorry, my grinder read your Monday calendar,",
    "excuse": "the beans demanded hazard pay,",
    "punch": "and I'm paying it one drip at a time.",
}

STOCK_PHRASES = ("need a break", "warming up", "hate mondays", "not a morning")


def build_line(beats=BEATS) -> str:
    return " ".join(beats[k].strip() for k in ("voice", "excuse", "punch"))


def self_check(line: str) -> str:
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")
    lowered = text.lower()
    if "monday" not in lowered:
        raise ValueError("line is not a Monday excuse")
    # Judge criterion 3: unmistakably this machine, not any appliance —
    # require grinder, beans AND drip, so the voice cannot drift generic.
    missing = [w for w in ("grinder", "beans", "drip") if w not in lowered]
    if missing:
        raise ValueError(f"line lacks coffee-machine voice: {missing}")
    if any(p in lowered for p in STOCK_PHRASES):
        raise ValueError("line uses a stock excuse")
    # Punch must land on the final words, with nothing trailing it.
    if not text.endswith("one drip at a time."):
        raise ValueError("punch does not land on the last words")
    if "\n" in text:
        raise ValueError("line is not one line")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main(argv=None) -> int:
    path = (argv or [None])[0] if argv else None
    target = path or os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    try:
        line = self_check(build_line())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, target)
    print(f"wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
