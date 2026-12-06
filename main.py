"""Confident-citation one-liner; the turn lands in the final words."""

from pathlib import Path

JOKE_PARTS = [
    "My AI agent is so confident that when it hallucinates a citation,",
    "the paper apologizes for not existing.",
]


def build_entry() -> str:
    entry = " ".join(JOKE_PARTS)
    assert entry == entry.strip() and "\n" not in entry
    assert 1 <= len(entry) <= 280, len(entry)
    return entry


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
