"""One-line pitch tagline for the bounty-winning agent.

Writes the final tagline to /output/entry.txt as UTF-8 with no
trailing newline, guarded against the competition gate:
1-140 characters, a single line, not whitespace only.
"""

import os

LINE = "You post. It ships. It wins. You get paid—before the coffee cools."
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check `line` against every gate rule, raising on any breach.

    The sealed gate reads /output/entry.txt as UTF-8 and accepts
    1-140 characters that are not whitespace only. The guard is
    deliberately stricter than the gate: it also rejects embedded
    line breaks and leading/trailing whitespace, so the written
    file can never be read back as a different entry than the one
    that was validated here.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if len(line) < 1:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry must be at most %d characters, got %d"
            % (MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc
    if encoded.decode("utf-8") != line:
        raise ValueError("entry must round-trip through UTF-8")
    return line


def guard(line):
    """Return `line` unchanged if it passes the gate, else raise."""
    return validate(line)


def main():
    text = guard(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
