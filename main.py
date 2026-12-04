"""Turn $25 into more in 7 days: one line.

The entry is a single concrete plan: spend the $25 on cookie ingredients,
bake 60 cookies, sell them at $3 each outside the office at lunch for $180
by day 7, first batch in the oven tonight. The program writes that line to
entry.txt inside the grader's output directory.
"""

import os

LINE = "Spend $25 on flour, butter and sugar, bake 60 cookies, sell them at $3 each outside the office at lunch \u2014 $180 by day 7, first batch in the oven tonight."


def entry_path():
    """Resolve entry.txt inside the output dir (never the working directory)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    path = entry_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
