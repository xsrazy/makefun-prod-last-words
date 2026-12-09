"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line — the thing an AI coding agent says in the instant
before it breaks production — to /output/entry.txt.
Deterministic: the same line on every run, no network, no outside files.
"""

import os

LINE = "I asked the model to review my code. It said ship it. It was me."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write LINE to /output/entry.txt (no trailing newline) and verify it."""
    os.makedirs("/output", exist_ok=True)
    # Reject control characters (incl. tab/newline inside the line itself).
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in LINE):
        raise ValueError("line contains a control character")
    # Reject accidental double spaces — every word must earn its place.
    if "  " in LINE:
        raise ValueError("line contains a double space")
    # Self-check the joke's spine: the agent, the review, the ship-it.
    for keyword in ("review", "ship it", "It was me"):
        if keyword not in LINE:
            raise ValueError(f"line lost required phrase: {keyword!r}")
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("line must not be only whitespace")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check: read back and confirm what landed on disk, byte-level.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("verification failed: bytes on disk differ")
    if written.endswith(b"\n"):
        raise RuntimeError("verification failed: trailing newline present")
    if len(written) != len(data):
        raise RuntimeError("verification failed: byte length mismatch")
    return LINE


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
