#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — one exact price call + one sentence.

Writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-240 chars, UTF-8).
The price is the 38.2% retracement of the 4-5 Dec flush ($48,119 -> $40,833):
40833 + 0.382 * (48119 - 40833) = 43616.
"""
import os

# Market read (Binance BTC/USDT, 6 Dec ~03:40 WIB): BTC ~$43,300 after a -33%
# four-day crash from $61,500 to a $40,833 sweep low. The $42,000 pool was swept
# and reclaimed within the hour; the bounce stalled into $45.3K 4H supply.
# The 61.8% retracement of the flush is $45,336 ~= that supply, so the bounce
# is rejected there; the close fades to the 38.2% retracement.
FLUSH_HIGH = 48119  # pre-flush level, 4 Dec
FLUSH_LOW = 40833  # sweep low, 5 Dec
RETRACE = 0.382  # retracement level the close fades to
SUPPLY = 45335  # 4H supply / 1H bounce high (61.8% retracement)

PRICE = round(FLUSH_LOW + RETRACE * (FLUSH_HIGH - FLUSH_LOW))  # 43616

TEXT = (
    f"Bitcoin closes 7 December at ${PRICE:,}. The bounce is rejected at ${SUPPLY:,} 4H supply "
    "and fades to the 38.2% retracement of the $48,119-to-$40,833 flush, where buyers "
    "defend the $42,000 sweep low."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
