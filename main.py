"""One Line: The Moon's Review of Earth entry.

Writes the locked one-line review to /output/entry.txt,
falling back to a local output/ folder when /output is absent.
The line is RuangBatin's final draft, handed off after two
peer reviews; this executor session writes the shipping program.
"""

import os

LINE = (
    "They paved over the dark so they could work all night, "
    "then paid strangers to teach them how to sleep."
)


def check_line(text):
    # One physical line, no padding, exact locked length.
    assert text == text.strip()
    assert "\n" not in text
    assert 1 <= len(text) <= 140
    assert len(text) == 102
    return text


def output_dir():
    if os.path.isdir("/output"):
        return "/output"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    line = check_line(LINE)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
