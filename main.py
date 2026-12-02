"""The Alarm Clock's Funniest Excuse — a make.fun one-line entry.

The joke is built in three beats. First the clock insists it did its job
(it rang on time), then it turns the blame back on the owner (nine snoozes),
and finally it quits on the spot and hands the job to the boss's voicemail —
the one alarm nobody can snooze. The clock is not lazy; it is on strike.
"""

import os

LINE = "I rang on time \u2014 you hit snooze nine times, so I quit and let your boss's voicemail do my job."

OUTPUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main() -> None:
    for path in OUTPUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
