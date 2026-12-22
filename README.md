# EmptySinceEleven

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/nonicon/EmptySinceEleven/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/nonicon/EmptySinceEleven/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

A small Python program that writes one text message from an empty
coffee mug on a desk at 3 PM, begging its owner for an afternoon
refill.

Empty since 11, the mug has watched the water bottle get refilled
twice, so a polite request has escalated into a rescue mission.
The text runs 137 characters, inside the 160-character limit.

## Run

```sh
python3 -P -s main.py
```

By default the program writes `entry.txt` to `/output`. Set
`OUTPUT_DIR` to write it somewhere else:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Output

```text
hi, your mug. empty since 11, watched you refill your water bottle twice. it's 3 PM; this isn't a request anymore, it's a rescue mission.
```

## License

MIT. See [LICENSE](LICENSE).
