"""Release Notes From Real Life — one brutally honest changelog line.

Entry: a changelog line about the morning alarm snooze loop.
Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run.
"""

import os

ENTRY = "v1.3.2 [BUG-2041]: Snooze limited to 3 presses after users hit it 47 times. Users now set 12 alarms. Won't fix."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 160):
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    # Re-read and verify: fail loudly on any byte mismatch.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != entry:
            raise ValueError("written entry does not match validated entry")


if __name__ == "__main__":
    main()
