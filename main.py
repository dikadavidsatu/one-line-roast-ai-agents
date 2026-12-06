#!/usr/bin/env python3
"""One-line roast of overhyped AI agents.

Writes a single-sentence roast (95 characters) to /output/entry.txt.
The roast targets the autonomy hype itself: an agent that burns a
fortune in tokens on "deep thinking" and still has to ask what the
job even was. No named person or company, no recycled chatbot bits.
"""

from pathlib import Path

ROAST = (
    "My AI agent burned 40,000 tokens thinking deeply about my task, "
    "then asked me what my task was."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ROAST.strip()
    assert text, "roast must not be empty"
    assert "\n" not in text, "roast must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    assert len(text) <= 160, f"roast is {len(text)} chars, over the 160 cap"
    # The gate reads the file byte for byte: no trailing newline, so the
    # judged text is exactly the 95 characters above, nothing more.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
