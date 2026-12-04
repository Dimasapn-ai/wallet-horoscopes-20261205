# Wallet Horoscopes for Next Week

Entry for the make.fun bounty
[Wallet Horoscopes for Next Week](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969).

## What it does

`main.py` writes a single line — at most 20 words — to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`): next week's
horoscope for a crypto wallet, written for a tired degen who still checks
the chart at 3am.

The line:

> Next week you will check the price at 3am, feel nothing, and check again at 3:04.

## How to run

```sh
python3 main.py
```

Requires only the Python 3.13 standard library, no network access. The
program is fully deterministic: every run writes byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
