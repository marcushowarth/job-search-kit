# Checklist: new lead, compensation check

Run this as soon as a lead states a rate or salary, before assessing fit against the floor.

**Baseline for comparison:** the salary, pension split and net take-home in `Jobs/candidate.md`.

- [ ] **Salaried or permanent role:** run `python3 scripts/job-net-income-calc.py --salary <N> --employee-pension-pct <N> --employer-pension-pct <N>` (your own pension percentages, or the role's stated scheme if different) and compare net monthly pay with the baseline.
- [ ] **Contract or day-rate role:** do not multiply the day rate by working days: that overstates it by around ten percent. Use a real IR35 calculator (Ltd company, daily, outside or inside IR35 as it applies) for the permanent-equivalent figure.
- [ ] **Commute cost,** if the role is outside your town or needs a car: add fuel, parking and any car costs before comparing net figures. Neither tool models it.
- [ ] Compare the resulting net monthly (or permanent-equivalent salary) with the floor in `Jobs/candidate.md`, and update `Jobs/tracker.md` with the figure.
