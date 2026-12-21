import argparse
import sys


def count_text(text):
    """Return the line, word, and character counts for text."""
    lines = len(text.splitlines())
    words = len(text.split())
    characters = len(text)
    return lines, words, characters


def main():
    parser = argparse.ArgumentParser(description="Count lines, words, and characters.")
    parser.add_argument("file", nargs="?", help="Text file to count (reads stdin when omitted)")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as source:
            text = source.read()
    else:
        text = sys.stdin.read()

    lines, words, characters = count_text(text)
    print(f"{lines} lines, {words} words, {characters} characters")


if __name__ == "__main__":
    main()
