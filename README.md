# can-load

Estimate classic CAN bus occupancy from periodic message schedules.

## Run locally

Python 3.10+ · standard library only. Run these commands from this folder.

```sh
python3 lab.py
python3 lab.py --test
```

## Try a different input

Save this synthetic example as `capture.json`, change a value and run `python3 lab.py capture.json`.

```json
{
  "bitrate": 500000,
  "frames": [
    [
      8,
      10
    ],
    [
      4,
      20
    ]
  ]
}
```

## Reference output

```json
{
  "bits_per_second": 15050.0,
  "load_pct": 3.01,
  "spare_bps": 484950.0
}
```

Each pair is [payload bytes, period in ms]. Assumes standard 11-bit classic CAN data frames including intermission. Excludes stuffing, errors and retries. This is a lower bound.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
