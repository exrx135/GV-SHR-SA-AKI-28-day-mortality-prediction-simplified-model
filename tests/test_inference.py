import pytest
import io
import lzma
import numpy as np
from saaki23 import _unpack_arrays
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

def test_compact_tree_decode():
    # Synthetic example of a forest containing only small test trees.
    f = np.tile(np.array([0, 1, -2, -2, -2], dtype=np.int8), 900)
    b = io.BytesIO()
    np.savez(b, feature=f, threshold=np.tile(np.array([1.,2.], np.float32),900),
             leaf=np.array([0.,0.25,1.]),code=np.tile(np.array([2,1,0]),900))
    a=_unpack_arrays(b"SAET2"+lzma.compress(b.getvalue()))
    assert np.array_equal(a["roots"].ravel(), np.arange(900)*5)
    assert np.array_equal(a["jump"], np.tile([4,2,0,0,0],900))
    assert np.array_equal(a["value"], np.tile([1.,2.,1.,0.25,0.],900))
