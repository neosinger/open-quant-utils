import pytest
from open_quant_utils import position_size


def test_position_size_basic() -> None:
    assert position_size(10_000, 0.01, 100.0, 95.0) == pytest.approx(20.0)


def test_position_size_invalid_stop() -> None:
    with pytest.raises(ValueError):
        position_size(10_000, 0.01, 100.0, 100.0)
