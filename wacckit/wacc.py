"""Weighted average cost of capital (WACC).

    WACC = (E/V)·Re + (D/V)·Rd·(1 − Tc)

where E and D are the market values of equity and debt, V = E + D, Re is the
cost of equity, Rd the pre-tax cost of debt, and Tc the corporate tax rate.
All rates are decimals (0.08 == 8%).
"""
from __future__ import annotations

from typing import Dict, Tuple


def cost_of_equity_capm(risk_free: float, beta: float, market_return: float) -> float:
    """CAPM cost of equity: ``Re = Rf + beta·(Rm − Rf)``."""
    return risk_free + beta * (market_return - risk_free)


def after_tax_cost_of_debt(pretax_cost: float, tax_rate: float) -> float:
    """After-tax cost of debt: ``Rd·(1 − Tc)``."""
    if not 0.0 <= tax_rate < 1.0:
        raise ValueError("tax_rate must be in [0, 1)")
    if pretax_cost < 0:
        raise ValueError("pretax_cost cannot be negative")
    return pretax_cost * (1.0 - tax_rate)


def capital_weights(equity_value: float, debt_value: float) -> Tuple[float, float]:
    """Return ``(equity_weight, debt_weight)`` from market values."""
    if equity_value < 0 or debt_value < 0:
        raise ValueError("values cannot be negative")
    total = equity_value + debt_value
    if total <= 0:
        raise ValueError("total capital must be positive")
    return equity_value / total, debt_value / total


def wacc(
    equity_value: float,
    debt_value: float,
    cost_of_equity: float,
    pretax_cost_of_debt: float,
    tax_rate: float,
) -> Dict[str, float]:
    """Compute WACC and its components.

    Returns a dict with the equity/debt weights, after-tax cost of debt, and the
    blended ``wacc``.
    """
    we, wd = capital_weights(equity_value, debt_value)
    rd_after = after_tax_cost_of_debt(pretax_cost_of_debt, tax_rate)
    blended = we * cost_of_equity + wd * rd_after
    return {
        "equity_weight": we,
        "debt_weight": wd,
        "cost_of_equity": cost_of_equity,
        "after_tax_cost_of_debt": rd_after,
        "wacc": blended,
    }
