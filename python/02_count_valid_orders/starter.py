def count_valid_orders(orders):
    """
    Count valid (non-cancelled, non-empty category) orders per normalized category.
    Return (counts_dict, top_category) with alphabetical tie-breaking.
    """
    # TODO: Implement your solution here
    pass


if __name__ == '__main__':
    import subprocess, sys
    from pathlib import Path
    subprocess.run([sys.executable, str(Path(__file__).with_name('run_tests.py'))])
