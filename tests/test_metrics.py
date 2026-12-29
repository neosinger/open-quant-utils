import pytest
from open_quant_utils import position_size, rolling_z_score


def test_position_size_basic() -> None:
    assert position_size(10_000, 0.01, 100.0, 95.0) == pytest.approx(20.0)


def test_position_size_invalid_stop() -> None:
    with pytest.raises(ValueError):
        position_size(10_000, 0.01, 100.0, 100.0)


def test_rolling_z_score_population_windows() -> None:
    assert rolling_z_score([1, 2, 3, 1], 3) == pytest.approx([1.22474487139, -1.22474487139])


def test_rolling_z_score_default_period() -> None:
    assert rolling_z_score([0.0] * 19 + [1.0]) == pytest.approx([19 ** 0.5])


@pytest.mark.parametrize("period", [-1, 0, 1, 4, 2.5, True])
def test_rolling_z_score_invalid_period(period: int) -> None:
    with pytest.raises(ValueError):
        rolling_z_score([1, 2, 3], period)


def test_rolling_z_score_constant_later_window() -> None:
    with pytest.raises(ValueError, match="zero variance"):
        rolling_z_score([1, 2, 2], 2)
