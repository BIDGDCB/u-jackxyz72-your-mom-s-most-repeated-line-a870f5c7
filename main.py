"""Your Mom's Most Repeated Line — one line, exactly as she says it."""

from pathlib import Path

# The whole mom in one breath: the warning, the jacket, and the soup
# that was never really optional.
LINE = (
    "I'm not repeating myself again: text me when you arrive, wear the "
    "jacket, and eat — I didn't make a whole pot of soup for the freezer "
    "to admire."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
