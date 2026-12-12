# Sales Commission Calculator in Python: Tiers, Caps and Excel Payout Report

▶ **Video:** https://www.youtube.com/watch?v=1z46LshJsKY (published 2027-03-03)

Commission spreadsheets break in quiet ways: a tier formula that pays the new rate on every dollar, a refund nobody netted out, a cap that lives in someone's head. In this video we build a small Python calculator with pandas that nets refunds, applies marginal tiers against each rep's quota, enforces a payout cap and writes an Excel payout report. We also test it against hand-calculated cases and show the cliff bug that naive tier logic creates. The data is synthetic (fixed seed) and every number on screen comes from the real run. The plan itself (rates, bands, cap) is an example, not advice for your compensation plan.

## Run it

```bash
pip install -r ../requirements.txt
cd sales-commission-calculator-with-tiers-and
python make_data.py
head -n 6 data/deals.csv
python cliff_check.py
python commission.py
python export_visuals.py
```

Python 3.10+, pandas and openpyxl (pip install pandas openpyxl). Plan values are illustrative.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [pandas.DataFrame.merge](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html)
- [pandas.Series.clip](https://pandas.pydata.org/docs/reference/api/pandas.Series.clip.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [Python decimal module (for exact money arithmetic)](https://docs.python.org/3/library/decimal.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
