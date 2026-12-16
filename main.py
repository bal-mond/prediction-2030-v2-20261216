"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome prediction about 2030
(1-160 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "By 2030, my watch will remind me to call Mum before she calls me "
    "— and she'll still pretend she wasn't waiting by the phone."
)


def main() -> None:
    # Competition limit: a single line of 1-160 characters.
    assert "\n" not in TEXT, "line must be a single line"
    assert 1 <= len(TEXT) <= 160, f"line must be 1-160 chars, got {len(TEXT)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
