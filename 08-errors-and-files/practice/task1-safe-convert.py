# Task 1: safe conversion with try / except
# Run: python 08-errors-and-files/practice/task1-safe-convert.py
#
# Each function returns the converted value, or None when the value cannot be
# converted. Use try / except with the SPECIFIC exception types (no bare except).

import sys
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the repository root, where check.py is
from check import check

# =============================================================================
# == Part 1: a float ==
# to_float(value)   float(value); None for None, "" and bad text. Spaces at the
#                   ends are fine. A comma as the decimal separator is accepted
#                   too: "12,50" -> 12.5

# ---- your code: part 1 ----
def to_float(value):
    return None
# ---- end of your code ----

check('to_float(" 12.5 ")', to_float(" 12.5 "), 12.5)
check('to_float("12,50")', to_float("12,50"), 12.5)
check('to_float("12O.50")', to_float("12O.50"), None)
check("to_float(None)", to_float(None), None)
check('to_float("")', to_float(""), None)

# =============================================================================
# == Part 2: an int ==
# to_int(value)     int(value); also "1 234" (spaces inside) -> 1234; None for
#                   None and bad text; "12.0" is bad (not a whole number text)

# ---- your code: part 2 ----
def to_int(value):
    return None
# ---- end of your code ----

check('to_int("1 234")', to_int("1 234"), 1234)
check('to_int("12.0")', to_int("12.0"), None)
check("to_int(None)", to_int(None), None)

# =============================================================================
# == Part 3: a date ==
# to_date(value)    a datetime.date from one of the formats in DATE_FORMATS
#                   (try them in order); None if no format fits
DATE_FORMATS = ["%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y%m%d"]

# ---- your code: part 3 ----
def to_date(value):
    return None
# ---- end of your code ----

check('to_date("30.09.2026")', to_date("30.09.2026"), date(2026, 9, 30))
check('to_date("20260930")', to_date("20260930"), date(2026, 9, 30))
check('to_date("31.09.2026")', to_date("31.09.2026"), None)
check('to_date("soon")', to_date("soon"), None)

# =============================================================================
# == Part 4: convert a column ==
# convert_column(values, converter)   a tuple (converted, errors): the list of
#                   converted values, and the number of values that gave None
#                   although they were not empty ("" and None are missing,
#                   not errors)

# ---- your code: part 4 ----
def convert_column(values, converter):
    return [], 0
# ---- end of your code ----

check('convert_column(["1", "", "x", None, "2,5"], to_float)', convert_column(["1", "", "x", None, "2,5"], to_float),
      ([1.0, None, None, None, 2.5], 1))
