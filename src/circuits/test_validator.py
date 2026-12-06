from .validator import Validator


def test_correct_answer():
    assert Validator.validate("closed", "closed")["correct"]


def test_wrong_answer():
    assert not Validator.validate("open", "closed")["correct"]


def test_correct_topology():
    assert Validator.validate(
        "R2 and R3",
        "R2 and R3"
    )["correct"]


def test_wrong_topology():
    assert not Validator.validate(
        "R1 and R2",
        "R2 and R3"
    )["correct"]


if __name__ == "__main__":
    test_correct_answer()
    test_wrong_answer()
    test_correct_topology()
    test_wrong_topology()

    print("All validator tests passed.")