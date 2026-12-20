
import pytest
from hypothesis import example, given, strategies as st
import calc


# 1. Үсгэн дүн нь онооны ангилалтай таарна
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_valid_range(score):
    index = sum(score >= limit for limit in (60, 70, 80, 90))
    assert calc.letter_grade(score) == "FDCBA"[index]


# 2. Гаралтын олонлог
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_output_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 3. Алдааны гэрээ
@given(score=st.one_of(
    st.floats(max_value=-0.01, allow_nan=False),
    st.floats(min_value=100.01, allow_nan=False)
))
def test_letter_grade_invalid_input(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 4. Доод ангиллын зааг
@given(score=st.floats(min_value=0, max_value=59.99, allow_nan=False))
def test_letter_grade_below_60(score):
    assert calc.letter_grade(score) == "F"


# 5. Монотон шинж
@given(
    score=st.floats(min_value=0, max_value=99, allow_nan=False),
    increase=st.floats(min_value=0, max_value=1, allow_nan=False)
)
def test_letter_grade_monotonic(score, increase):
    higher = min(100, score + increase)
    grades = ["F", "D", "C", "B", "A"]
    assert grades.index(calc.letter_grade(higher)) >= grades.index(calc.letter_grade(score))


# 6. Scholarship invariant
@given(
    gpa=st.floats(min_value=0, max_value=4, allow_nan=False),
    credits=st.integers(min_value=0, max_value=200),
    violation=st.booleans()
)
def test_scholarship_valid_range(gpa, credits, violation):
    result = calc.scholarship(gpa, credits, violation)
    assert result in {0, 50, 70, 100}


# 7. Total score output range
@given(
    att=st.floats(min_value=0, max_value=10, allow_nan=False),
    lab=st.floats(min_value=0, max_value=40, allow_nan=False),
    quiz1=st.floats(min_value=0, max_value=10, allow_nan=False),
    quiz2=st.floats(min_value=0, max_value=10, allow_nan=False),
    exam=st.floats(min_value=0, max_value=30, allow_nan=False)
)
def test_total_score_valid_range(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


# 8. Нуугдсан алдааны шалгалт: lab 40-өөс их бол ValueError
@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="calc.py:62 accepts lab=41..50, exceeding 40")
@example(lab=41.0)
@given(lab=st.floats(min_value=40.01, max_value=60, allow_nan=False))
def test_total_score_lab_above_40_rejected(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)


# 9. Хүчингүй сөрөг оролт
@given(lab=st.floats(min_value=-100, max_value=-0.01, allow_nan=False))
def test_total_score_negative_lab_rejected(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)


# 10. GPA хоосон жагсаалт
def test_gpa_empty_list_raises_error():
    with pytest.raises(ValueError):
        calc.gpa([])


# 11. Дүнгийн жагсаалтыг давтахад голч хэвээр байна.
@given(scores=st.lists(st.integers(0, 100), min_size=1, max_size=40))
def test_gpa_repeating_scores_preserves_average(scores):
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


# 12. Xfail-д ороогүй мужийг тусад нь хамгаална.
@given(lab=st.integers(min_value=51, max_value=1000))
def test_total_score_above_50_still_rejected(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 15)


# Нэг талбарыг л мужаас гаргаж бусад дөрвийг хүчинтэй байлгана.
LIMITS = (10, 40, 10, 10, 30)
VALID_PARTS = st.tuples(*(st.integers(0, upper) for upper in LIMITS))


@pytest.mark.parametrize("field", range(5), ids=["att", "lab", "quiz1", "quiz2", "exam"])
@pytest.mark.parametrize("side", ["below", "above"])
@given(parts=VALID_PARTS, distance=st.integers(min_value=1, max_value=1000))
def test_one_invalid_field_raises(field, side, parts, distance):
    args = list(parts)
    if side == "below":
        args[field] = -distance
    elif field == 1:
        # 41–50 is checked separately by the pinned regression above.
        args[field] = 50 + distance
    else:
        args[field] = LIMITS[field] + distance
    with pytest.raises(ValueError):
        calc.total_score(*args)
