import math


def safe_average(values):
    """
    Compute average of valid finite numeric items (int/float/numeric strings),
    ignoring None, bools, NaN, inf, and invalid strings. Round to 2 decimals.
    Return None if no valid numbers exist.
    """
    # TODO: Implement your solution here
    pass


if __name__ == '__main__':
    import subprocess, sys
    from pathlib import Path
    subprocess.run([sys.executable, str(Path(__file__).with_name('run_tests.py'))])
