from src.test_runner import run_pytest
from src.evaluator import evaluate_result


def main():
    result = run_pytest()
    evaluation = evaluate_result(result)

    print("=== BATCH EVALUATION SUMMARY ===")
    print(f"Return code: {result['returncode']}")
    print(f"Status: {evaluation['status']}")
    print(f"Confidence: {evaluation['confidence']}")
    print(f"Summary: {evaluation['summary']}")


if __name__ == "__main__":
    main()