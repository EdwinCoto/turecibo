"""Helpers for calculating Peruvian sales tax."""

import math


def calculate_igv(total_amount: float) -> float:
    """Calculate the 18% IGV included in a non-negative total."""
    if not math.isfinite(total_amount) or total_amount < 0:
        raise ValueError("total_amount must be finite and non-negative")

    return round(total_amount * (0.18 / 1.18), 2)
