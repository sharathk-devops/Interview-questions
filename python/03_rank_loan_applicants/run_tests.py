import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

PROB_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROB_DIR))
sys.path.insert(0, str(PROB_DIR.parent.parent))

from record_helper import record_attempt
from starter import rank_applicants


def _run_tests():
    def check(data, expected):
        before = [dict(x) for x in data]
        got = rank_applicants(data)
        if data != before:
            return False, "input list was mutated"
        return got == expected, f"expected {expected!r}, got {got!r}"

    apps = [
        {"name": "Rohan", "approved": False, "score": 820, "income": 90000},
        {"name": "Diya",  "approved": True,  "score": 760, "income": 70000},
        {"name": "aarav", "approved": True,  "score": 760, "income": 85000},
        {"name": "Meera", "approved": True,  "score": 760, "income": 85000},
    ]
    cases = [
        ("Test 1: Multi-criteria sort & case-fold", lambda: check(apps, ["aarav", "Meera", "Diya", "Rohan"])),
        ("Test 2: Empty input",                     lambda: check([], [])),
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
