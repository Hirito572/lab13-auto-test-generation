
"""
test_calc_ai2.py
Claude-generated pytest suite for calc.py.

Run:
    PYTHONPATH=. pytest tests_ai2 -v

The original calc.py is not modified.
"""

import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ============================================================
# 1. LETTER GRADE TESTS
# ============================================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
    ],
)
def test_letter_grade_valid_scores(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-1, -0.01, -100, 100.01, 101, 1000],
)
def test_letter_grade_out_of_range_raises_value_error(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    "score, expected",
    [
        (89.99, "B"),
        (79.99, "C"),
        (69.99, "D"),
        (59.99, "F"),
        (90.0, "A"),
    ],
)
def test_letter_grade_float_boundaries(score, expected):
    assert letter_grade(score) == expected


# ============================================================
# 2. GPA TESTS
# ============================================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 80], 3.5),
        ([90, 89, 80, 79], 3.0),
        ([60, 59], 0.5),
    ],
)
def test_gpa_valid_inputs(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "bad_scores",
    [[-1], [101], [90, 101], [-5, 80]],
)
def test_gpa_invalid_score_in_list_raises_value_error(bad_scores):
    with pytest.raises(ValueError):
        gpa(bad_scores)


def test_gpa_result_is_within_0_and_4():
    result = gpa([100, 85, 72, 61, 10])
    assert 0.0 <= result <= 4.0


# ============================================================
# 3. SCHOLARSHIP TESTS
# Actual calc.py specification:
# 100: GPA >= 3.8 and credits >= 15
#  70: GPA >= 3.4 and credits >= 12
#  50: GPA >= 3.0
#   0: otherwise or violation
# ============================================================

SCHOLARSHIP_CASES = [
    # 100% tier
    (4.0, 20, False, 100),
    (3.8, 15, False, 100),
    (3.79, 15, False, 70),
    (3.8, 14, False, 70),

    # 70% tier
    (3.4, 12, False, 70),
    (3.39, 12, False, 50),
    (3.4, 11, False, 50),

    # 50% tier
    (3.0, 0, False, 50),
    (2.99, 12, False, 0),

    # Not eligible
    (0.0, 0, False, 0),
    (2.0, 30, False, 0),
]


@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    SCHOLARSHIP_CASES,
)
def test_scholarship_threshold_cases(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 30),
        (3.9, 20),
        (3.5, 15),
        (3.0, 12),
        (2.0, 10),
        (0.0, 0),
    ],
)
def test_scholarship_violation_always_gives_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits, violation",
    [
        (g / 10, c, v)
        for g in range(0, 41, 5)
        for c in (0, 10, 15, 20, 30)
        for v in (False, True)
    ],
)
def test_scholarship_returns_only_allowed_values(
    gpa_val, credits, violation
):
    assert scholarship(gpa_val, credits, violation) in {
        0, 50, 70, 100
    }


def test_scholarship_is_monotonic_in_gpa_for_fixed_credits():
    gpas = [i / 20 for i in range(0, 81)]
    results = [scholarship(g, 30, False) for g in gpas]
    assert results == sorted(results)


@pytest.mark.parametrize(
    "gpa_val",
    [-0.01, -1, 4.01, 5, 100],
)
def test_scholarship_invalid_gpa_raises_value_error(gpa_val):
    with pytest.raises(ValueError):
        scholarship(gpa_val, 15, False)


@pytest.mark.parametrize(
    "credits",
    [-1, -10, -0.5],
)
def test_scholarship_negative_credits_raises_value_error(credits):
    with pytest.raises(ValueError):
        scholarship(3.5, credits, False)


@pytest.mark.parametrize("gpa_val", [0.0, 4.0])
def test_scholarship_gpa_boundary_values_are_accepted(gpa_val):
    assert scholarship(gpa_val, 15, False) in {
        0, 50, 70, 100
    }


def test_scholarship_zero_credits_is_accepted():
    assert scholarship(3.0, 0, False) == 50


# ============================================================
# 4. TOTAL SCORE TESTS
# ============================================================

def test_total_score_typical_valid_input():
    assert total_score(8, 30, 7, 9, 25) == 79


def test_total_score_all_minimum_values():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_maximum_values():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (1, 1, 1, 1, 1, 5),
    ],
)
def test_total_score_valid_boundary_and_mixed_values(
    att, lab, quiz1, quiz2, exam, expected
):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected


# Only mark the specific cases that fail because of the lab ceiling.
lab_ceiling_bug = pytest.mark.xfail(
    strict=True, raises=pytest.fail.Exception,
    reason="calc.py:62 accepts lab values above 40 through 50",
)

# Invalid input: one parameter out of range at a time

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=lab_ceiling_bug),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
    ids=[
        "attendance_below_0",
        "attendance_above_10",
        "lab_below_0",
        "lab_above_40",
        "quiz1_below_0",
        "quiz1_above_10",
        "quiz2_below_0",
        "quiz2_above_10",
        "exam_below_0",
        "exam_above_30",
    ],
)
def test_total_score_out_of_range_raises_value_error(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


# Targeted hidden-bug checks

@lab_ceiling_bug
def test_total_score_lab_41_must_be_rejected():
    with pytest.raises(ValueError):
        total_score(5, 41, 5, 5, 15)


@lab_ceiling_bug
def test_total_score_lab_41_is_not_silently_summed():
    try:
        result = total_score(0, 41, 0, 0, 0)
    except ValueError:
        return

    pytest.fail(
        f"lab=41 was incorrectly accepted; returned {result!r}"
    )


@pytest.mark.parametrize("lab", [40, 39])
def test_total_score_lab_upper_boundary_accepted(lab):
    assert total_score(0, lab, 0, 0, 0) == lab


@pytest.mark.parametrize("lab", [
    pytest.param(41, marks=lab_ceiling_bug),
    pytest.param(42, marks=lab_ceiling_bug),
    pytest.param(50, marks=lab_ceiling_bug),
    100,
])
def test_total_score_lab_above_40_rejected(lab):
    with pytest.raises(ValueError):
        total_score(5, lab, 5, 5, 15)


# Other upper-bound plus-one checks

@pytest.mark.parametrize(
    "kwargs",
    [
        dict(att=11, lab=0, quiz1=0, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=11, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=11, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=0, exam=31),
    ],
    ids=["att_11", "quiz1_11", "quiz2_11", "exam_31"],
)
def test_total_score_upper_bound_plus_one_rejected(kwargs):
    with pytest.raises(ValueError):
        total_score(**kwargs)


def test_total_score_multiple_invalid_values_raise_value_error():
    with pytest.raises(ValueError):
        total_score(-1, 50, 11, -2, 99)


def test_total_score_result_never_exceeds_100_for_valid_input():
    assert total_score(10, 40, 10, 10, 30) <= 100
