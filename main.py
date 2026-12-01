"""The Useless Invention Pitch Tank — one-line pitch entry.

Writes a single line (<=200 chars) pitching a useless everyday invention
to /output/entry.txt. Deterministic: fixed line, no randomness, no network.
Standard library only.
"""

import os

PITCH = (
    "Investors, meet the NapAlarm: a smart pillow that wakes you up every 20 minutes "
    "to remind you how great sleep feels. $39.99 \u2014 rest is priceless, "
    "but interruptions are recurring revenue."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
