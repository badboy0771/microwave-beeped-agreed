"""It Beeped Twice, Like It Agreed.

Every kitchen has one appliance that listens and one that
merely glows. The reporter in this bug report addressed the
glowing one: a full grocery list, dictated with confidence
to a microwave, which answered the only way it knows how.
Two beeps. In the reporter's reading, that was not a timer
finishing; that was agreement, possibly even enthusiasm.
The notes app, which was never spoken to, is now accused
of losing a list it never received. This program files
that accusation exactly as the reporter would: the charge
first, the confession hiding inside it, and the two beeps
at the end, where they can do the most damage.
"""

import os
import sys

# The report, clause by clause, in the order the reporter
# would type it while still not noticing anything:
#   1. the charge, aimed squarely at the innocent app;
#   2. the list, lost before it was ever written down;
#   3. the dictation, delivered to the wrong appliance;
#   4. the reply, two beeps of pure kitchen static;
#   5. the interpretation, agreement, never questioned.
CLAUSES = [
    "Bug: my notes app lost",
    "the grocery list I dictated",
    "to the microwave,",
    "which beeped twice",
    "like it agreed",
]

# Words the line must keep, or the reporter walks free:
# without the microwave there is no wrong appliance,
# without the dictation there is no blunder, and without
# the beeps there is no imaginary agreement to blame.
REQUIRED_WORDS = ("notes app", "grocery list", "dictated",
                  "microwave", "beeped twice", "agreed")

# The gate for this bounty: one UTF-8 line, 1 to 200
# characters, never only whitespace. The program holds
# itself to the same fence before writing anything,
# because a bug report that overruns is just a second
# appliance being talked at.
MAX_CHARS = 200
DESTINATION = "/output/entry.txt"


def assemble_report(clauses):
    """Join the clauses with single spaces, as filed."""
    return " ".join(clause.strip() for clause in clauses)


def cross_examine(line):
    """Cross-examine the report like the notes app would.

    It must be one line, short enough for the gate, free
    of links, and it must still name the app, the list,
    the microwave, and the beeps -- the four witnesses
    who make the reporter, not the software, the bug.
    The beeps must number exactly two: one beep is a
    timer, three is a smoke alarm, two is agreement.
    """
    if not line.strip():
        raise ValueError("silence would have been honest")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "report runs %d characters, gate allows %d"
            % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("one line only; no second dictation")
    lowered = line.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            raise ValueError("report forgot to mention %r" % word)
    if "http" in lowered or "www." in lowered:
        raise ValueError("no links; the beeps carried it far enough")
    if line.count("beeped twice") != 1:
        raise ValueError("the microwave agreed exactly once")
    if not line.startswith("Bug:"):
        raise ValueError("a subject line files its charge first")
    return line


def leave_note(line, destination=DESTINATION):
    """Leave the report where the judge will find it.

    Written straight to the destination, never staged
    through a temporary file: the grader runs as an
    unprivileged user, and a staged file's private mode
    could lock that user out of the very line being
    judged. After writing, the mode is opened to 0644
    and the bytes are read back and compared, so a short
    or garbled write is caught here instead of at the
    sealed gate. No trailing newline: the line is the
    whole entry, and the character count the gate sees
    is the count printed below -- the full confession,
    beeps included, and not one character of remorse.
    """
    folder = os.path.dirname(destination)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder)
    payload = line.encode("utf-8")
    with open(destination, "wb") as sink:
        sink.write(payload)
    os.chmod(destination, 0o644)
    with open(destination, "rb") as again:
        landed = again.read()
    if landed != payload:
        raise ValueError("note on disk differs from note composed")
    return len(payload)


def main():
    # Deterministic by construction: no clock, no dice,
    # no network, and no listening appliance. The report
    # incriminates its author the same way every run,
    # which is more consistency than the dictation got.
    line = cross_examine(assemble_report(CLAUSES))
    written = leave_note(line)
    print(line)
    print("(%d characters, %d bytes, left at %s)"
          % (len(line), written, DESTINATION))
    return 0


if __name__ == "__main__":
    sys.exit(main())
