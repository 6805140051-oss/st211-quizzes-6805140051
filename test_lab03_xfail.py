import pytest


@pytest.mark.xfail(reason="Known bug #123, fix pending")
def test_known_broken_feature():
    assert 1 == 2  # c u r r e n t l y broken


@pytest.mark.xfail(reason="Might pass sometimes")
def test_actually_works_now():
    assert 1 == 1  # t h i s w i l l XPASS
