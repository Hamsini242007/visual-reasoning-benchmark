class Validator:

    @staticmethod
    def normalize(value):
        if value is None:
            return ""

        value = str(value).strip().lower()

        replacements = {
            "open circuit": "open",
            "closed circuit": "closed",
            "resistors": "resistor",
            "capacitors": "capacitor",
            "diodes": "diode",
        }

        for old, new in replacements.items():
            value = value.replace(old, new)

        return value

    @staticmethod
    def validate(predicted, expected):
        p = Validator.normalize(predicted)
        e = Validator.normalize(expected)

        correct = False

        if p == e:
            correct = True
        else:
            try:
                correct = float(p) == float(e)
            except ValueError:
                p_items = sorted(
                    x.strip() for x in p.split(",") if x.strip()
                )
                e_items = sorted(
                    x.strip() for x in e.split(",") if x.strip()
                )
                correct = p_items == e_items

        return {
            "predicted": predicted,
            "expected": expected,
            "correct": correct,
        }

    @staticmethod
    def evaluate(predictions):
        results = [
            Validator.validate(
                item.get("predicted"),
                item.get("expected"),
            )
            for item in predictions
        ]

        total = len(results)
        correct = sum(r["correct"] for r in results)

        return {
            "total": total,
            "correct": correct,
            "incorrect": total - correct,
            "accuracy": correct / total if total else 0.0,
            "results": results,
        }