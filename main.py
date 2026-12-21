"""Sum of squares of the even integers in the single input line.

Reads the only ``<id>.in`` file in MAKEFUN_INPUT_DIR (fallback /input)
and writes the exact sum as one decimal line to ``<id>.out`` in
MAKEFUN_OUTPUT_DIR (fallback /output).

Parity is decided from the token's last byte before any conversion:
ASCII digit codes have the same parity as the digits themselves
('0' is 48), so an odd last byte means an odd integer, whatever its
length or sign. Odd tokens -- including 1,000-digit ones -- are never
converted. Even tokens go through Python's exact big-integer parsing,
so values far beyond 64 bits stay exact.

Repeat-heavy lines take a counted path: when a sample of the first
4,000 tokens shows fewer than half as many distinct even tokens as
even tokens, each distinct even token is parsed and squared once and
multiplied by its count. The sample gate keeps the plain loop for
ordinary lines, where counting would only add hashing overhead.
"""

import os
from collections import Counter


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    tokens = data.split()
    total = 0
    if len(tokens) > 20000:
        sample = [t for t in tokens[:4000] if not t[-1] & 1]
        if len(sample) >= 100 and len(set(sample)) * 2 < len(sample):
            for token, count in Counter(
                t for t in tokens if not t[-1] & 1
            ).items():
                value = int(token)
                total += count * value * value
            tokens = ()
    for token in tokens:
        if not token[-1] & 1:  # last digit even -> integer even
            value = int(token)
            total += value * value

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "w", encoding="ascii") as fh:
        fh.write(f"{total}\n")


if __name__ == "__main__":
    main()
