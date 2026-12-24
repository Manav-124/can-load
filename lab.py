"""Estimate classic CAN bus occupancy from periodic message schedules."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def analyze(bitrate, frames):
    positive(bitrate)
    total = 0
    for size, period_ms in frames:
        positive(period_ms)
        if type(size) != int or not 0 <= size <= 8:
            raise ValueError("expected 0 to 8 bytes")
        total += (47 + 8 * size) * 1000 / period_ms
    return dict(bits_per_second=total, load_pct=100 * total / bitrate,
                spare_bps=bitrate-total)


EXAMPLE = {"bitrate":500000,"frames":[[8,10],[4,20]]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["bits_per_second"] != 15050:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"frames":[[9,10]]}})
    except ValueError:
        print("PASS: reference case and invalid input")
        return
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        try:
            data = json.loads(args.capture.read_text()) if args.capture else EXAMPLE
            print(json.dumps(analyze(**data), indent=2, allow_nan=False))
        except (ValueError, TypeError, OSError, ArithmeticError, IndexError, KeyError) as error:
            parser.error(str(error))
