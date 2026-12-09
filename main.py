"""Best Excuse Wins — make.fun entry (program/v1).

Writes a single sentence to <MAKEFUN_OUTPUT_DIR>/entry.txt:
the funniest excuse for missing a deadline. The line is a fixed
constant, so the program is fully deterministic, uses only the
Python standard library, and touches no network.
"""

import os


# One sentence, specific and unexpected, sayable out loud.
# (Gate: 1-140 UTF-8 characters, not only whitespace.)
EXCUSE = (
    "My neighbour's parrot learned to imitate my alarm clock perfectly, "
    "so I slept through the real one convinced it was still 3 in the morning."
)


def validate(line: str) -> str:
    """Enforce the competition constraints on one entry line.

    Exactly one line, exactly one sentence (a single terminating
    period), and 1-140 characters. Returns the line unchanged.
    """
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(line) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(line)
        )
    return line


def main() -> None:
    """Write the excuse line to entry.txt with no trailing newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = validate(EXCUSE)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
