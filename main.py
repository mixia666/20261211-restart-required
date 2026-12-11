"""The honest 'Restart Required to Update' popup.

A brutally honest restart popup that interrupts someone mid-work:
40 unsaved tabs, a half-written novel, and the will to live, all
about to close without saving. Deterministic output — the same bytes
on every run, no network, no randomness.
"""

import os

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
MAX_CHARS = 199

# The popup line: the restart arrives at the worst possible moment,
# and the honesty stings because every item on the list is specific
# and real. "Will now close" beats the passive "will be closed": the
# popup is doing this to you, right now, mid-sentence. The will to
# live is the punchline — the popup knows exactly what it is taking.
LINE = "Restart required to install updates. Your 40 unsaved tabs, your half-written novel, and your will to live will now close without saving."


def check_line(text):
    """Gate: 1-199 UTF-8 chars, one line, no trailing whitespace."""
    body = text.rstrip("\n")
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(body)))
    if not body.strip():
        raise ValueError("line must not be only whitespace")
    body.encode("utf-8")
    if "\n" in body:
        raise ValueError("line must be a single line")
    if body != body.rstrip():
        raise ValueError("line must not have trailing whitespace")


def main():
    text = LINE + "\n"
    check_line(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: world-readable file.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
