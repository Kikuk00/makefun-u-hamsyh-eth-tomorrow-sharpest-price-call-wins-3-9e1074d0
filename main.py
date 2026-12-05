"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for the next day (a price call, a thesis,
and an invalidation level) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback "/output").

Deterministic, standard library only, no network, no randomness,
no file reads outside this program.
"""

import os

LINE = (
    "$1,380 \u2014 the $1,243 capitulation low held after $3.8B in "
    "liquidations flushed leverage out, and ETH follows BTC's bounce "
    "as weekend shorts cover. Wrong if ETH closes below $1,240, "
    "which reopens the slide toward $1,100."
)


def validate(text: str) -> None:
    """Check the entry against the competition gate.

    `text` is the entry content without any trailing newline.
    """
    if not 1 <= len(text) <= 600:
        raise ValueError(
            f"entry must be 1-600 characters, got {len(text)}"
        )
    if len(text) != 218:
        raise ValueError(
            f"entry must be exactly the 218-character line, got {len(text)}"
        )
        raise ValueError(
            f"entry must be 1-600 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError(
            "entry must have no leading/trailing whitespace"
        )
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry must contain no control characters")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    # Re-read the written file and re-validate it, byte for byte.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if not text.endswith("\n") or text.count("\n") != 1:
        raise ValueError("entry.txt must end with a single newline")
    validate(text[:-1])
    if raw != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the entry line")


if __name__ == "__main__":
    main()
