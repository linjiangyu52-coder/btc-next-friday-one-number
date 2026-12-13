"""Bitcoin Next Friday: One Number, One Reason (make.fun entry).

One exact Friday price, one concrete reason: the Dec 18 quarterly
options expiry. Dealers hedging short calls at the $50k strike sell
into rallies toward that wall, and thin pre-holiday order books give
that hedging flow outsized weight, pinning the print below $50k
instead of letting short-covering run. $48,730 sits close enough to
the wall for the pin to bind, far enough below it for the hedging
sales to have done their work by the Friday close.
"""

import os
import sys

PRICE_USD = 48_730
FRIDAY = "Dec 18"

ENTRY = (
    f"BTC ${PRICE_USD:,} Friday, {FRIDAY}: quarterly expiry pins it under "
    "the $50k call wall, where dealer hedging sells every rally into "
    "thin holiday books."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if f"${PRICE_USD:,}" not in text:
        raise ValueError("entry lost its exact dollar figure")
    if FRIDAY not in text:
        raise ValueError("entry lost its Friday date")


def output_path() -> str:
    """The harness reads /output/entry.txt; fall back locally for tests."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
