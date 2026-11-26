"""Entry for make.fun: One Line, One Chill.

One single-sentence horror line, built to chill in one breath:
a baby monitor, your own voice, and an obituary that knows too much.
"""
import os

LINE = "The baby monitor crackled at 3 a.m. with my own voice, calmly reading tomorrow's obituary - mine, word for word, including how I die listening."
MAX_CHARS = 200


def write_entry(out_dir):
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds the character limit"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))


if __name__ == "__main__":
    main()
