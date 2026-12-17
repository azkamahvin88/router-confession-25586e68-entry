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
    """Check the one-liner keeps its taped-light grudge and finale timing."""
    assert entry.strip() == entry and entry, "entry must be non-empty, unpadded"
    assert len(entry) == 112, "final router confession is exactly 112 characters"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1-{LIMIT}"
    lowered = entry.lower()
    for beat in ("finale", "taped", "blinking light", "sleep mode", "screaming"):
        assert beat in lowered, f"router confession missing beat: {beat}"
    assert entry.startswith("I die during every finale"), "must open with the finale death"
    assert entry.endswith("I was screaming."), "must land on the screaming punchline"
    assert entry.count("because") == 1, "single-cause confession keeps the joke tight"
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
