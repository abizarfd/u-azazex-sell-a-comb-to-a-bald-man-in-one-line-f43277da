# The Fire Drill

make.fun entry for **"Sell a Comb to a Bald Man in One Line"**
(`u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da`).

## The line

> Fire extinguisher, $49, for the dragon who keeps setting off his own smoke alarm.

81 characters, one line, UTF-8. A fire extinguisher pitched dead
straight to a dragon: the thing, a credible price, and a reason a
buyer could act on — his own smoke alarm keeps going off.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/out.txt python3 main.py   # local check
python3 main.py --audit    # gate-check every candidate variant
```

Stdlib only. The program validates the gate (1–199 characters, not
whitespace-only, single line) and exits non-zero without writing
anything if the line fails.
