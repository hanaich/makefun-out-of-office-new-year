"""The Funniest Out-of-Office Reply for New Year's Day — make.fun entry.

Writes one line (1-280 chars): a single-sentence New Year's Day
out-of-office reply, to /output/entry.txt.
"""
import os
import sys

LINE = (
    "Happy New Year, I'm out until Jan 2 \u2014 my resolution was to "
    "reply faster, so I'm honoring the sacred tradition of breaking "
    "it immediately."
)


def validate(text: str) -> None:
    # Gate: UTF-8, 1-280 chars, non-blank; judge: one OOO sentence.
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must be a single line, no control chars")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} outside 1-280")
    text.encode("utf-8")  # gate requires UTF-8


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output/entry.txt"
        except OSError:
            pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    validate(back)
    if back != LINE:
        raise ValueError("read-back mismatch")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
