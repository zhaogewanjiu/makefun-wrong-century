"""Wrong Century: The Time Traveller's Excuse (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line.
Airline-overbooking excuse: the wrong century is a rebooking, landed with the middle seat, no legroom and hardtack for dinner.
"""
import os

LINE = "I set the dial to 2025, but autocorrect 'fixed' it to 1825 — and by the time anyone could text me, texting was 180 years away."
CAP = 140


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
