"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

import os
from pathlib import Path

LINE = (
    "45% chance: by Dec 2027 an AI agent will publicly hold over 10 BTC "
    "in a wallet no human can sign for — and most of its spending will "
    "pay other agents, not people, for compute."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
