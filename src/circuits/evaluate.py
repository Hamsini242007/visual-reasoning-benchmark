import json
from pathlib import Path

from .generator import create_circuit
from .questions import QuestionGenerator
from .validator import Validator


def evaluate_answer(question, model_answer):
    result = Validator.validate(
        model_answer,
        question.answer
    )

    return {
        "question": question.question,
        "category": question.category,
        "ground_truth": question.answer,
        "model_answer": model_answer,
        "correct": result["correct"],
        "validation_method": result["method"],
    }


def create_evaluation_template(seed=0):

    circuit = create_circuit(seed)
    questions = QuestionGenerator().generate(circuit)

    results = []

    for q in questions:
        results.append(
            evaluate_answer(q, "[MODEL ANSWER]")
        )

    return {
        "image": f"data/generated/circuits/circuit_{seed}.png",
        "results": results,
    }


if __name__ == "__main__":

    output_dir = Path("data/results")
    output_dir.mkdir(parents=True, exist_ok=True)

    for seed in range(5):

        result = create_evaluation_template(seed)

        path = output_dir / f"evaluation_{seed}.json"

        with open(path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

    print("Evaluation templates generated.")