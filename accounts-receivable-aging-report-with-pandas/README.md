# Accounts Receivable Aging Report (30/60/90 Days) with Python and pandas

▶ **Video:** https://www.youtube.com/watch?v=f7ay9_kLvzQ (published 2027-02-08)

Every month-end, someone has to work out which customers are late and by how much. In this video we build an accounts receivable aging report in Python: load an invoice export, calculate open balances, sort every invoice into Current, 1-30, 31-60, 61-90 and 90+ day buckets with pandas, and write a formatted Excel workbook with a customer-by-bucket table. The invoice data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd accounts-receivable-aging-report-with-pandas
python make_data.py
head -n 5 invoices.csv
python task.py
python export_visuals.py
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.cut documentation](https://pandas.pydata.org/docs/reference/api/pandas.cut.html)
- [pandas.DataFrame.pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot_table.html)
- [pandas.read_csv documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
