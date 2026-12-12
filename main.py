"""Write one loading-screen tip about surviving everyday adult life."""

from pathlib import Path


TIP = (
    "Tip: when one fitted-sheet corner pops off, retreat; "
    "the other three corners have already formed an alliance."
)


def check_tip(text):
    words = text.split()
    if not 1 <= len(text) <= 160:
        raise ValueError("tip must fit the 160-character gate")
    if len(words) > 25:
        raise ValueError("tip must stay within 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("tip must be a single sentence")
    return text


def main():
    line = check_tip(TIP)
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
