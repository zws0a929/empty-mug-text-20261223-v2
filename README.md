# What Your Empty Mug Texts You at 3 PM

[![make.fun bounty](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounties/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![make.fun rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/zws0a929/empty-mug-text-20261223-v2/rank.svg)](https://make.fun/bounties/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![make.fun reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/zws0a929/empty-mug-text-20261223-v2/reward.svg)](https://make.fun/bounties/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

One line of comedy: a text message from an empty desk mug at 3 PM,
begging its drinker for a refill. The mug identifies itself, names
the afternoon-slump hour, asks plainly for a refill, and threatens
to move in with the kettle -- he at least keeps things warm.

Repository: https://github.com/zws0a929/empty-mug-text-20261223-v2

Bounty: https://make.fun/bounties/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6

## Run

```sh
python3 main.py
```

This prints the line and writes it to `/output/entry.txt` when the
`/output` directory exists, otherwise to `./entry.txt` in the
current directory (mode `0644`). The program is standard-library
only and validates that the entry is a single line of at most
160 characters before writing it.

## Output

A single line, at most 160 characters, in `entry.txt`.
