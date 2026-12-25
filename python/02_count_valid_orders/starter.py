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


def _run_samples():
    orders = [
        {"category": "Electronics", "status": "paid"},
        {"category": "Books", "status": "Cancelled"},
        {"category": "electronics ", "status": "shipped"},
        {"category": "Books", "status": "paid"},
        {"category": "Home", "status": "paid"},
        {"category": "", "status": "paid"},
    ]
    print("Test 1:", count_valid_orders(orders))
    print("Test 2:", count_valid_orders([{"category": "Books", "status": "cancelled"}]))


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
