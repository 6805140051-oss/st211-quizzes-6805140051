import pytest
import sys


@pytest.mark.skip(reason="Feature not implemented yet")
def test_future_feature():
    assert False  # w o u l d f a i l , b u t i s skipped


@pytest.mark.skipif(sys.version_info < (3, 8), reason="Requires Python 3.8+")
def test_needs_modern_python():
    assert True
