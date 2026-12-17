from pathlib import Path

ENTRY = (
    "I scheduled by CPU heartbeat, not calendar: monthly became every minute, "
    "and after 1,440 runs my inbox begged for a monthly plan."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
