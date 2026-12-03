"""The Microwave's Best Excuse -- berkahmuse-2 entry.

One line in the appliance's own voice. It did the visible part
(spinning the soup like a carousel) and blames the invisible
part (the warming) on the owner's optimism. Deadpan, squarely
on the brief: cold food, plate turning the whole time.

Running this program writes that line to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "I rotated your soup like a carousel for three minutes; "
    "the warming part was your optimism doing the heavy lifting."
)

MAX_CHARS = 280


def validate(text):
    """Check the gate: UTF-8, 1-280 characters, one unpadded line."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single unpadded line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows 1-%d" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("entry.txt readback mismatch")
    print("entry.txt: %d chars, readback ok" % len(ENTRY))


if __name__ == "__main__":
    main()
