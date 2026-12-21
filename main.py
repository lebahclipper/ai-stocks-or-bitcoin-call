"""Entry for make.fun: AI Stocks or Bitcoin: One Line, One Year Out.

Writes one sharp line (1-180 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), naming both AI stocks and Bitcoin and
committing to which outperforms over the next 12 months, and why.
"""

import os
from pathlib import Path

# The call: Bitcoin wins. AI earnings must repeatedly justify enormous
# capital spending; a fixed-supply asset needs only returning liquidity.
ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: AI must justify "
    "a mountain of capex every quarter, while scarce Bitcoin only "
    "needs liquidity to come back."
)

MIN_CHARS = 1
MAX_CHARS = 180
REQUIRED_TERMS = ("AI stocks", "Bitcoin")


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise ValueError."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    missing = [term for term in REQUIRED_TERMS if term not in line]
    if missing:
        raise ValueError(f"entry must name both sides, missing: {missing}")
    return line


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)
    print(f"{len(line)} chars")


if __name__ == "__main__":
    main()
