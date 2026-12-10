#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_3 = calc_.letter_grade(score=3.4)
    assert var_3 == "F"


def test_1():
    var_0 = calc_.gpa(scores=b"G")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_2():
    var_0 = calc_.gpa(scores=b"G")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_3():
    var_9 = calc_.scholarship(gpa_val=True, credits=238, has_violation="#eK")
    assert var_9 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"#k\xb2bv\xa5JQ\xda\xbc\xf0k\xd6x\xbdR\x98e")


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(57.12, -546, 1367))


def test_6():
    var_51 = True
    var_58 = calc_.total_score(
        att=var_51, lab=var_51, quiz1=False, quiz2=var_51, exam=var_51
    )
    assert var_58 == 4


def test_7():
    var_0 = set
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=977,
            credits=['7b\\<w7s\\%j~]3&Z\x0b\rD"', False, var_0],
            has_violation=var_0,
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1, lab=(), quiz1={False, "\x0ciffF@"}, quiz2=None, exam=[]
        )


def test_9():
    var_6 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(
            att=4421.4,
            lab=var_6,
            quiz1=var_6,
            quiz2=var_6,
            exam=complex(2673.15, -2699.54),
        )


def test_10():
    var_0 = dict
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=1220.33, quiz1=var_0, quiz2=var_0, exam=False)


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2694.96, credits=1800, has_violation=list)


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"_\xf4`\xa4U\x19\xb7\xb1\x1d")


def test_13():
    var_54 = object
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-3621,
            quiz1=b"\xd1\x85\xd3\xef\xdc\x9d\xd6\xf9HH\xbe\xb8\x8e0u&Y",
            quiz2=var_54,
            exam=var_54,
        )


def test_14():
    var_51 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_51, lab=var_51, quiz1=210.51, quiz2=var_51, exam=var_51
        )


def test_15():
    var_51 = False
    var_58 = calc_.scholarship(gpa_val=var_51, credits=var_51, has_violation={})
    assert var_58 == 0


def test_16():
    var_51 = False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_51, credits=-1, has_violation=var_51)


def test_17():
    var_51 = True
    var_66 = calc_.total_score(
        att=var_51, lab=var_51, quiz1=False, quiz2=var_51, exam=var_51
    )
    assert var_66 == 4
    var_67 = calc_.scholarship(gpa_val=var_66, credits=var_66, has_violation=[])
    assert var_67 == 50


def test_18():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[80.1, 1102])


def test_19():
    var_51 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_51, lab=var_51, quiz1=-421, quiz2=var_51, exam=var_51)


def test_20():
    var_51 = True
    var_69 = calc_.total_score(
        att=var_51, lab=var_51, quiz1=False, quiz2=var_51, exam=var_51
    )
    assert var_69 == 4
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_51, lab=var_69, quiz1=var_69, quiz2=91.36, exam=var_69
        )


@pytest.mark.xfail(strict=True)
def test_21():
    var_51 = True
    var_66 = calc_.total_score(
        att=var_51, lab=var_51, quiz1=False, quiz2=var_51, exam=var_51
    )
    assert var_66 == 4
    var_67 = calc_.scholarship(gpa_val=var_66, credits=1339, has_violation=None)
    assert var_67 == 100
    var_70 = calc_.letter_grade(score=var_67)
    assert var_70 == "A"
    var_71 = list
    calc_.scholarship(gpa_val=var_71, credits=var_71, has_violation=var_71)


def test_22():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1dA4\x94\x0f\xebs\x99\x9b?a\xad \xb3\xfc\xcdIY\xb5")


def test_23():
    var_51 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_51, lab=var_51, quiz1=var_51, quiz2=var_51, exam=-392.25
        )


def test_24():
    var_51 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_51, lab=30, quiz1=var_51, quiz2=var_51, exam=3623.71)


def test_25():
    var_51 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_51, lab=False, quiz1=var_51, quiz2=-3532.94, exam=var_51
        )
