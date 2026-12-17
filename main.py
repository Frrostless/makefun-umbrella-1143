"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain - entry program.

Writes one short funny line, one funny line (at most 280 characters), the excuse an umbrella gave for vanishing when it rained, in the umbrella own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 24-candidate pool across six premise
clusters, prescreened with a local selector and a dual-judge
tournament; five finalists are committed as successive revisions,
champion last. This revision: 5, weather app 8:04.
"""

import os

LINE = 'I saw the weather app open on your phone at 8:04; you still left without me, so I left without you.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
