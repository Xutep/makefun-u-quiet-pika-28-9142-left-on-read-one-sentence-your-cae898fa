"""Write one excuse for leaving someone on read.

The whole entry is a single sentence, kept short enough for the
competition gate and plain enough to stand on its own.  Running this
file writes that sentence to /output/entry.txt when the grader's
output directory is available, and to ./entry.txt otherwise, so the
same command also works in a plain local checkout.
"""

import os

EXCUSE = (
    "Sorry, I read it while juggling a hot casserole, put my phone "
    "down to save dinner, and by dessert I was too ashamed to admit "
    "you had been outranked by baked pasta."
)


def output_path():
    """Return where the sentence belongs for this run."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    """Write the excuse, then echo it so a local run shows its result."""
    assert 1 <= len(EXCUSE) <= 240
    assert EXCUSE.endswith(".")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
