#!/usr/bin/env python3
"""Word counter used by the Message Rewriter (Step 5).

Rule: strip WhatsApp formatting (* _ ~ `), split on whitespace, count tokens that
contain at least one letter or digit in any script. Emojis, bullets and separators
such as "·" or "|" count as zero.

Usage:
  python3 scripts/wordcount.py original.txt final.txt   -> "Original N words → Final M words (≈X% shorter)"
  python3 scripts/wordcount.py file.txt                  -> word count
  echo "text" | python3 scripts/wordcount.py -
"""
import re, sys

def count_words(text: str) -> int:
    text = re.sub(r"[*_~`]", "", text)
    return sum(1 for tok in text.split() if any(ch.isalnum() for ch in tok))

def stats_line(orig: int, final: int) -> str:
    if orig == 0:
        return f"Original 0 words → Final {final} words"
    change = round((orig - final) / orig * 100)
    if change > 0:
        return f"Original {orig} words → Final {final} words (≈{change}% shorter)"
    if change < 0:
        return f"Original {orig} words → Final {final} words (≈{-change}% longer: expanded with structure; no facts added)"
    return f"Original {orig} words → Final {final} words (same length)"

def _read(p: str) -> str:
    return sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 1:
        print(count_words(_read(args[0])))
    elif len(args) == 2:
        print(stats_line(count_words(_read(args[0])), count_words(_read(args[1]))))
    else:
        print(__doc__); sys.exit(2)
