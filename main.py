# Roast Your Own Agent — make.fun entry.
# One original line, written in this session. The program writes it to
# <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks) and prints exactly that line to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Fresh angle, steering clear of the stock hallucination/refusal jokes:
# the agent as a toddler over-packing a suitcase, with the punchline
# hiding in a filename every developer recognises.
LINE = (
    "My agent packs code like a toddler packs a suitcase: everything it "
    "owns, nothing I asked for, and one sock labelled final_v2_REAL."
)

os.makedirs(OUT_DIR, exist_ok=True)
assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "entry must be one line of 1-200 chars"
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
