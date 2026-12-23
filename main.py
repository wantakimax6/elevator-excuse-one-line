"""The elevator explains itself.

Entry for the make.fun bounty "The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors": exactly one line of
English, 160 characters or fewer, in the elevator's own first-person
voice, written to entry.txt in the output directory.
"""

import os
import sys

# The excuse. Every elevator in the readable field blamed a passenger
# (button-jabbing, door-holding, gum on the 9 button); this one blames
# paperwork instead. The concrete detail is the expired certificate
# with its exact date, the machine voice is deadpan bureaucracy, and
# the punchline waits in the back half: the hiding place works only
# because the inspector's form has no box for a floor that is not one.
EXCUSE = (
    "I stopped between 5 and 6 on purpose: my inspection certificate "
    "expired March 14, and the inspector's form has no box for a "
    "floor that isn't one."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Hold the line to the bounty gate before anything is written."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"the excuse is {len(line)} characters; the gate allows {MAX_CHARS}"
        )
    if line.startswith('"') and line.endswith('"'):
        raise ValueError("no quotation marks around the whole line")
    if not line.startswith("I "):
        raise ValueError("the elevator speaks in the first person")
    line.encode("utf-8")  # the gate reads UTF-8 text
    return line


def output_path() -> str:
    """Where the grader expects entry.txt, never inside the repo."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = validate(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
