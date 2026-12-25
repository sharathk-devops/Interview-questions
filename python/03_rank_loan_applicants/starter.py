import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from record_helper import record_attempt


def rank_applicants(applicants):
    """
    Return applicant names sorted by:
    (approved DESC, score DESC, income DESC, name ASC case-insensitive).
    """
    # TODO: Implement your solution here
    pass


def _run_samples():
    applicants = [
        {"name": "Rohan", "approved": False, "score": 820, "income": 90000},
        {"name": "Diya",  "approved": True,  "score": 760, "income": 70000},
        {"name": "aarav", "approved": True,  "score": 760, "income": 85000},
        {"name": "Meera", "approved": True,  "score": 760, "income": 85000},
    ]
    print("Test 1:", rank_applicants(applicants))
    print("Test 2:", rank_applicants([]))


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
