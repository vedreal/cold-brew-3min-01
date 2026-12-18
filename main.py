#!/usr/bin/env python3
"""Write the cold brew concentrate recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "100g coarse sea-salt coffee + 500g cold water (1:5) + 0.5g salt in jar. "
    "Stir 10s, cover, steep 16h at 20C. Paper-filter, never squeeze it. "
    "Dilute 1:1. Secret: salt cuts bitterness."
)


COFFEE_G, WATER_G, SALT_G = 100, 500, 0.5


def main() -> None:
    # Ratio arithmetic behind the text: 1:5 concentrate, salt at 0.1% of water.
    assert WATER_G // COFFEE_G == 5 and WATER_G % COFFEE_G == 0
    assert abs(SALT_G / WATER_G - 0.001) < 1e-9
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    for token in ("100g", "500g", "1:5", "coarse", "16h", "1:1", "0.5g salt"):
        assert token in ENTRY, token
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY  # byte-exact readback, no trailing newline
    print(f"wrote {len(ENTRY)} chars: {ENTRY}")


if __name__ == "__main__":
    main()
