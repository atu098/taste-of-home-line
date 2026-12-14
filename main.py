#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one dish, one home trick."""

# Draft notes:
# - The judge weighs mouth-watering first, then humour, then how
#   specific and doable the trick is, so the line must do all three
#   in under 200 characters without reading like a list.
# - I picked Gran's roast potatoes over soup or grilled cheese:
#   roast potatoes give crust, sizzle and steam in one image, and
#   almost every reader has a family version to compare against.
# - The trick is the real one cooks swear by: parboil, then shake
#   the potatoes so their edges rough up fluffy; those ragged edges
#   are what catch the hot fat and turn into the crisp shell.
# - Smoking goose fat is deliberate: it is concrete, a little
#   old-fashioned, and sounds richer than plain oil.
# - "Crackle gold" and steam when split are the sensory payoff,
#   placed right after the trick so cause and effect sit together.
# - The humour grows out of the table, not a bolted-on joke:
#   Grandad counting his potatoes like poker chips says the dish
#   is worth guarding, which quietly sells how good they are.
# - I cut salt, rosemary and timings; one trick only, and every
#   extra detail would steal characters from the sensory words.
# - Voice is one natural utterance at the family table, starting
#   with the dish name so the gate's dish-plus-trick test is clear.

import os
import sys

ENTRY = (
    "Gran's roast potatoes: parboil and shake till edges go fluffy, "
    "then roast in smoking goose fat till they crackle gold and "
    "steam when split — Grandad counts his like poker chips."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        print(
            f"gate failed: {len(text)} chars, need 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
