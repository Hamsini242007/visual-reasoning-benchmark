
import sys
from pathlib import Path

# Add the repository root to Python's import path.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.circuits.generator import create_circuit
from src.circuits.questions import QuestionGenerator


def main():
    generator = QuestionGenerator()

    for index in range(5):
        circuit = create_circuit(seed=index)
        questions = generator.generate(circuit)

        print(f"\n{'=' * 50}")
        print(f"CIRCUIT {index}")
        print(f"{'=' * 50}")

        for number, item in enumerate(questions, start=1):
            print(f"\nQ{number}: {item.question}")
            print(f"Ground truth: {item.answer}")
            print(f"Category: {item.category}")

    print("\nQuestion-generation verification complete.")


if __name__ == "__main__":
    main()
