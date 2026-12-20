# The Funniest Text Your Dog Would Send You

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/estrada6189/dog-text-one-liner/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/estrada6189/dog-text-one-liner/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

One text message, 160 characters or fewer, written as if a dog had a phone and texted its owner. The dog is loyal, observant, and — like every dog — ultimately motivated by food.

> You cried in the kitchen Tuesday and gave me half a meatball. I have not told the cat. I will trade silence for the other half.

**Verified count:** 127 characters (gate: 1–160 chars, single line).

## Explanation

The dog witnessed a private moment: its owner crying in the kitchen on Tuesday, sharing half a meatball. That is exactly the kind of moment only a dog is present for — dogs are there at 11 p.m. in the kitchen when nobody else is. The dog has kept the secret from the cat, the household's other resident and natural rival. But loyalty has a price, and the price is the other half of the meatball. The comedy comes from the collision of genuine intimacy and pure food economics: the dog was there for the tears, and the dog would also like the rest of the meatball.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line and 1–160 characters, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dog-text-test python3 -P -s main.py
cat /tmp/dog-text-test/entry.txt
```
