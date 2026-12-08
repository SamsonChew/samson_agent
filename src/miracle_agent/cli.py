"""Command-line entry point: miracle-agent "your question"."""

from __future__ import annotations

import sys

from .agent import run


def main() -> None:
    prompt = " ".join(sys.argv[1:]) or sys.stdin.read()
    if not prompt.strip():
        sys.exit('usage: miracle-agent "your question"')
    print(run(prompt))


if __name__ == "__main__":
    main()
