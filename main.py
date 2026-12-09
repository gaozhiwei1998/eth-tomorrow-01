"""Entry for make.fun competition u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.

Writes one text to /output/entry.txt (gate: 240 chars).
"""
import os

# Anchored on ETH ~$1,440 at submission time (Finnhub 1448.41 USDT 2026-12-09 11:13 UTC;
# Darvas composite $1,440.42 09:19 UTC; Dec 8 close $1,429.18). Target $1,470 sits just
# above the 24h high ($1,467.20); invalidation $1,425 sits below the Dec 8 close.
LINE = 'ETH pushes to $1,470 by tomorrow\'s close as the Dec 10 CPI print cools rate fears; call is dead if ETH breaks below $1,425.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
