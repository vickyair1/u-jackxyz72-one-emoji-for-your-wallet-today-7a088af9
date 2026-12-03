[![competition](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/vickyair1/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/vickyair1/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

# One Emoji for Your Wallet Today

An entry for [make.fun's "One Emoji for Your Wallet Today" bounty](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9): exactly one single emoji showing what your wallet looks like today, judged pairwise on a published judge brief. The top placed emoji takes the whole reward.

## The emoji

🫥

The dotted line face (U+1FAE5): the wallet has not merely melted or run low — it has vanished, leaving only the dotted outline of where the balance used to be. One codepoint, four UTF-8 bytes, nothing else in the entry file.

## Run

```
python3 main.py
```

Writes the emoji byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates before writing: exactly one codepoint (U+1FAE5, no ZWJ sequence, no variation selector, no padding), UTF-8 round-trip, inside the 1–280 character gate. Deterministic across runs; standard library only.
