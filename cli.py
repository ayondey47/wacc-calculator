#!/usr/bin/env python3
"""Command-line interface for wacckit.

Provide the cost of equity directly, or let CAPM derive it:

    python cli.py --equity 600 --debt 400 --re 0.10 --rd 0.06 --tax 0.21

    python cli.py --equity 600 --debt 400 --rd 0.06 --tax 0.21 \
        --rf 0.03 --beta 1.2 --rm 0.09
"""
import argparse

from wacckit import cost_of_equity_capm, wacc


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Weighted average cost of capital.")
    parser.add_argument("--equity", type=float, required=True, help="market value of equity")
    parser.add_argument("--debt", type=float, required=True, help="market value of debt")
    parser.add_argument("--rd", type=float, required=True, help="pre-tax cost of debt")
    parser.add_argument("--tax", type=float, required=True, help="corporate tax rate")
    parser.add_argument("--re", type=float, default=None, help="cost of equity (direct)")
    # CAPM inputs (used if --re is omitted)
    parser.add_argument("--rf", type=float, default=None, help="risk-free rate (CAPM)")
    parser.add_argument("--beta", type=float, default=None, help="equity beta (CAPM)")
    parser.add_argument("--rm", type=float, default=None, help="market return (CAPM)")
    args = parser.parse_args(argv)

    if args.re is not None:
        re = args.re
    elif None not in (args.rf, args.beta, args.rm):
        re = cost_of_equity_capm(args.rf, args.beta, args.rm)
        print(f"Cost of equity (CAPM): {re * 100:.4f}%")
    else:
        parser.error("provide --re, or all of --rf --beta --rm for CAPM")

    res = wacc(args.equity, args.debt, re, args.rd, args.tax)
    print(f"Equity weight:          {res['equity_weight'] * 100:.2f}%")
    print(f"Debt weight:            {res['debt_weight'] * 100:.2f}%")
    print(f"Cost of equity:         {res['cost_of_equity'] * 100:.4f}%")
    print(f"After-tax cost of debt: {res['after_tax_cost_of_debt'] * 100:.4f}%")
    print(f"WACC:                   {res['wacc'] * 100:.4f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
