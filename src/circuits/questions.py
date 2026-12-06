from dataclasses import dataclass

from .solver import CircuitSolver


@dataclass
class CircuitQuestion:
    question: str
    answer: str
    category: str


class QuestionGenerator:

    def generate(self, circuit):

        solver = CircuitSolver()

        questions = []

        questions.append(
            CircuitQuestion(
                "What is the state of switch S1?",
                solver.switch_state(circuit),
                "component_state"
            )
        )

        questions.append(
            CircuitQuestion(
                "Which resistor is connected before the parallel branches?",
                "R1",
                "topology"
            )
        )

        questions.append(
            CircuitQuestion(
                "Which resistors form the parallel branches?",
                "R2 and R3",
                "topology"
            )
        )

        questions.append(
            CircuitQuestion(
                "How many resistors are visible in the circuit?",
                str(len(solver.resistor_labels(circuit))),
                "counting"
            )
        )

        return questions