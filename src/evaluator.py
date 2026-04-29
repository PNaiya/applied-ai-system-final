def evaluate_result(test_result):
    stdout = test_result.get("stdout", "")
    returncode = test_result.get("returncode", 1)

    if returncode == 0:
        return {
            "status": "passed",
            "confidence": 0.95,
            "summary": "All tests passed after the AI-generated fix."
        }

    if "FAILED" in stdout or "failed" in stdout.lower():
        return {
            "status": "needs_review",
            "confidence": 0.45,
            "summary": "Some tests still failed. Human review is recommended."
        }

    return {
        "status": "failed_verification",
        "confidence": 0.20,
        "summary": "The system could not verify the fix."
    }