"""One Instant Noodle Pack, One Genius Upgrade.

Builds the entry line from named parts, checks it against the
competition's 1-180 character gate, and writes it to /output/entry.txt.
"""

MAX_CHARS = 180

SWAP = "Skip the flavour packet, crack in an egg and a spoon of peanut butter"
PAYOFF = "the broth turns silky, the egg poaches right in it,"
PUNCH = "and thirty cents suddenly tastes like you meant it."


def build_line() -> str:
    return " ".join([SWAP + " —", PAYOFF, PUNCH])


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
