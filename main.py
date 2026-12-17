"""Umbrella excuse entry program.

Writes one funny line, the excuse an umbrella gave for vanishing
when it rained, in the umbrella's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
Picked from a 24-candidate pool across six premise clusters,
prescreened by a local selector and a dual-judge tournament.
Five finalists are committed as successive revisions, champion
last. This revision: 1, contract shelter.
"""

import os

LINE = "My contract said 'shelter', not 'be opened against the wind, dragged through puddles, then blamed for dripping'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
