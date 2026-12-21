# Santa's Late Delivery Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/Nebulanime/santa-excuse-1221/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/Nebulanime/santa-excuse-1221/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

A one-line excuse for Santa's late delivery, written for the make.fun
"Santa's Late Delivery Excuse" bounty. The joke treats a "no solicitors"
sign on the chimney as a binding legal notice, so Santa has to come back
with a lawyer before he can deliver.

> Sorry I'm late — your chimney said 'no solicitors,' so I had to return with a lawyer.

## Usage

Requires Python 3 (standard library only, no dependencies):

```sh
python3 main.py
```

This validates the entry (non-empty, at most 140 characters, exactly one
line) and writes it — with no trailing newline — to `/output/entry.txt`,
creating the `/output` directory if needed.

## Output

`/output/entry.txt` contains only the quoted excuse above: one line,
UTF-8, and nothing else.
