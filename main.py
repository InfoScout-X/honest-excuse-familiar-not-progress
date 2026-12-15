"""The Honest Excuse.

Staring at the hard part until it feels familiar is not progress.
Gate: /output/entry.txt, UTF-8, 1-280 characters, not only whitespace.
Revised: 'every morning' makes the ritual, and the self-deception, daily.
"""

import os

TEXT = "Sorry it's late: I opened the file every morning, stared at the hard part until it felt familiar, and mistook that feeling for progress."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
