# WACC Calculator

[![tests](https://github.com/ayondey47/wacc-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/wacc-calculator/actions/workflows/tests.yml)

A dependency-free **weighted average cost of capital** calculator. Derives the
cost of equity from **CAPM**, the **after-tax cost of debt**, and blends them by
capital-structure weights into a single discount rate — the hurdle rate you'd
feed into a DCF.

`WACC = (E/V)·Re + (D/V)·Rd·(1 − Tc)`

## Install

Python 3.10+ standard library only.

```bash
git clone https://github.com/ayondey47/wacc-calculator.git
cd wacc-calculator
```

## Usage

```bash
# Cost of equity from CAPM, then WACC
python cli.py --equity 600 --debt 400 --rd 0.06 --tax 0.21 \
              --rf 0.03 --beta 1.2 --rm 0.09
#   Cost of equity (CAPM): 10.2000%
#   WACC:                   8.0160%

# Or supply the cost of equity directly
python cli.py --equity 600 --debt 400 --re 0.10 --rd 0.06 --tax 0.21
```

`--equity`/`--debt` are market values; all rates are decimals.

## Library use

```python
from wacckit import cost_of_equity_capm, after_tax_cost_of_debt, wacc

re = cost_of_equity_capm(risk_free=0.03, beta=1.2, market_return=0.09)  # 0.102
res = wacc(equity_value=600, debt_value=400, cost_of_equity=re,
           pretax_cost_of_debt=0.06, tax_rate=0.21)
res["wacc"]                    # 0.08016
res["after_tax_cost_of_debt"]  # 0.0474
```

The tax shield makes debt cheaper than its coupon, so when after-tax debt is
below the cost of equity, adding leverage lowers WACC (covered by a test).

## Tests

```bash
python -m pytest
```

13 tests cover the CAPM cost of equity, after-tax debt and the tax shield,
capital weights summing to one, a hand-computed WACC (8.016%), the all-equity
and all-debt limits, the leverage-lowers-WACC property, and CAPM→WACC
integration.

## License

MIT — see [LICENSE](LICENSE).
