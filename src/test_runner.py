import subprocess


def run_pytest():
    result = subprocess.run(
        ["pytest", "buggy_game/test_game.py", "-q"],
        capture_output=True,
        text=True
    )
    return {
        "returncode": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr
    }