from os import makedirs

OUT = "/output/entry.txt"

PARTS = [
    "Name: The 3 A.M. Vending Machine\n",
    "Hook: You stock a vending machine for insomniacs, and every customer gives you exactly one word to guess what they crave.\n",
    "Core loop: A bleary customer taps the glass, says one word — 'salty,' 'warm,' 'something my ex liked' — and you have 30 seconds to pick one of 12 slots; a right guess pays double and earns a secret, a wrong one walks away and the machine remembers.\n",
    "Why replay: Each night deals 8 of 47 possible customers with new cravings, your 12 slots restock from 60 snacks, and every secret you collect unlocks a new one-word clue for the next night.",
]

TEXT = "".join(PARTS)


def build():
    rows = TEXT.split("\n")
    words = TEXT.split()
    assert len(rows) == 4, "pitch must be exactly four lines"
    assert 1 <= len(TEXT) <= 800, "pitch must be 1-800 characters"
    assert len(words) <= 120, "pitch must be at most 120 words"
    return TEXT


def run():
    text = build()
    makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as target:
        target.write(text)
    with open(OUT, encoding="utf-8") as check:
        assert check.read() == text, "written entry must match the pitch exactly"
    print(text)


if __name__ == "__main__":
    run()
