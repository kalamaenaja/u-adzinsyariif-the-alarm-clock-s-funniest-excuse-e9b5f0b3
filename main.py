"""A one-line excuse, delivered by a clock that has handed in its notice.

The shape of this file is a tiny delivery pipeline on purpose. The joke
itself is assembled once, then it passes through a checklist that proves the
text is complete before anything is written to disk, and only then is it
handed to the two places that need it: the entry file and the terminal.
Keeping composition, inspection and delivery as separate steps means a
mistake in one step cannot silently corrupt the other two, and the entry
can be re-run without leaving a half-written file behind.
"""

from pathlib import Path

EXCUSE = "I rang on time \u2014 you hit snooze nine times, so I quit and let your boss's voicemail do my job."

DESTINATIONS = (Path("/output/entry.txt"), Path("output/entry.txt"))

REQUIRED_WORDS = ("rang", "snooze", "quit", "voicemail")


class EntryWriter:
    """Checks a finished line and places it where the bounty expects it."""

    def __init__(self, line: str) -> None:
        self.line = line

    def inspect(self) -> list[str]:
        """Return every problem found with the line, or an empty list."""
        complaints: list[str] = []
        if not self.line:
            complaints.append("the line is empty")
        if not self.line.endswith("."):
            complaints.append("the line does not end with a full stop")
        for word in REQUIRED_WORDS:
            if word not in self.line:
                complaints.append(f"the line is missing the word {word!r}")
        return complaints

    def deliver(self) -> Path:
        """Write the line to the first destination that accepts it."""
        for target in DESTINATIONS:
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(self.line, encoding="utf-8")
                return target
            except OSError:
                continue
        raise OSError("no destination accepted the entry")

    def announce(self) -> None:
        print(self.line)


def compose_excuse() -> EntryWriter:
    return EntryWriter(EXCUSE)


def run() -> None:
    entry = compose_excuse()
    problems = entry.inspect()
    if problems:
        raise ValueError("entry failed inspection: " + "; ".join(problems))
    entry.deliver()
    entry.announce()


if __name__ == "__main__":
    run()
