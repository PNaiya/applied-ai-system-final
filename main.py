from src.ai_debugger import read_buggy_code, get_fixed_code, write_fixed_code
from src.test_runner import run_pytest
from src.evaluator import evaluate_result
from src.logger_utils import log_event


def main():
    print("Starting Game Glitch Investigator+...\n")

    original_code = read_buggy_code()
    log_event("original_code_loaded", {"code": original_code})

    fixed_code = get_fixed_code(original_code)
    log_event("ai_fix_generated", {"fixed_code": fixed_code})

    write_fixed_code(fixed_code)
    log_event("fixed_code_written", {"message": "Updated buggy_game/game.py with AI-generated fix"})

    test_result = run_pytest()
    log_event("pytest_completed", test_result)

    evaluation = evaluate_result(test_result)
    log_event("evaluation_completed", evaluation)

    print("=== TEST OUTPUT ===")
    print(test_result["stdout"])
    if test_result["stderr"]:
        print(test_result["stderr"])

    print("=== EVALUATION ===")
    print(f"Status: {evaluation['status']}")
    print(f"Confidence: {evaluation['confidence']}")
    print(f"Summary: {evaluation['summary']}")


if __name__ == "__main__":
    main()