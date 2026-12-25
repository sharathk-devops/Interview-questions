import re


def normalize_symptoms(raw_text):
    """
    Parse, clean, validate, and deduplicate comma-separated symptom tags
    preserving order of first appearance.
    """
    # TODO: Implement your solution here
    pass


if __name__ == '__main__':
    import subprocess, sys
    from pathlib import Path
    subprocess.run([sys.executable, str(Path(__file__).with_name('run_tests.py'))])
