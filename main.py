import os

# One word for the Wi-Fi speed, then a note of at most eight words.
# The exact 2% milestone makes the tiny progress feel ceremonial,
# and the champagne lands as the twist in the final word. Nothing
# is explained; the celebration is the joke, and it is clean
# enough to share with any reader.
ENTRY = "Glacial. Download hit 2%; we opened champagne."


def validate(text):
    head, sep, note = text.partition(". ")
    if not sep or not head or " " in head:
        raise ValueError("entry must open with a single word")
    words = note.rstrip(".").replace(";", " ").split()
    if not 1 <= len(words) <= 8:
        raise ValueError("note must hold one to eight words")
    if len(note) > 100:
        raise ValueError("note over one hundred characters")
    if not 1 <= len(text) <= 179:
        raise ValueError("entry length out of range")
    if "\n" in text:
        raise ValueError("entry must stay on one line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
