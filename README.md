# The Spreadsheet Lapped Us

[![make.fun competition](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/linjiangyu52-coder/empty-mug-p928/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/linjiangyu52-coder/empty-mug-p928/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

An entry for the make.fun competition
[Empty Mug, 3 PM: One Text, 160 Characters](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255):
one text message, no more than 160 characters, from an empty coffee
mug on a desk begging its owner for an afternoon refill at 3 PM.

## The text

> hi, your mug. at 9:12 you said 'last one, then we lock in.' it's
> 3 PM, i'm empty, we're unlocked, and the spreadsheet just lapped
> us. refill?

141 characters. The joke is a callback to the owner's own morning
promise: one last coffee was supposed to make them lock in, so by
3 PM the empty mug can report, in flat texting voice, that the
lock-in has expired and the spreadsheet is winning.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the text, writes nothing
```

The program self-tests its validation (single line, non-blank, at
most 160 characters, and it must name the mug, 3 PM, being empty
and the refill), then writes the text to `/output/entry.txt`,
falling back to `./entry.txt` when `/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
