"""One-Star Reviews of Planet Earth.

Writes the funniest one-line 1-star review of Planet Earth
(at most 159 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "One star. Stunning from orbit, but the warranty expired 4.5 "
    "billion years ago, the water keeps rising, and support has never "
    "answered a single ticket."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
