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


def _run_samples():
    print("Test 1:", safe_average([10, "20.5", None, True, "N/A", float("nan"), float("inf"), " 30 "]))
    print("Test 2:", safe_average([None, "bad", False]))
    print("Test 3:", safe_average(None))


if __name__ == "__main__":
    buf = io.StringIO()
    err = ""
    status = "OK"
    try:
        with redirect_stdout(buf):
            _run_samples()
    except Exception:
        status = "ERROR"
        err = traceback.format_exc()
    out = buf.getvalue()
    if out:
        print(out, end="")
    if err:
        print(err, end="", file=sys.stderr)
    record_attempt(Path(__file__).parent.name, __file__, out, err, status)
