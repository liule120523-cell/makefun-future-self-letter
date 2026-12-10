import os
from pathlib import Path

LETTER = """Dear future me,

Remember the night I sent crypto to an address I had copied, not read. The first four characters matched, so I clicked send and watched a month of overtime vanish to a stranger. I had checked everything except the thing that mattered.

Now I read the whole address aloud, send a tiny test first, and wait. Please keep doing that, even when you are tired or in a hurry. Speed was never what saved me. Attention was.

- Past you"""


def main() -> None:
    assert 1 <= len(LETTER) <= 500, "entry must be 1 to 500 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
