import pytest
from saaki23 import EXAMPLE, FIELDS, ResearchModel, glycemic

def test_field_contract():
    assert len(FIELDS)==len(EXAMPLE)==23
    assert tuple(EXAMPLE)==FIELDS
    assert 'krt' not in FIELDS
    assert FIELDS[-2:]==('shr','gv')

def test_glycemic_units():
    shr,gv=glycemic(170,6.3,[108,144,180])
    assert shr==pytest.approx(170/(28.7*6.3-46.7))
    assert gv==pytest.approx(25.0)
    with pytest.raises(ValueError):
        glycemic(170,6.3,[108,144])

def test_wrong_key_rejected():
    with pytest.raises(ValueError):
        ResearchModel(b"invalid","invalid")
