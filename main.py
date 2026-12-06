"""Last $100 entry for make.fun.

Angle vs the judge criteria: the line itemizes the full $100 into three
concrete buys (bus tickets, fish and chips, a disposable camera) so the
spend is exact, then turns on a held-back family question — a father who
crossed an ocean at 19 and never talks about it. Plain words, one vivid
scene (dawn bus, pier, camera), and a final clause a stranger can repeat:
finally asking what he was running from.
"""

import os
from pathlib import Path

LINE = (
    "$45 for two dawn bus tickets to the coast, $30 for fish and chips "
    "on the pier, $25 for a disposable camera — I'd watch my dad face "
    "the ocean he crossed at 19 and never mentions, and finally ask "
    "what he was running from."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} out of range"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
