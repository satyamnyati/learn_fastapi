"""adding test cases"""
from main import sq_sum
from main import InputData


def test_sq_sum():
    """Test the sq_sum function"""
    assert sq_sum(InputData(x=1, y=2)) == {"mod": 5}
    assert sq_sum(InputData(x=3, y=2)) == {"mod": 13}
    assert sq_sum(InputData(x=6, y=2)) == {"mod": 40}
    assert sq_sum(InputData(x=1, y=7)) == {"mod": 50}
    assert sq_sum(InputData(x=0, y=0.1)) == {"mod": 0.01}
