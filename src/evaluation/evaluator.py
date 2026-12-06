
import csv
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.circuits.generator import create_circuit
from src.circuits.questions import QuestionGenerator
from src.models.gemini_client import GeminiClient
from src.models.nemotron_client import NemotronClient


DATA_DIR = ROOT / "data" / "generated" / "circuits"
RESULTS_DIR = ROOT / "data" / "results"
CACHE_FILE = RESULTS_DIR / "responses.json"


def normalize(text):
    """Normalize answers for simple exact-match comparison."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return " ".join(text.split())

def normalize_numbers(text):
    number_words = {
        "zero": "0",
        "one": "1",
        "two": "2",
        "three": "3",
        "four": "4",
        "five": "5",
        "six": "6",
        "seven": "7",
        "eight": "8",
        "nine": "9",
        "ten": "10",
    }

    words = text.split()

    return " ".join(
        number_words.get(word, word)
        for word in words
    )

def is_correct(prediction, expected):
    """
    Check whether the expected answer appears as a complete
    token or phrase in the model's response.
    """
    prediction = normalize_numbers(normalize(prediction))
    expected =normalize_numbers(normalize(expected))

    if not prediction or not expected:
        return False

    # Match individual answer tokens or complete phrases.
    expected_tokens = expected.split()
    prediction_tokens = prediction.split()

    if expected == prediction:
        return True

    # Handle answers such as "R2 and R3" in explanatory sentences.
    if len(expected_tokens) > 1:
        return all(
            token in prediction_tokens
            for token in expected_tokens
            if token != "and"
        )

    return expected in prediction_tokens


def load_cache():
    if CACHE_FILE.exists():
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}


def save_cache(cache):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache, file, indent=2)


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    models = {
        "Gemini": GeminiClient(),
        "Nemotron": NemotronClient(),
    }

    question_generator = QuestionGenerator()
    cache = load_cache()

    results = []

    for index in range(5):
        image_path = DATA_DIR / f"circuit_{index}.png"

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        circuit = create_circuit(seed=index)
        questions = question_generator.generate(circuit)

        print(f"\nEvaluating circuit {index}")

        for question_index, item in enumerate(questions):
            task_id = f"circuit_{index}_q{question_index + 1}"

            for model_name, model in models.items():
                cache_key = f"{model_name}:{task_id}"

                if cache_key in cache:
                    response = cache[cache_key]["response"]
                    print(f"  {model_name}: cached")
                else:
                    print(f"  {model_name}: calling API...")

                    try:
                        response = model.ask(
                            str(image_path),
                            item.question
                        )

                        cache[cache_key] = {
                            "response": response,
                            "timestamp": datetime.now(
                                timezone.utc
                            ).isoformat(),
                        }

                        save_cache(cache)

                    except Exception as error:
                        print(f"  ERROR ({model_name}): {error}")

                        cache[cache_key] = {
                            "response": "",
                            "error": str(error),
                            "timestamp": datetime.now(
                                timezone.utc
                            ).isoformat(),
                        }

                        save_cache(cache)
                        response = ""

                correct = is_correct(response, item.answer)

                results.append({
                    "task_id": task_id,
                    "circuit_id": index,
                    "model": model_name,
                    "category": item.category,
                    "question": item.question,
                    "ground_truth": item.answer,
                    "prediction": response,
                    "correct": correct,
                })

                print(
                    f"    Result: {'CORRECT' if correct else 'INCORRECT'}"
                )

    # Save detailed results.
    results_file = RESULTS_DIR / "evaluation_results.json"

    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)

    # Calculate overall and category accuracy.
    summary = defaultdict(lambda: {
        "correct": 0,
        "total": 0,
    })

    for result in results:
        key = (result["model"], result["category"])
        summary[key]["total"] += 1
        summary[key]["correct"] += int(result["correct"])

    report = []

    print("\n========== ACCURACY REPORT ==========")

    for (model_name, category), values in sorted(summary.items()):
        accuracy = (
            values["correct"] / values["total"] * 100
        )

        row = {
            "model": model_name,
            "category": category,
            "correct": values["correct"],
            "total": values["total"],
            "accuracy_percent": round(accuracy, 2),
        }

        report.append(row)

        print(
            f"{model_name:10} | {category:15} | "
            f"{values['correct']}/{values['total']} | "
            f"{accuracy:.2f}%"
        )

    report_file = RESULTS_DIR / "accuracy_report.json"

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    # Save CSV for easy inspection and plotting.
    csv_file = RESULTS_DIR / "accuracy_report.csv"

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "model",
                "category",
                "correct",
                "total",
                "accuracy_percent",
            ],
        )
        writer.writeheader()
        writer.writerows(report)

    print("\nEvaluation finished.")
    print(f"Detailed results: {results_file}")
    print(f"Accuracy report: {report_file}")
    print(f"CSV report: {csv_file}")
    print(f"Cached responses: {CACHE_FILE}")


if __name__ == "__main__":
    main()
