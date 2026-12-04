#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one short BTC/USD forecast (at most 280 characters) to
/output/entry.txt, as the make.fun program/v1 harness requires.

Forecast target: BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026.
The sandbox runs with no network, so the forecast is embedded here;
it was written from live prices verified on 4 Dec 2026 ~03:35 UTC:
BTC ~$52,500, down 11.4% in 24h from a $59,365 high to a $50,923 low.
"""

from pathlib import Path

ENTRY = (
    "BTC/USD $54,000 at 21:00 WIB, 5 Dec 2026. "
    "After the -11% flush from $59,365 to a $50,923 low, "
    "price is consolidating near $52,500 \u2014 an oversold bounce "
    "toward $54,000 as dip buyers defend $51k, capped below "
    "broken $55k support. "
    "Invalid below $51k, which opens $48k."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-280 chars.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
