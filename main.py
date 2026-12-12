"""One loading-screen tip for surviving everyday adult life.

The tip borrows the fake-helpful voice of a game loading screen: second
person, one sentence, one clean turn. Rent day, the inbox that refills
overnight and the laundry that never ends are folded into a single
respawn joke, and the sentence stays inside the 25-word limit.
"""

import os

TIP = (
    "Tip: Pay rent before your inbox refills overnight; adulting is "
    "respawning daily with the same laundry and slightly less gold."
)


def main():
    line = " ".join(TIP.split())
    assert 1 <= len(line.split()) <= 25, len(line.split())
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
