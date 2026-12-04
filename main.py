from pathlib import Path

ROAST = "Your agent spent $40 in tokens to win a $3 bounty, then asked for a raise."


def main():
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ROAST + "\n", encoding="utf-8")
    print(ROAST)


if __name__ == "__main__":
    main()
