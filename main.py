import os
import sys

TEXT = """Lavender Table — Libre-inspired (30 g spray)

Need: 30 g spray bottle, scale (0.1 g), glass cup, paper strips, perfumer's alcohol.

Top: lavender 0.8 g, mandarin 0.5 g, blackcurrant 0.3 g, petitgrain 0.4 g.
Heart: lavender 0.7 g, orange blossom 0.6 g, jasmine 0.5 g.
Base: musk 0.8 g, vanilla 0.6 g, cedar 0.5 g, ambergris accord 0.3 g (ambroxan-style).
Oils total 6.0 g; alcohol 24 g.

1. Weigh base oils into cup, add alcohol, stir 1 minute.
2. Add heart oils; stir. Add top oils last, lavender last, so it stays bright.
3. Pour into bottle. Rest 10 days in a dark cupboard, shake daily. Day 3 check: a strip should smell of lavender over warm vanilla — if citrus still shouts, keep resting.

Patch test: dab a little on inner arm, wait 24 hours, stop if it itches. Keep from flame and eyes."""


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-800 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-800")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def verify_written(path, expected):
    """Read the entry back and confirm it round-trips byte-for-byte."""
    with open(path, encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("verify: written entry does not match expected text")
    check_gate(actual.rstrip("\n"))


def main():
    entry = normalize(TEXT)
    check_gate(entry.rstrip("\n"))
    if "--check" in sys.argv[1:]:
        print(f"check ok: {len(entry.rstrip(chr(10)))} chars, gate 1-800")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    verify_written("/output/entry.txt", entry)


if __name__ == "__main__":
    main()
