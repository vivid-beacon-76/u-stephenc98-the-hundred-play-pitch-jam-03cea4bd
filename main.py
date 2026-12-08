from os import makedirs

ENTRY = """Name: The 3 A.M. Vending Machine
Hook: You stock a vending machine for insomniacs, and every customer gives you exactly one word to guess what they crave.
Core loop: A bleary customer taps the glass, says one word — 'salty,' 'warm,' 'something my ex liked' — and you have 30 seconds to pick one of 12 slots; a right guess pays double and earns a secret, a wrong one walks away and the machine remembers.
Why replay: Each night deals 8 of 47 possible customers with new cravings, your 12 slots restock from 60 snacks, and every secret you collect unlocks a new one-word clue for the next night."""

OUT = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    lines = text.split("\n")
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, "pitch must be 1-800 characters"
    assert len(text.split()) <= 120, "pitch must be at most 120 words"
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
