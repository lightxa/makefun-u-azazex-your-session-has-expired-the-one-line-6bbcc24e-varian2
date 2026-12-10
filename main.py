"""One-line entry: the expired session that lost a nearly finished upload."""

# The entry text is built from four narrative beats, kept as separate
# constants so each part of the line can be reasoned about on its own.

PART_NOTICE = "Your session has expired, please log in again: "
PART_UPLOAD = "your 2 GB upload reached 99%, "
PART_FORGOTTEN = "the site forgot your name, "
PART_GUEST = "and your file now belongs to Guest."


def join_parts(parts):
    """Assemble the entry line from its beats, in order, with no separator."""
    line = ""
    for part in parts:
        line += part
    return line


def build_entry():
    """Return the complete one-line entry text."""
    beats = [PART_NOTICE, PART_UPLOAD, PART_FORGOTTEN, PART_GUEST]
    return join_parts(beats)


def main():
    line = build_entry()
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
