# Homework 8: check the payments file
# Run: python 08-errors-and-files/homework.py
#
# Every month a payments file arrives: payments_YYYY-MM.csv in the folder data/.
# You check it: is it there, which amounts are not numbers, and you write the
# results into a text file and a JSON file in the folder out/ of the repository.

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # the repository root, where check.py is
from check import check, DATA, ROOT

OUT = ROOT / "out"

# =============================================================================
# == Part 1: the input file ==
# payments_path(month)     the path DATA / f"payments_{month}.csv" (month is a
#     text like "2026-09"). If the file does not exist, raise a
#     FileNotFoundError with the message f"payments not delivered: {path}"

# ---- your code: part 1 ----
def payments_path(month):
    return None
# ---- end of your code ----

check('payments_path("2026-09")', payments_path("2026-09"), DATA / "payments_2026-09.csv")


def message(month):
    try:
        payments_path(month)
    except FileNotFoundError as error:
        return str(error)
    except Exception as error:
        return f"not a FileNotFoundError but {type(error).__name__}"
    return "no error"


check("a missing month", message("2026-10"),
      f"payments not delivered: {DATA / 'payments_2026-10.csv'}")

# =============================================================================
# == Part 2: an amount ==
# to_amount(text)          the text as a float, or None if it is not a number.
#     Use try / except ValueError, and do not catch all errors.

# ---- your code: part 2 ----
def to_amount(text):
    return 0.0
# ---- end of your code ----

check('to_amount("10197.13")', to_amount("10197.13"), 10197.13)
check('to_amount("")', to_amount(""), None)
check('to_amount("12O.50")', to_amount("12O.50"), None)

# =============================================================================
# == Part 3: read the file ==
# read_payments(path)      reads the CSV file with csv.DictReader and returns two
#     lists: (good, bad)
#     good: the rows (dicts) with a number in "amount"; their "amount" is a float
#     bad:  the payment_id of every row whose amount is not a number
#     Use to_amount from part 2.

# ---- your code: part 3 ----
def read_payments(path):
    return [], []
# ---- end of your code ----

good, bad = read_payments(DATA / "payments_2026-09.csv")
check("len(good)", len(good), 276)
check("bad", bad, ["P00017", "P00033", "P00203"])
check('good[0]["amount"]', good[0]["amount"] if good else None, 10197.13)

# =============================================================================
# == Part 4: the error list, a text file ==
# write_errors(path, bad)  writes a text file with one line per bad payment:
#     "P00017: the amount is not a number". Create the folder if it is not there.
#     Return the path.

# ---- your code: part 4 ----
def write_errors(path, bad):
    return None
# ---- end of your code ----

path = write_errors(OUT / "payments_errors.txt", bad)
lines = Path(path).read_text(encoding="utf-8").splitlines() if path else []
check("the file has 3 lines", len(lines), 3)
check("the first line", lines[0] if lines else None, "P00017: the amount is not a number")

# =============================================================================
# == Part 5: the summary, a JSON file ==
# write_summary(path, good, bad)  writes a JSON file (json.dump, indent=2):
#     {"good": the number of good rows, "bad": the number of bad rows,
#      "eur_total": the sum of the good amounts in EUR, rounded to 2 decimals}
#     Return the path.

# ---- your code: part 5 ----
def write_summary(path, good, bad):
    return None
# ---- end of your code ----

path = write_summary(OUT / "payments_summary.json", good, bad)
summary = json.loads(Path(path).read_text(encoding="utf-8")) if path else None
check("the summary read back", summary, {"good": 276, "bad": 3, "eur_total": 1148286.2})
