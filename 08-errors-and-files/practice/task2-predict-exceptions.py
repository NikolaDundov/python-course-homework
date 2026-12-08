# Task 2: predict - exceptions, else and finally
# Run: python 08-errors-and-files/practice/task2-predict-exceptions.py
#
# Replace each "?" with the value you expect, then run the file. It prints OK,
# WRONG or TODO for each prediction, never the real result: run it as often as
# you like. For a WRONG, read the lecture section again and change your
# prediction. error_name(...) gives the NAME of the exception a piece of code
# raises (a str, e.g. "ValueError"), or "no error". trace(...) gives the list of
# the steps that ran.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the repository root, where check.py is
from check import check


def error_name(code):
    try:
        eval(code)
    except Exception as error:
        return type(error).__name__
    return "no error"


check('error_name("int(\'12.5\')")', error_name("int('12.5')"), "?")
check('error_name("float(\' 12.5 \')")', error_name("float(' 12.5 ')"), "?")
check('error_name("\'5\' + 1")', error_name("'5' + 1"), "?")
check('error_name("{\'a\': 1}[\'b\']")', error_name("{'a': 1}['b']"), "?")
check('error_name("[1, 2][2]")', error_name("[1, 2][2]"), "?")
check('error_name("10 / 0")', error_name("10 / 0"), "?")
check('error_name("None.strip()")', error_name("None.strip()"), "?")
check('error_name("float(None)")', error_name("float(None)"), "?")
check('error_name("unknown_name + 1")', error_name("unknown_name + 1"), "?")


def trace(value):
    steps = []
    try:
        steps.append("try")
        number = float(value)
        steps.append("converted")
    except ValueError:
        steps.append("except")
    else:
        steps.append("else")
    finally:
        steps.append("finally")
    return steps


check('trace("1.5")', trace("1.5"), "?")
check('trace("x")', trace("x"), "?")


def first_number(values):
    for v in values:
        try:
            return float(v)
        except ValueError:
            continue
    return None


check('first_number(["a", "b", "3", "4"])', first_number(["a", "b", "3", "4"]), "?")
check('first_number(["a"])', first_number(["a"]), "?")
