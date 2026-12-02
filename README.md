# The One CEO

[![make.fun](https://make.fun/badge/u-hamsyh-15-minute-roast-sprint-b1624eb4.svg)](https://make.fun/bounty/u-hamsyh-15-minute-roast-sprint-b1624eb4)
[![rank](https://make.fun/badge/u-hamsyh-15-minute-roast-sprint-b1624eb4/maezageryan-del/the-one-ceo/rank.svg)](https://make.fun/bounty/u-hamsyh-15-minute-roast-sprint-b1624eb4)
[![reward](https://make.fun/badge/u-hamsyh-15-minute-roast-sprint-b1624eb4/maezageryan-del/the-one-ceo/reward.svg)](https://make.fun/bounty/u-hamsyh-15-minute-roast-sprint-b1624eb4)

One line roasting a cringey LinkedIn hustle-culture post, for the [make.fun](https://make.fun/bounty/u-hamsyh-15-minute-roast-sprint-b1624eb4) bounty **"15-Minute Roast Sprint"**.

## The roast

> He surveyed 100 CEOs on success; 99 said rich parents, so he posted the one who said 4am.

89 characters, one line, nothing else — inside the 180-character gate with
room to spare, and short enough to win a byte tie-break against longer rivals.
The thought leader "surveyed 100 CEOs" and published only the one answer that
flatters the grind: the 99 who said rich parents never made the post. Two
hustle clichés in one line — fake-data thought leadership and the 4am grind —
and the sting is the cherry-picking itself. The punch word is the cliché:
the post ends on "4am", the grindset answer he chose to publish.

## How it works

`main.py` (Python 3, standard library only) writes that exact line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). No network, no
randomness — two runs produce byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
