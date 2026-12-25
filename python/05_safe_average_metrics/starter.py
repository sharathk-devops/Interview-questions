import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from record_helper import record_attempt
import math


def safe_average(values):
    """
    Compute average of valid finite numeric items (int/float/numeric strings),
    ignoring None, bools, NaN, inf, and invalid strings. Round to 2 decimals.
    Return None if no valid numbers exist.
    """
    # TODO: Implement your solution here
    pass


def _run_tests():
    def check(vals, expected):
        got = safe_average(vals)
        return got == expected, f"expected {expected!r}, got {got!r}"

    cases = [
        ("Test 1: Mixed dirty values",         lambda: check([10, "20.5", None, True, "N/A", float("nan"), float("inf"), " 30 "], 20.17)),
        ("Test 2: No valid numbers",           lambda: check([None, "bad", False], None)),
        ("Test 3: None input",                 lambda: check(None, None)),
        ("Test 4: Booleans must be ignored",   lambda: check([True, False, 10, 20], 15.0)),
    ]
    passed = 0
    for label, fn in cases:
        try:
            ok, detail = fn()
        except Exception as exc:
            ok, detail = False, f"{type(exc).__name__}: {exc}"
        if ok:
            passed += 1
            print(f"[PASS] {label}")
        else:
            print(f"[FAIL] {label} -> {detail}")
    print(f"Result: {passed}/{len(cases)} tests passed")
    return passed, len(cases)


if __name__ == "__main__":
    buf = io.StringIO()
    err = ""
    status = "FAIL"
    try:
        with redirect_stdout(buf):
            passed, total = _run_tests()
        status = f"PASS ({passed}/{total})" if passed == total else f"FAIL ({passed}/{total})"
    except Exception:
        status = "ERROR"
        err = traceback.format_exc()
    out = buf.getvalue()
    if out:
        print(out, end="")
    if err:
        print(err, end="", file=sys.stderr)
    record_attempt(Path(__file__).parent.name, __file__, out, err, status)
