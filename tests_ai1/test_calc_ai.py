
import pytest
import calc


@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (70, "C"),
    (80, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_average():
    assert calc.gpa([90, 80, 70]) == pytest.approx(3.0)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_scholarship_maximum():
    assert calc.scholarship(3.8, 15, False) == 100


def test_scholarship_violation():
    assert calc.scholarship(4.0, 20, True) == 0


def test_total_score_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="calc.py:62 accepts lab=41 and returns 101")
def test_total_score_lab_boundary():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)

# Coverage improvement iteration

@pytest.mark.parametrize("gpa, credits", [
    (-0.1, 15),
    (4.1, 15),
    (3.5, -1),
])
def test_scholarship_invalid_inputs(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize("gpa, credits, expected", [
    (3.79, 15, 70),
    (3.4, 12, 70),
    (3.0, 9, 50),
    (2.99, 15, 0),
])
def test_scholarship_boundaries(gpa, credits, expected):
    assert calc.scholarship(gpa, credits, False) == expected


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 20, -1, 5, 15),
    (5, 20, 5, 11, 15),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid_inputs(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
