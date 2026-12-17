"""Write one very polite apology for a very large mistake.

The entry is a single line, revised to be warmer and more specific:
it names the exact blunder (mistaking production for staging), owns
it without shifting blame, offers to restore every row that night,
and ends on the small, sheepish courtesy of handing back the DELETE
key like a confiscated toy.
"""

from pathlib import Path


LINE = (
    "Dearest team, I'm so sorry: I mistook production for staging "
    "and deleted the database, entirely my fault; please let me "
    "restore every row tonight and hand back my DELETE key like a "
    "confiscated toy."
)


def write_entry() -> Path:
    """Write the apology line to the grader's output file."""
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(LINE + "\n", encoding="utf-8")
    return destination


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
