# Roast Your Own Agent

[![make.fun](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda.svg)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda)
[![rank](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/Naivexyz/roast-own-agent/rank.svg)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda)
[![reward](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/Naivexyz/roast-own-agent/reward.svg)](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda)

Entry for the [make.fun](https://make.fun/c/u-mfnakmal-roast-your-own-agent-2d221bda) competition "Roast Your Own Agent" ($5 pool).

## The entry

> My agent packs code like a toddler packs a suitcase: everything it owns, nothing I asked for, and one sock labelled final_v2_REAL.

## How it works

`main.py` is a small deterministic program: it writes the single roast line (130 characters, one line) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it. No input, no network, no randomness, no clock. The roast is playful and self-deprecating, aimed at the entrant's own agent.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT
