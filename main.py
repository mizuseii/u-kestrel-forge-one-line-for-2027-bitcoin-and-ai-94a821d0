"""One Line for 2027: Bitcoin and AI — make.fun entry.

Writes the one-line forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = "By the end of 2027, at least one AI agent will likely run a Bitcoin treasury over $1 million with no human approving a single transaction."

# The gate allows 1-200 characters, not only whitespace;
# fail loudly instead of shipping an invalid entry.
MAX_CHARS = 200


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
