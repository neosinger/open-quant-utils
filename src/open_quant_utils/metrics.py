from __future__ import annotations


def position_size(
    account_equity: float,
    risk_fraction: float,
    entry_price: float,
    stop_price: float,
) -> float:
    "Return unit size for a fixed-fractional risk budget."
    if account_equity <= 0:
        raise ValueError("account_equity must be positive")
    if not (0 < risk_fraction < 1):
        raise ValueError("risk_fraction must be between 0 and 1")
    risk_per_unit = abs(entry_price - stop_price)
    if risk_per_unit == 0:
        raise ValueError("entry_price and stop_price must differ")
    return (account_equity * risk_fraction) / risk_per_unit
