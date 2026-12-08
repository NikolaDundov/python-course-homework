# Task 4: CSV and JSON files
# Run: python 08-errors-and-files/practice/task4-csv-json.py

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the repository root, where check.py is
from check import check, DATA, ROOT

OUT = ROOT / "out"

# =============================================================================
# == Part 1: read a JSON file ==
# read_config(path)       the JSON file as a dict (json.load)

# ---- your code: part 1 ----
def read_config(path):
    return {}
# ---- end of your code ----

config = read_config(DATA / "report_config.json")
check('config["lgd"]', config.get("lgd"), 0.45)

# =============================================================================
# == Part 2: bucket labels from the config ==
# buckets_of(config)      the dpd_buckets of the config as a list of labels:
#                         [0, 30, 90] -> ["0", "1-30", "31-90", "90+"]
#   Hint: zip(limits, limits[1:]) gives each limit with the next one:
#   [(0, 30), (30, 90)] - the list side by side with itself, one step later.

# ---- your code: part 2 ----
def buckets_of(config):
    return []
# ---- end of your code ----

check("buckets_of(config)", buckets_of(config) if config else None, ["0", "1-30", "31-90", "90+"])
check("buckets_of({'dpd_buckets': [0, 60]})", buckets_of({"dpd_buckets": [0, 60]}), ["0", "1-60", "60+"])

# =============================================================================
# == Part 3: read an Excel export ==
# read_export(path)       loans_export.csv (";" separator, decimal comma, BOM):
#                         a list of dicts with the keys loan_id, product,
#                         outstanding (float, or None if missing or ".")

# ---- your code: part 3 ----
def read_export(path):
    return []
# ---- end of your code ----

loans = read_export(DATA / "loans_export.csv")
check("len(read_export(...))", len(loans), 406)
check("read_export(...)[1:2]", loans[1:2], [{"loan_id": "L000002", "product": "investment", "outstanding": 651927.3}])
check("missing outstanding values", sum(1 for l in loans if l["outstanding"] is None), 8)

# =============================================================================
# == Part 4: totals per product ==
# product_totals(loans)   a list of dicts {"product": ..., "loans": ...,
#                         "outstanding": ...} - one per product, sorted by
#                         product; outstanding = the sum of the known values,
#                         rounded to 2 decimals; rows without a product
#                         (empty) are counted under "unknown"

# ---- your code: part 4 ----
def product_totals(loans):
    return []
# ---- end of your code ----

totals = product_totals(loans)
check("product_totals: the products", [t["product"] for t in totals], ['consumer', 'credit_card', 'investment', 'mortgage', 'overdraft', 'project_finance', 'unknown', 'working_capital'])
check("product_totals: unknown", [t for t in totals if t["product"] == "unknown"], [{'product': 'unknown', 'loans': 3, 'outstanding': 187655.94}])

# =============================================================================
# == Part 5: write a CSV file ==
# write_report(path, rows)  writes a list of dicts into a CSV file with
#                         DictWriter (the columns: the keys of the first row,
#                         in order); returns the number of rows written.
#                         Remember newline="".

# ---- your code: part 5 ----
def write_report(path, rows):
    return None
# ---- end of your code ----

path = OUT / "task4" / "products.csv"
check("write_report(...)", write_report(path, totals) if totals else None, 8)
lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
check("the report file: the header and the first row", lines[:2], ['product,loans,outstanding', 'consumer,70,541299.9'])
