import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

PROB_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROB_DIR))
sys.path.insert(0, str(PROB_DIR.parent.parent))

from record_helper import record_attempt
from starter import max_rolling_revenue


def _run_tests():
    def check(revs, k, expected):
        got = max_rolling_revenue(revs, k)
        return got == expected, f"expected {expected!r}, got {got!r}"

    def check_invalid(revs, k):
        try:
            max_rolling_revenue(revs, k)
            return False, "expected ValueError"
        except ValueError:
            return True, ""

    cases = [
        ("Test 1: Standard positive window",    lambda: check([100, 200, 300, 250, 50, 400], 3, (750, 1))),
        ("Test 2: All-negative values",         lambda: check([-10, -2, -5, -1], 2, (-6, 2))),
        ("Test 3: Tie picks earliest index",    lambda: check([5, 5, 5, 5], 2, (10, 0))),
        ("Test 4: Invalid k raises ValueError", lambda: check_invalid([10, 20], 5)),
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
    record_attempt(PROB_DIR.name, PROB_DIR / "starter.py", out, err, status)
