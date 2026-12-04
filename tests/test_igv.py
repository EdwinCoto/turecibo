import pytest

from services.igv import calculate_igv


@pytest.mark.parametrize(
    ("total_amount", "expected"),
    [
        (118.0, 18.0),
        (59.0, 9.0),
        (0.0, 0.0),
    ],
)
def test_calculate_igv_for_normal_totals(total_amount, expected):
    assert calculate_igv(total_amount) == expected


@pytest.mark.parametrize(
    ("total_amount", "expected"),
    [
        (10.0, 1.53),
        (0.01, 0.0),
    ],
)
def test_calculate_igv_rounds_to_two_decimal_places(total_amount, expected):
    assert calculate_igv(total_amount) == expected


@pytest.mark.parametrize("total_amount", [-0.01, float("inf"), float("-inf"), float("nan")])
def test_calculate_igv_rejects_negative_or_non_finite_totals(total_amount):
    with pytest.raises(ValueError):
        calculate_igv(total_amount)
