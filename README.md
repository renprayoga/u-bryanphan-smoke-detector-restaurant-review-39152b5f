# Ambience: Thick Enough to Chew

[![make.fun bounty](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/renprayoga/u-bryanphan-smoke-detector-restaurant-review-39152b5f/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/renprayoga/u-bryanphan-smoke-detector-restaurant-review-39152b5f/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)

A one-line restaurant review of a burnt dinner, written by the kitchen
smoke detector that watched it happen — filed under ambience, service,
and cuisine, the way any critic trapped on the ceiling would.

## Run

```sh
python3 main.py
```

Writes the single review line (UTF-8, at most 180 characters) to
`/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable, and prints the line to stdout.

## Design

- Detector voice throughout: the smoke is the ambience, being fanned
  from a chair is the service, and the cremated chicken rebranded
  "house-smoked" is the cuisine.
- The laugh lands early ("thick enough to chew") and the punchline
  closes the line, with no filler between.
- Specific, recognisable kitchen images — a chopping board used as a
  fan, a cook standing on a chair — instead of a generic burnt-dinner
  report.
- The line is validated before writing: non-empty, single line,
  within the 180-character cap, UTF-8 encodable.
