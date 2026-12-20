"""Write the alarm clock's fifth-snooze text to /output/entry.txt (gate: 1-139 chars)."""

import os

OPENING = "Fifth snooze? Fine."
THREAT = "I'm telling your boss, your gym shoes, and last-night you,"
PROMISE = "who swore we'd be 'morning people' by 6:30."

LINE = " ".join([OPENING, THREAT, PROMISE])


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
