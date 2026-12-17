"""Router confession one-liner for make.fun.

The router's first words: a deadpan grudge about a taped-over blinking
light, delivered as the reason it dies at every finale.
"""

import os

LIMIT = 280

ENTRY = (
    "I die during every finale because you taped my blinking light "
    "shut and called it 'sleep mode' \u2014 I was screaming."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate(entry):
    assert entry.strip() == entry and entry, "entry must be non-empty, unpadded"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1-{LIMIT}"
    return entry


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} written={path}")


if __name__ == "__main__":
    main()
