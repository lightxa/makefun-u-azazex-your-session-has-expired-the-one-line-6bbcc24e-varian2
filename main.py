"""Write the expired-session notice, rewritten as one funny, painful line.

The joke is a different incident from variant 1: no idle timer, no typed
masterpiece. Here the pain is an upload that climbed to 99% before the
site forgot who was uploading it, and the punchline lands on the last
words, when the file ends up belonging to Guest.

The line is a fixed string: deterministic, stdlib only, no network.
It is written to /output/entry.txt with no trailing newline, so the file
holds exactly one line.
"""

import os

LINE = (
    "Your session has expired, please log in again: your 2 GB upload "
    "reached 99%, the site forgot your name, and your file now belongs "
    "to Guest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
