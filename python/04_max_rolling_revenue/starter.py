import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from record_helper import record_attempt


def max_rolling_revenue(revenues, k):
    """
    Return (max_sum, start_index) of the contiguous window of length k
    in O(n) time using a sliding window. Raise ValueError for invalid k.
    """
    # TODO: Implement your solution here
    pass


def _run_samples():
    print("Test 1:", max_rolling_revenue([100, 200, 300, 250, 50, 400], 3))
    print("Test 2:", max_rolling_revenue([-10, -2, -5, -1], 2))
    try:
        max_rolling_revenue([10, 20], 5)
    except ValueError as e:
        print("Caught expected error:", e)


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
