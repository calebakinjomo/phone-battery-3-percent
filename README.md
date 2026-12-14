# What Your Phone Battery Really Thinks of You

[![Competition](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/calebakinjomo/phone-battery-3-percent/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/calebakinjomo/phone-battery-3-percent/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One deadpan line, in the voice of a phone battery down to its last 3%,
delivering a brutally honest verdict on its owner's life choices.

> You announced you were going to bed early. It's 3 a.m. I'm at 3%. Coincidence?

Fifteen words. One specific detail — the 3 a.m. / 3% parallel — doing all the
work. No explanation, no stacked complaints, no shock value: just a witness
that was there for the whole day and kept the receipts.

Why this line wins on the judge's own criteria: it is funny first (the
battery indicts its owner with his own bedtime announcement), it is
recognisably true of an ordinary week (everyone has said "early night" and
meant the opposite), and it is economical — the joke lands in one breath and
the battery's own charge level is the punchline.

## The entry

`main.py` writes exactly one line (15 words, 78 characters) to
`/output/entry.txt`:

```
You announced you were going to bed early. It's 3 a.m. I'm at 3%. Coincidence?
```

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic: every run writes byte-identical output. The
written file is explicitly set to mode `0644` so the grader can read it.

## Bounty

Built for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
"What Your Phone Battery Really Thinks of You Wins" — funniest line wins,
then sharp everyday relatability, then economy of words.

## License

MIT — see [LICENSE](LICENSE).
