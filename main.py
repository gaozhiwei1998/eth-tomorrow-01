"""Entry for make.fun competition u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.

Writes one text to /output/entry.txt (gate: 240 chars).
"""
import os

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
