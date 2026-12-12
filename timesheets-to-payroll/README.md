# Timesheets to Payroll with Python (pandas): Hours, Night Shifts and Weekly Overtime

▶ **Video:** https://www.youtube.com/watch?v=BCIsmDRyvBA (published 2026-12-30)

A clock-in export for six people over a two-week pay period: times in two different formats, a night shift that ends after midnight, someone who forgot to clock out, and an employee with a 55-hour week followed by a 25-hour week. In this video we turn it into a payroll summary with pandas: parse both time formats, handle shifts past midnight, subtract breaks, group by workweek, split regular and overtime hours, and send incomplete shifts to a review file instead of guessing. We show two real gotchas on camera: a night shift that comes out as minus 16 hours, and overtime that disappears if you count the pay period instead of each week. All people in the demo are fictional; every result on screen is the real output. This is a calculation tutorial, not legal or payroll advice: overtime rules differ by country and state.

## Run it

```bash
pip install -r ../requirements.txt
cd timesheets-to-payroll
python make_timesheets.py
python peek.py
python gotchas.py
python payroll.py
python weekly.py
```

Requires pandas (pip install pandas). The 40-hour weekly overtime rule at 1.5x follows the US federal FLSA default; some states (e.g. California) add daily overtime, and other countries differ. Check your own rules before paying anyone.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [U.S. Department of Labor: Overtime Pay (FLSA)](https://www.dol.gov/agencies/whd/overtime)
- [U.S. DOL Fact Sheet #23: Overtime Pay Requirements of the FLSA](https://www.dol.gov/agencies/whd/fact-sheets/23-flsa-overtime-pay)
- [pandas.to_datetime (format='mixed')](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.Series.dt.to_period](https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.to_period.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
