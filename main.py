import os

ENTRY = "My alarm ghosted me, my cat hid my keys, and traffic turned it into a group project nobody wanted to lead."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
