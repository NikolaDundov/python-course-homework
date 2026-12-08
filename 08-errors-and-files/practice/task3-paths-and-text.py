# Task 3: paths and text files
# Run: python 08-errors-and-files/practice/task3-paths-and-text.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the repository root, where check.py is
from check import check, DATA, ROOT

# DATA is the data/ folder; OUT is the out/ folder of the repository (git ignores it).
OUT = ROOT / "out"

# =============================================================================
# == Part 1: which input files are missing? ==
# missing_files(folder, names)  the names (str) from `names` that are NOT in the
#                               folder, in the same order; use Path and exists()

# ---- your code: part 1 ----
def missing_files(folder, names):
    return None
# ---- end of your code ----

check('missing_files(DATA, ["loans.csv", "x.csv", "clients.csv"])',
      missing_files(DATA, ["loans.csv", "x.csv", "clients.csv"]), ["x.csv"])
check("missing_files(DATA, [])", missing_files(DATA, []), [])

# =============================================================================
# == Part 2: monthly file names ==
# monthly_names(kind, year) the 12 file names "kind_yyyy-mm.csv" of a year:
#                           monthly_names("loans", 2026)[0] == "loans_2026-01.csv"

# ---- your code: part 2 ----
def monthly_names(kind, year):
    return []
# ---- end of your code ----

check('monthly_names("loans", 2026)[0]', monthly_names("loans", 2026)[:1], ["loans_2026-01.csv"])
check('monthly_names("loans", 2026)[-1]', monthly_names("loans", 2026)[-1:], ["loans_2026-12.csv"])

# =============================================================================
# == Part 3: write a text file ==
# write_lines(path, lines)  writes the strings of `lines` into a text file,
#                           one per line (UTF-8); returns the number of lines
#                           written. Create the folder first with
#                           Path(path).parent.mkdir(parents=True, exist_ok=True)

# ---- your code: part 3 ----
def write_lines(path, lines):
    return None
# ---- end of your code ----

target = OUT / "task3" / "regions.txt"
check("write_lines(...)", write_lines(target, ["София", "Ruse", "Varna"]), 3)

# =============================================================================
# == Part 4: read a text file ==
# read_lines(path)          the lines of a text file without the "\n"; an
#                           empty list if the file does not exist (catch the
#                           FileNotFoundError)

# ---- your code: part 4 ----
def read_lines(path):
    return None
# ---- end of your code ----

check("read_lines(...)", read_lines(target), ["София", "Ruse", "Varna"])
check("read_lines(missing file)", read_lines(OUT / "task3" / "no_such_file.txt"), [])

# =============================================================================
# == Part 5: add a line ==
# append_line(path, line)   adds one line at the end of a text file

# ---- your code: part 5 ----
def append_line(path, line):
    pass
# ---- end of your code ----

append_line(target, "Pleven")
check("read_lines after append_line", read_lines(target), ["София", "Ruse", "Varna", "Pleven"])
