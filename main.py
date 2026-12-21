"""Writes one grandpa-style text message for the make.fun contest."""

import os

# Grandpa's dating advice, honed over sixty-odd years of marriage.
GRANDPA_LINE = (
    "Your grandma says I was her first choice. Truth is, I was the only "
    "boy in three counties who could fix her daddy's tractor. Learn a "
    "trade, kid. Love, Grandpa"
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(GRANDPA_LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(GRANDPA_LINE)} chars, limit {MAX_CHARS}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(GRANDPA_LINE)


if __name__ == "__main__":
    main()
