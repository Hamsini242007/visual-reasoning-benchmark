class Validator:

    @staticmethod
    def normalize(text):
        return (
            text.lower()
            .replace(".", "")
            .replace(",", "")
            .strip()
        )

    @classmethod
    def exact(cls, predicted, expected):
        return cls.normalize(predicted) == cls.normalize(expected)

    @classmethod
    def contains(cls, predicted, expected):
        return cls.normalize(expected) in cls.normalize(predicted)

    @classmethod
    def validate(cls, predicted, expected):

        if cls.exact(predicted, expected):
            return {
                "correct": True,
                "method": "exact_match"
            }

        if cls.contains(predicted, expected):
            return {
                "correct": True,
                "method": "containment"
            }

        return {
            "correct": False,
            "method": "failed"
        }