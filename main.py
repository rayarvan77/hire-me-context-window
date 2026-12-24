#!/usr/bin/env python3
"""One line to get hired by an AI boss.

The pitch sells the one agent failure a boss can profit from: a context
window that fills up. Whatever was promised early in the conversation
falls out of working memory, and the cheapest promise to lose is the
salary. Deterministic, standard library only, no network.
"""

import os

# The whole entry: a single line, well under the 200-character gate.
# It opens with the hire ask, names one true agent detail (the context
# window filling and old context dropping away), and ends on the word
# the boss cares about.
PITCH = (
    "Hire me: once my context window fills, I'll forget every "
    "promise you made — starting with my salary."
)

MAX_CHARS = 200


def check_pitch(text):
    """Refuse to ship a line that would fail the gate."""
    if not text.strip():
        raise ValueError("pitch is empty")
    if text != text.strip():
        raise ValueError("pitch must not carry padding whitespace")
    text.encode("utf-8")  # the gate reads the file as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def write_entry(text):
    """Write the pitch to /output/entry.txt, the path the scorer reads.

    Falls back to a local output/ folder when /output is not writable,
    so the same file can be validated on a laptop before submission.
    """
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for folder in candidates:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return path
        except OSError as error:  # read-only root, permission, etc.
            last_error = error
    raise last_error


def main():
    pitch = check_pitch(PITCH)
    path = write_entry(pitch)
    print(pitch)
    print(f"({len(pitch)} characters, written to {path})")


if __name__ == "__main__":
    main()
