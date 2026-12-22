"""Sort filenames by numeric parts without renaming any files."""
import sys
import re

SAMPLE = "page10.pdf\npage2.pdf"


def natural_key(filename):
    parts = re.split(r"(\d+)", filename.casefold())
    return [int(p) if p.isdecimal() else p for p in parts]


def solve(text):
    lines = text.splitlines()
    return '\n'.join(sorted(lines, key=natural_key))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
