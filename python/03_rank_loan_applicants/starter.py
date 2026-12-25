def rank_applicants(applicants):
    """
    Return applicant names sorted by:
    (approved DESC, score DESC, income DESC, name ASC case-insensitive).
    """
    # TODO: Implement your solution here
    pass


if __name__ == '__main__':
    import subprocess, sys
    from pathlib import Path
    subprocess.run([sys.executable, str(Path(__file__).with_name('run_tests.py'))])
