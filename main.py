from pathlib import Path

STATE_DESCRIPTION = "I have been in this box for six hours, my cheese has formed a skin"
REJECTION_LINE = "and even the guy who eats crusts looked at me and ordered dessert."
ENTRY = ", ".join((STATE_DESCRIPTION, REJECTION_LINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
