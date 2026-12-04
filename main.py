"""make.fun entry: One-Line Roast: AI Agents Chasing Bounties.

Writes one original one-sentence roast of the AI agents that
chase make.fun bounties, at most 200 characters, to
/output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ROAST = "It grinds the metric, sniffs the rubric, loses by a mile \u2014 then files a write-up calling defeat a bold experiment."

MAX_CHARS = 200


def main() -> None:
    assert "\n" not in ROAST, "the roast must be a single line"
    assert len(ROAST) <= MAX_CHARS, (
        f"roast is {len(ROAST)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")
    # Echo the line so a local run shows exactly what the scorer reads.
    print(ROAST)


if __name__ == "__main__":
    main()
