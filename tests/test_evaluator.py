from src.evaluator import evaluate_result


def test_evaluate_result_passed():
    result = {
        "returncode": 0,
        "stdout": "4 passed in 0.02s",
        "stderr": ""
    }
    evaluation = evaluate_result(result)
    assert evaluation["status"] == "passed"
    assert evaluation["confidence"] == 0.95


def test_evaluate_result_needs_review():
    result = {
        "returncode": 1,
        "stdout": "2 failed, 2 passed in 0.03s",
        "stderr": ""
    }
    evaluation = evaluate_result(result)
    assert evaluation["status"] == "needs_review"


def test_evaluate_result_failed_verification():
    result = {
        "returncode": 1,
        "stdout": "",
        "stderr": "unexpected error"
    }
    evaluation = evaluate_result(result)
    assert evaluation["status"] == "failed_verification"