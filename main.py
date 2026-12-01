#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line entry: writes one text to /output/entry.txt (gate: 1-199 UTF-8 chars)."""
import os

TEXT = 'It’s not ice. It’s a limited-edition glacier, hand-chilled, zero calories, and your neighbours already own two. Today only: buy one, take home the whole iceberg.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
