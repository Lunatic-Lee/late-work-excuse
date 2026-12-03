"""One-line late-for-work excuse entry writer.

Writes the single approved excuse line to /output/entry.txt exactly as
specified: no trailing newline, no extra whitespace, nothing else.
"""

import os

ENTRY = "Sorry I'm late — my GPS took a shortcut through a parade, a farmers' market, and what I can only describe as a flash mob."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Basic shape checks before anything touches disk.
    assert ENTRY, "entry text must not be empty"
    assert ENTRY == ENTRY.strip(), "entry text must have no leading or trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry text must be exactly one line: found a newline or carriage return"
    assert len(ENTRY) <= 140, f"entry text is {len(ENTRY)} characters, over the 140-character limit"

    payload = ENTRY.encode("utf-8")
    assert len(payload) == 123, f"entry text must encode to exactly 123 UTF-8 bytes, got {len(payload)}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and compare byte for byte.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == payload, "bytes read back from entry.txt do not match the entry text"
    assert len(written) == 123, f"entry.txt is {len(written)} bytes, expected 123"

    print(f"OK: wrote {len(written)} bytes to {OUTPUT_PATH}")
    print(f"Entry: {ENTRY}")


if __name__ == "__main__":
    main()
