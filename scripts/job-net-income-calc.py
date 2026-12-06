#!/usr/bin/env python3
"""job-net-income-calc.py: estimate UK net monthly take-home for a permanent,
salaried job lead, so it can be compared directly with your current net income.

Uses England income tax bands and Class 1 employee National Insurance rates.
The constants below are the 2024/25 figures. Check them against HMRC's current
rates before trusting the output, and change them if they have moved.

Pension is assumed to be salary sacrifice (or a net pay arrangement): the
employee percentage reduces both taxable pay and NI-able pay. If your scheme
is relief at source instead, this script overstates your NI saving. Check your
scheme type first.

For contract or day-rate leads do NOT use this script. Use a real IR35
calculator, which models Ltd company running costs and unbilled downtime that
this script does not attempt. A plain day rate multiplied by working days
overstates a contract by around ten percent.

Check it against your own payslip once: run it with your salary and pension
percentages and compare the net figure. Note the difference in
Jobs/candidate.md so you know how far to trust it.

Some employers reinvest their own employer-NI saving on your sacrificed amount
back into your pension, on top of their stated contribution. That is specific
to a scheme, and most employers don't do it, so it is an optional flag
(--ni-uplift-pct). Only enable it once you have confirmed the role's scheme
does this.

Usage:
    python3 job-net-income-calc.py --salary 75000 --employee-pension-pct 5 \\
        --employer-pension-pct 5
"""
import argparse

RATES_TAX_YEAR = "2024/25"

PERSONAL_ALLOWANCE = 12570
BASIC_RATE_UPPER = 50270
HIGHER_RATE_UPPER = 125140
BASIC_RATE = 0.20
HIGHER_RATE = 0.40
ADDITIONAL_RATE = 0.45

NI_PRIMARY_THRESHOLD = 12570
NI_UPPER_EARNINGS_LIMIT = 50270
NI_MAIN_RATE = 0.08
NI_UPPER_RATE = 0.02

# Employer Class 1 NI rate, used only for the optional --ni-uplift-pct
# calculation: it is not charged to you. It is what the employer saves on your
# sacrificed pension amount, some or all of which a generous scheme may put
# into your pension as an "NI uplift".
EMPLOYER_NI_RATE = 0.138


def personal_allowance(adjusted_net_income: float) -> float:
    if adjusted_net_income <= 100000:
        return PERSONAL_ALLOWANCE
    reduction = (adjusted_net_income - 100000) / 2
    return max(0.0, PERSONAL_ALLOWANCE - reduction)


def income_tax(taxable_pay: float) -> float:
    pa = personal_allowance(taxable_pay)
    if taxable_pay <= pa:
        return 0.0
    remaining = taxable_pay - pa
    tax = 0.0

    basic_band = BASIC_RATE_UPPER - PERSONAL_ALLOWANCE
    higher_band = HIGHER_RATE_UPPER - BASIC_RATE_UPPER

    band = min(remaining, basic_band)
    tax += band * BASIC_RATE
    remaining -= band

    if remaining > 0:
        band = min(remaining, higher_band)
        tax += band * HIGHER_RATE
        remaining -= band

    if remaining > 0:
        tax += remaining * ADDITIONAL_RATE

    return tax


def employee_ni(ni_able_pay: float) -> float:
    if ni_able_pay <= NI_PRIMARY_THRESHOLD:
        return 0.0
    band = min(ni_able_pay, NI_UPPER_EARNINGS_LIMIT) - NI_PRIMARY_THRESHOLD
    ni = band * NI_MAIN_RATE
    if ni_able_pay > NI_UPPER_EARNINGS_LIMIT:
        ni += (ni_able_pay - NI_UPPER_EARNINGS_LIMIT) * NI_UPPER_RATE
    return ni


def main():
    parser = argparse.ArgumentParser(
        description="Estimate UK net monthly take-home for a job lead's salary."
    )
    parser.add_argument("--salary", type=float, required=True, help="Gross annual salary")
    parser.add_argument(
        "--employee-pension-pct", type=float, default=0.0,
        help="Employee pension contribution %% (salary sacrifice / net pay arrangement)",
    )
    parser.add_argument(
        "--employer-pension-pct", type=float, default=0.0,
        help="Employer pension contribution %% (informational, doesn't reduce your pay)",
    )
    parser.add_argument(
        "--ni-uplift-pct", type=float, default=0.0,
        help=(
            "%% of the employer's NI saving (on your sacrificed pension amount) "
            "reinvested into your pension as an extra 'NI uplift'. Only enable "
            "this once you've confirmed a specific role's scheme does it; "
            "default 0 assumes it doesn't."
        ),
    )
    args = parser.parse_args()

    salary = args.salary
    employee_pension_annual = salary * (args.employee_pension_pct / 100)
    employer_pension_annual = salary * (args.employer_pension_pct / 100)
    ni_uplift_annual = employee_pension_annual * EMPLOYER_NI_RATE * (args.ni_uplift_pct / 100)
    taxable_pay = salary - employee_pension_annual

    tax = income_tax(taxable_pay)
    ni = employee_ni(taxable_pay)
    net_annual = taxable_pay - tax - ni
    net_monthly = net_annual / 12

    total_pension_annual = employee_pension_annual + employer_pension_annual + ni_uplift_annual
    total_pension_monthly = total_pension_annual / 12

    print(f"Rates: England, {RATES_TAX_YEAR} (check they are current)")
    print(f"Gross annual salary:         £{salary:,.2f}")
    print(
        f"Employee pension ({args.employee_pension_pct:.1f}%):    "
        f"£{employee_pension_annual:,.2f}/yr (£{employee_pension_annual / 12:,.2f}/mo)"
    )
    print(
        f"Employer pension ({args.employer_pension_pct:.1f}%):    "
        f"£{employer_pension_annual:,.2f}/yr (£{employer_pension_annual / 12:,.2f}/mo)"
    )
    if args.ni_uplift_pct > 0:
        print(
            f"NI uplift ({args.ni_uplift_pct:.0f}% of employer NI saving): "
            f"£{ni_uplift_annual:,.2f}/yr (£{ni_uplift_annual / 12:,.2f}/mo)"
        )
    print(f"Taxable/NI-able pay:          £{taxable_pay:,.2f}")
    print(f"Income tax:                   £{tax:,.2f}/yr (£{tax / 12:,.2f}/mo)")
    print(f"Employee NI:                  £{ni:,.2f}/yr (£{ni / 12:,.2f}/mo)")
    print("---")
    print(f"Net monthly take-home:       £{net_monthly:,.2f}")
    print(f"Total pension (all sources): £{total_pension_monthly:,.2f}/mo")
    print(f"Net + pension combined:     £{net_monthly + total_pension_monthly:,.2f}/mo")


if __name__ == "__main__":
    main()
