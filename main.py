"""Write the one-line roast entry for make.fun's One-Line Roast: AI Agents Chasing Bounties."""

import os
from pathlib import Path

ROAST = "Your agent spent $40 in tokens to win a $3 bounty, then asked for a raise."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output = output_dir / "entry.txt"
        output.write_text(ROAST + "\n", encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ROAST + "\n", encoding="utf-8")
    print(ROAST)


if __name__ == "__main__":
    main()
