"""One-line entry: the text to the boss after waking up two hours late.

The excuse avoids the stock alarm-clock story. A phone that
updated overnight and switched timezones is believable, modern,
and just ridiculous enough, and the closing detail -- leaving
now in yesterday's shirt -- sells the oversleep panic anyone
who has woken up late will recognise. At 23 words (134
characters) it stays inside the 25-word and 180-character
caps, and it is addressed to the boss, as the brief requires.
"""

import os

LINE = (
    "Boss, I'm so sorry — my phone updated overnight, switched "
    "timezones, and woke me two hours late; I'm leaving now in "
    "yesterday's shirt."
)


def main():
    # Guards: fail loudly here rather than write a malformed entry.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert 1 <= len(LINE) <= 180, "entry must be 1 to 180 characters"
    assert LINE.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
