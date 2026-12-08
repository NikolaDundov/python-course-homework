"""Checks for the notebooks (*.ipynb) - you do not need to change or understand it.

check("what is checked", actual_value, expected_value) prints one line:
  OK     your code gives the expected value
  FAIL   it does not - the lines under it show what you got and what is expected
  TODO   the value is still None: you have not written the code of this part yet
predict("expression", actual_value, your_prediction) - in the predict notebooks:
  OK     your prediction is right
  WRONG  it is not (the real value is not shown: think again and change it)
  TODO   the prediction is still "?"
summary() prints how many checks are OK - the last cell of every notebook runs it.

The values are compared as in check.py (the .py tasks): equal AND of the same type,
so 5 and 5.0 are different. Floats are compared with a tiny tolerance.

The actual value may also be a lambda, for a check that looks inside your result
(check("shape", lambda: export.shape, (406, 11))): while your variable is still
None, the check prints TODO instead of an error.

If you run a check cell again, its new result replaces the old one in the summary.
"""
import os

from check import _same, _show

_CODES = {"OK": 32, "FAIL": 31, "WRONG": 31, "TODO": 33}
_results = {}          # label -> "OK" / "FAIL" / "WRONG" / "TODO", in the order first seen


def _paint(status):
    if os.environ.get("NO_COLOR"):
        return status.ljust(5)
    return f"\x1b[{_CODES[status]}m{status.ljust(5)}\x1b[39m"


def _line(label, status, more=(), note=""):
    _results[label] = status
    print("  " + _paint(status) + "  " + label + note)
    for text in more:
        print("         " + text)


def _value(actual):
    """(value, error text or None, still None?) - calls a lambda."""
    if not callable(actual):
        return actual, None, actual is None
    try:
        return actual(), None, False
    except Exception as error:
        return None, f"{type(error).__name__}: {error}", "NoneType" in str(error)


def check(label, actual, expected):
    value, error, not_done = _value(actual)
    if not_done and expected is not None:
        _line(label, "TODO")
    elif error is None and _same(value, expected):
        _line(label, "OK")
    else:
        got = error if error is not None else _show(value)
        _line(label, "FAIL", ["got:      " + got, "expected: " + _show(expected)])


def predict(label, actual, guess):
    if isinstance(guess, str) and guess == "?":
        _line(label, "TODO")
    elif _same(actual, guess):
        _line(label, "OK")
    else:
        note = ""
        if type(actual) is not type(guess) and str(actual) == str(guess):
            note = '   (check the type: 5 and "5", 5 and 5.0 are different)'
        _line(label, "WRONG", note=note)


def summary():
    statuses = list(_results.values())
    ok, todo = statuses.count("OK"), statuses.count("TODO")
    bad = statuses.count("FAIL") + statuses.count("WRONG")
    total = len(statuses)
    if total == 0:
        print("No checks have run yet: run the cells from the top (Run All).")
        return
    print(f"{ok} of {total} checks OK.  Failed: {bad}.  Not done yet: {todo}.")
    failed = [label for label, s in _results.items() if s != "OK"]
    if failed:
        print("Not OK yet: " + ", ".join(failed))
        if "WRONG" in statuses:
            print("For each WRONG: read the lecture section again and change your prediction.")
    else:
        print("All checks are OK. Last step: Restart the kernel and Run All - still all OK?")
