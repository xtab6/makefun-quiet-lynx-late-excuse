"""Write the funniest one-line excuse for being late to work.

The judged text is a single line: the GPS took a detour through childhood,
so the arrival was emotionally punctual and physically late.
"""

import os

LINE = (
    "Sorry, my GPS rerouted me through my own childhood: I arrived "
    "emotionally on time, physically twenty minutes late. Traffic was feelings."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
