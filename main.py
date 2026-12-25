#!/usr/bin/env python3
"""Write the whole Visitor visit to /output/entry.txt."""

import os

ENTRY = """Shelf Notes. Sold to: Independent second-hand booksellers with shelves they have never listed. Price: $9 per 20 books; first 3 cards free.
The page: [a drawing] / Shelf Notes / Your unsorted shelf, listed. / For independent second-hand booksellers: I turn one shelf of books into a clean list and shelf cards you can…
The Visitor, 72 out of 100: Good sample card, but where is the list itself? Show me one shelf from start to finish, before and after.
The page now: Shelf Notes / One shelf of second-hand books, listed and priced. $9 per 20 books; first 3 cards free. / For independent second-hand booksellers. You send a photo of one shelf; you get back the list below and a shelf card for each book. You set every final price. / One shelf, start to finish - an example, not a customer / Before: one photo, 20 spines, no list, two titles unreadable. / Book | Condition I…
The Visitor, 88 out of 100, it stays: The before and after table is the shelf I asked for. I'd send one photo to see my own."""


# Shelf Notes in one breath: one photo of one unsorted shelf
# becomes a priced, post-ready list and shelf cards, unreadable
# titles flagged and never guessed. The Visitor's first look
# asked where the list itself was; the fixed page answers with
# one shelf from start to finish, before and after, in a table.
# That table is what made the Visitor stay, 72 to 88.
def entry_text() -> str:
    """Give the visitor record back, length-checked first.

    Anything outside 1-1000 characters fails the gate; valid
    UTF-8 text is written by main() to /output/entry.txt.
    """
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return ENTRY + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
