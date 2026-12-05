#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for Dec 6 to /output/entry.txt.
Call: ETH pinned near $1,300 in the post-flush vacuum.
"""
import os

ENTRY = (
    "Call: ETH closes Dec 6 near $1,300, drifting inside $1,280-$1,340 \u2014 "
    "no bounce, no breakdown. Thesis: the Dec 4-5 flush wiped $3.76B of "
    "positions and reset funding to neutral, so both leveraged longs and "
    "late shorts are gone; with spot ETF flows shut over the weekend, there "
    "is no marginal buyer left to fund a $1,400 reclaim and no fresh seller "
    "left to break $1,243. Thin weekend books pin price to the $1,300 round "
    "number instead. Wrong if: a 4-hour close above $1,430 (Dec 5 high) \u2014 "
    "real spot buying returned \u2014 or below $1,243, the flush low, which "
    "reopens the cascade."
)


def main():
    # Gate check (mirrors the sealed scorer): 1-600 UTF-8 chars, not
    # only whitespace, and no trailing newline.
    if not (1 <= len(ENTRY) <= 600):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-600 chars")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if ENTRY.endswith("\n"):
        raise SystemExit("entry must not end with a newline")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
