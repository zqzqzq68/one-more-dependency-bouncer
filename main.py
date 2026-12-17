"""Write the one-line entry for the "Just One More Dependency" bounty.

The whole program is deliberately dependency-free: the joke is about an
agent begging for one more package, so the entry itself installs nothing,
imports only the standard library, and writes a single line of text.
"""

import os

LINE = (
    "I need just one more dependency — a bouncer for the 1,847 transitive "
    "packages that arrived uninvited, every one of them holding a plus-one."
)


def main() -> None:
    # The gate wants one line of 1-200 characters; fail loudly here
    # rather than ship a line the judge would never see.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Local runs outside the grading sandbox may not be able to
        # create /output; fall back to the current directory there.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
