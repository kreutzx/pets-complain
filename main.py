"""Entry for Pets Complain: One Line, One Laugh.

One line, at most 140 characters, in a dog's voice complaining
about the human it lives with.
"""

import os

ENTRY_TEXT = "Three years guarding this house, and he still locks the treat jar like I'm the thief — I watched him eat my salmon at 1 a.m. on Tuesday."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
