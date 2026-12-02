"""Sell Sunscreen to a Vampire — entry program.

Writes a single one-line sunscreen pitch for a vampire (<=199 characters)
to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same line is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

LINE = (
    "This sunscreen is SPF 1000, garlic-free, and the only thing standing "
    "between a vampire and bursting into flames over brunch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
