# Reconcile a Bank Statement Against Your Ledger with Python (pandas) — Find Every Difference

▶ **Video:** https://www.youtube.com/watch?v=7L5OxUVfyo4 (published 2026-12-25)

Every month someone sits with the bank statement on one side and the books on the other, ticking lines off. In this video we let Python do the ticking: read both files, convert every amount to whole cents, match transactions by amount within a three-day date window, and list only what does not match. Then we prove the reconciliation with a simple equation and let the script point out a likely typo (1,245.00 vs 1,254.00, a difference divisible by 9). We also hit a real gotcha on camera: pandas reading the bank's amounts as text, so sum() glues the strings together instead of adding them. All companies and transactions in the demo are fictional; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd reconcile-bank-statement
python make_data.py
python peek.py
python gotcha.py
python reconcile.py
python prove.py
python suggest.py
```

Requires pandas (pip install pandas). Adjust the date window and column names to match your own bank export.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.to_datetime (format='mixed')](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [Python docs: Floating-point arithmetic, issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [pandas.DataFrame.iterrows](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iterrows.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
