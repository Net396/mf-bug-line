"""Entry: a self-incriminating bug report subject line.

One line, written to entry.txt in the output directory.
The reporter files the ticket and convicts himself in
the same sentence: the folder name was his own doing.
"""
import os

# Revised: 'exactly where I told it to' seals the confession.
# Second pass: folder name in quotes reads like a real ticket.
TEXT = (
    "Bug: the app deleted my files exactly where I told it "
    "to, in the folder I named 'definitely-delete-these'."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 280, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
