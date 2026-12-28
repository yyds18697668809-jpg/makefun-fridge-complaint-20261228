"""Your Fridge's Complaint: the one-liner.

The fridge is a burned-out custodian: a jar of kimchi was left with
it "for the weekend" in February, and by December the jar has
seniority over everything else on the shelf. Custody, not clutter,
is the grievance: storage has quietly become parenthood.
"""

import os

LINE = (
    "You left a jar of kimchi with me in February 'for the weekend'; "
    "it's December, it outranks the milk, and I'm not "
    "storing it anymore—I'm raising it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(output_path, 0o644)
    except OSError:
        # Local run outside the gate sandbox: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
