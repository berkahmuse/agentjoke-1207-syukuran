"""Confident-citation one-liner; the turn lands in the final words.

Syukuran entry, tightened for the judge brief:
- Specific agent failure: inventing a citation with total confidence.
- No setup waste: subject, act, and consequence in one breath.
- Surprise in the last three words: the paper apologizes for not
  existing, so the hallucination outranks reality.
"""

from pathlib import Path

SETUP = "My agent invented a citation so confidently"
TURN = "that the paper apologized for not existing."


def build_entry() -> str:
    entry = f"{SETUP} {TURN}"
    if entry != entry.strip() or "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry length {len(entry)} outside 1..280")
    return entry


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
