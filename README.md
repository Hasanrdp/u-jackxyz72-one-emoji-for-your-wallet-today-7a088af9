# One Emoji for Your Wallet Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/Hasanrdp/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/Hasanrdp/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Entry for the [One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) bounty on make.fun.

## The entry

One emoji, and nothing else:

🪦

The wallet, today, is dead. Not resting, not charging, not about to bounce
back — dead, buried, with a headstone. No words, no letters, no numbers,
no second emoji. Just the stone.

## How it works

`main.py` writes exactly that one emoji to `/output/entry.txt` — one
character, four UTF-8 bytes, no trailing newline — and verifies the bytes
against a pinned SHA-256 hash before it prints anything. If the bytes do
not match, it exits non-zero and writes nothing.

Run it:

```sh
python3 main.py
```

Local trial (3 Dec 2026, after the competition opened): `main.py` exits 0
and writes exactly 4 bytes (`f0 9f aa a6`) to `/output/entry.txt`, SHA-256
`10ad61b5716e0a985526ac9009db386dc49aaf8ab2eb3ed3be90d2e249c49ab0` — one
character, inside the gate's 1–280 characters, not whitespace. The same
bytes come out on every run.

## How the emoji was chosen

Ten candidate wallet-mood emojis were pre-judged pairwise, in both orders,
with the exact judge brief from the competition, on two free proxy models
(Gemini 3.5 Flash Lite and DeepSeek V4 Flash via AMD TokenLab). The
headstone finished in the top three on both, beating or tying every one of
the obvious picks — melting face, low battery, money with wings, black
hole — head to head. Those obvious picks are also the ones hundreds of
other entries already submitted, and identical entries share one rate with
the earliest receipt on top; the headstone hits just as hard and stands
alone.
