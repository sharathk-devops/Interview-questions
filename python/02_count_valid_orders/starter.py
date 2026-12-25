import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from record_helper import record_attempt


def count_valid_orders(orders):
    """
    Count valid (non-cancelled, non-empty category) orders per normalized category.
    Return (counts_dict, top_category) with alphabetical tie-breaking.
    """
    # TODO: Implement your solution here
    pass


def _run_tests():
    def check(data, expected):
        got = count_valid_orders(data)
        return got == expected, f"expected {expected!r}, got {got!r}"

    sample = [
        {"category": "Electronics", "status": "paid"},
        {"category": "Books", "status": "Cancelled"},
        {"category": "electronics ", "status": "shipped"},
        {"category": "Books", "status": "paid"},
        {"category": "Home", "status": "paid"},
        {"category": "", "status": "paid"},
    ]
    tie_sample = [
        {"category": "Zebra", "status": "paid"},
        {"category": "Alpha", "status": "paid"},
        {"category": "alpha", "status": "paid"},
        {"category": "zebra", "status": "paid"},
    ]
    cases = [
        ("Test 1: Valid orders & top category",     lambda: check(sample, ({"electronics": 2, "books": 1, "home": 1}, "electronics"))),
        ("Test 2: All cancelled",                   lambda: check([{"category": "Books", "status": "cancelled"}], ({}, None))),
        ("Test 3: Alphabetical tie-breaker",        lambda: check(tie_sample, ({"zebra": 2, "alpha": 2}, "alpha"))),
        ("Test 4: Empty & malformed records",       lambda: check([None, {}, {"category": 123, "status": "paid"}], ({}, None))),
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
