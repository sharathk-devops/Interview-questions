import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from record_helper import record_attempt
import re


def normalize_symptoms(raw_text):
    """
    Parse, clean, validate, and deduplicate comma-separated symptom tags
    preserving order of first appearance.
    """
    # TODO: Implement your solution here
    pass


def _run_samples():
    print("Test 1:", normalize_symptoms("  Fever!,  mild   cough, FEVER , , head-ache?  "))
    print("Test 2:", normalize_symptoms("   ,,,  "))
    print("Test 3:", normalize_symptoms(None))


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
