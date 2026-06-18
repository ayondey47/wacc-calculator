import pytest

from wacckit import (
    cost_of_equity_capm,
    after_tax_cost_of_debt,
    capital_weights,
    wacc,
)


def test_capm_cost_of_equity():
    # 3% + 1.2*(9%-3%) = 10.2%.
    assert cost_of_equity_capm(0.03, 1.2, 0.09) == pytest.approx(0.102)


def test_capm_beta_zero_is_risk_free():
    assert cost_of_equity_capm(0.03, 0.0, 0.09) == pytest.approx(0.03)


def test_after_tax_cost_of_debt():
    assert after_tax_cost_of_debt(0.06, 0.21) == pytest.approx(0.06 * 0.79)


def test_after_tax_zero_tax():
    assert after_tax_cost_of_debt(0.06, 0.0) == pytest.approx(0.06)


def test_after_tax_validation():
    with pytest.raises(ValueError):
        after_tax_cost_of_debt(0.06, 1.0)
    with pytest.raises(ValueError):
        after_tax_cost_of_debt(-0.01, 0.2)


def test_capital_weights():
    we, wd = capital_weights(600, 400)
    assert we == pytest.approx(0.6)
    assert wd == pytest.approx(0.4)


def test_weights_sum_to_one():
    we, wd = capital_weights(750, 250)
    assert we + wd == pytest.approx(1.0)


def test_weights_validation():
    with pytest.raises(ValueError):
        capital_weights(0, 0)
    with pytest.raises(ValueError):
        capital_weights(-100, 50)


def test_wacc_known_value():
    # 60% equity @ 10%, 40% debt @ 6% pre-tax, 21% tax.
    # = 0.6*0.10 + 0.4*0.06*0.79 = 0.06 + 0.018960 = 0.078960
    res = wacc(600, 400, 0.10, 0.06, 0.21)
    assert res["wacc"] == pytest.approx(0.078960)
    assert res["equity_weight"] == pytest.approx(0.6)
    assert res["after_tax_cost_of_debt"] == pytest.approx(0.0474)


def test_all_equity_wacc_equals_cost_of_equity():
    res = wacc(1000, 0, 0.12, 0.06, 0.21)
    assert res["wacc"] == pytest.approx(0.12)


def test_all_debt_wacc_equals_after_tax_debt():
    res = wacc(0, 1000, 0.12, 0.08, 0.25)
    assert res["wacc"] == pytest.approx(0.08 * 0.75)


def test_more_debt_lowers_wacc_when_debt_cheaper():
    # After-tax debt (4.74%) < equity (10%): more debt should reduce WACC.
    low_debt = wacc(900, 100, 0.10, 0.06, 0.21)["wacc"]
    high_debt = wacc(500, 500, 0.10, 0.06, 0.21)["wacc"]
    assert high_debt < low_debt


def test_capm_then_wacc_integration():
    re = cost_of_equity_capm(0.03, 1.2, 0.09)  # 10.2%
    res = wacc(600, 400, re, 0.06, 0.21)
    expected = 0.6 * 0.102 + 0.4 * 0.06 * 0.79
    assert res["wacc"] == pytest.approx(expected)
