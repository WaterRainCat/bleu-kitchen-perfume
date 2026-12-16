#!/usr/bin/env python3
"""Write the Bleu-inspired kitchen perfume recipe to entry.txt.

Stdlib only, deterministic. Output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os
import sys
from pathlib import Path

RECIPE = """Kitchen Perfumery: Bleu-Inspired Fresh-Woody Perfume

Makes about 30 g, roughly 18% fragrance oils.

Top: lemon oil 1.2 g, grapefruit oil 1.0 g
Heart: mint oil 0.3 g, ginger oil 0.6 g
Base: cedarwood oil 1.0 g, sandalwood oil 0.8 g, incense oil 0.4 g
Carrier: perfumer's alcohol 24.7 g

1. Weigh base oils into a clean glass bottle; add ginger and mint, then lemon and grapefruit.
2. Add alcohol, cap, and shake gently for 30 seconds until clear.
3. Macerate cool and dark for 14 days, shaking daily the first week.
4. Rest 2 days, then decant into a spray bottle, leaving sediment behind.
5. Patch test: spray your inner elbow, wait 24 hours, and stop if redness or itching occurs. Avoid eyes and broken skin; keep from flame.
"""


def validate(text: str) -> None:
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    for ch in text:
        if ord(ch) < 32 and ch != "\n":
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    text.encode("utf-8")  # raises if not encodable
    # Brief compliance: every allowed note, the carrier, maceration,
    # and the closing patch test must actually be present.
    lowered = text.lower()
    required = (
        "lemon", "grapefruit", "mint", "ginger", "cedarwood",
        "sandalwood", "incense", "perfumer's alcohol",
        "macerate", "patch test",
    )
    missing = [term for term in required if term not in lowered]
    if missing:
        raise ValueError(f"recipe is missing required terms: {missing}")
    if lowered.rfind("patch test") < lowered.rfind("macerate"):
        raise ValueError("patch-test safety note must come after maceration")


def main() -> int:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(RECIPE, encoding="utf-8", newline="\n")

    read_back = out_path.read_text(encoding="utf-8")
    if read_back != RECIPE:
        raise RuntimeError("read-back mismatch: written file differs from recipe")
    validate(read_back)
    print(f"wrote {out_path} ({len(read_back)} characters, {len(read_back.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
