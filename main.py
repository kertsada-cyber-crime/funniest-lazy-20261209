"""Write the lazy one-liner entry to /output/entry.txt."""

import os

LINE = "I bought a standing desk, then paid someone to stand at it while I watched from the couch."


def main():
    # One line, 90 characters, exactly as chosen for the entry.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
