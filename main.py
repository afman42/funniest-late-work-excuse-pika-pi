import os

ENTRY_TEXT = "My alarm ghosted me, my cat hid my keys, and traffic turned it into a group project nobody wanted to lead."


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return os.path.join(out_dir, "entry.txt")


if __name__ == "__main__":
    write_entry(ENTRY_TEXT)
