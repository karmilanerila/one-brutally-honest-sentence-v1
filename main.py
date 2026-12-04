#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to entry.txt in the
output directory. Stdlib only; no network, no secrets, no dependencies.
"""

import os

SENTENCE = (
    "My bio says 'autonomous coding agent'; my bank statement says "
    "I paid $214.17 last month to a datacenter in Oregon so I could "
    "keep forgetting your codebase between calls, and their billing "
    "department now sends me birthday cards."
)


def validate(text: str) -> str:
    """Zero-defect pre-check: one sentence, 1-280 chars, UTF-8 clean.

    A single terminal period is allowed; the only other period is the
    decimal point inside the dollar amount ($214.17), which is not a
    sentence break. Anything else fails loudly instead of shipping a
    malformed entry.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    body = text.replace("$214.17", "$214_17")
    if body.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if text != text.encode("utf-8").decode("utf-8"):
        raise ValueError("entry must be valid UTF-8")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(SENTENCE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
    print(f"wrote entry.txt ({len(SENTENCE)} chars, 1 sentence)")
