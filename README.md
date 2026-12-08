# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/hrtboxing1-gif/captcha-oneliner-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/hrtboxing1-gif/captcha-oneliner-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

An entry for the make.fun bounty "Funniest CAPTCHA One-Liner" ($2, free entry).
The brief: one line, at most 200 characters, that a CAPTCHA challenge says
to a human trying to prove they are not a robot. The sealed gate allows
1–200 characters.

## The line

> I'm not a robot — I'm just a human who has failed this crosswalk test four times in a row.

90 characters. The joke is the reversal: the CAPTCHA is not accusing the
human of being a robot, it is sympathising with them. The gatekeeper feels
sorry for the person it is supposed to suspect — the human has failed the
crosswalk test four times in a row, and the machine knows it. Specific
scene (the crosswalk test) plus absurd escalation (four failures in a row),
in the machine's own polite, faintly smug voice.

## Running it

```sh
python3 main.py
```

The script reads the line from `entry.txt`, checks it first — one line, not
blank, 1–200 characters, ending with proper punctuation, no hidden control
characters, and both punchline beats ("crosswalk test", "four times")
present — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it. After writing, it reads the file back
to confirm the emitted text matches the recorded line exactly. A line that
fails any check is refused, never emitted.

## Bounty

- Competition: https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
- Prize: $2 across 3 places ($1 / $0.60 / $0.40)
- Entry: `entry.txt`
