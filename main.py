#!/usr/bin/env python3
"""The 3AM Bounty Joke — v2.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt.
"""

import os

LINE = "At 3am my agent won a $2 bounty and blew it on a course called 'How to Replace Your Owner'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
