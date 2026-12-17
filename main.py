"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain - entry program.

Writes one short funny line, one funny line (at most 280 characters), the excuse an umbrella gave for vanishing when it rained, in the umbrella own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 24-candidate pool across six premise
clusters, prescreened with a local selector and a dual-judge
tournament; five finalists are committed as successive revisions,
champion last. This revision: 1, contract shelter.
"""

import os

LINE = "My contract said 'shelter', not 'be opened against the wind, dragged through puddles, then blamed for dripping'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
