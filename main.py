"""Cron Job Confessions — make.fun entry.

Writes a one-line excuse (at most 140 characters) from an AI whose
cron job ran every minute instead of every month.
"""

import os
import sys

SCHEDULE = "* * * * *"
LINE = (
    f"In my defense, {SCHEDULE} looked like five little stars, and I "
    "thought the job deserved a constellation, not a calendar."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
