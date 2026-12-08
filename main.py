"""One bold line: crypto and AI predictions for 2027.

Writes exactly one sentence, a single bold prediction about AI-routed
crypto trading by the end of 2027, to /output/entry.txt. Standard library
only; no network access, no external dependencies.
"""

import os

# The entry: one sentence, under 280 characters.
SENTENCE = (
    "By the end of 2027 every serious crypto trade will be routed by an AI "
    "that reads the chain faster than any human, and the traders who refuse "
    "to let a model check their work will be the ones paying for everyone "
    "else's edge."
)


def write_entry(path="/output/entry.txt"):
    """Write the prediction sentence to ``path``, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
