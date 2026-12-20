# SPDX-License-Identifier: MIT
"""Write the fixed one-line entry for this make.fun competition."""

import os

ENTRY = (
    "THIS IS MOM. don't tell Kevin but you get the good Tupperware "
    "when I die. WAIT why is Kevin typing?? DELETE. love mom"
)


def main() -> None:
    payload = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)


if __name__ == "__main__":
    main()
