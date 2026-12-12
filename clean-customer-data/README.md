# Clean Messy Names, Phone Numbers and Emails with Python (pandas) — and Know What to Flag

▶ **Video:** https://www.youtube.com/watch?v=wr0XFcxMk3Y (published 2026-12-23)

A customer list merged from three sources has names in every case and order, phone numbers in six formats, emails with stray spaces and capitals, a test record, and duplicates. In this video we clean it with pandas: normalise names without destroying names like McAllister or Van der Berg, convert phones to one format, standardise and validate emails, remove duplicates, and send anything uncertain to a review file instead of guessing. We also hit two real gotchas on camera: pandas silently reading the text 'n/a' as missing, and a name rule that broke 'Van der Berg'. All people in the demo are fictional; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd clean-customer-data
python make_list.py
python peek.py
python na_gotcha.py
python clean.py
```

Requires pandas (pip install pandas). Phone handling assumes 10-digit North American numbers; adapt clean_phone() for other countries.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_csv (na_values, keep_default_na)](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.Series.map](https://pandas.pydata.org/docs/reference/api/pandas.Series.map.html)
- [pandas string methods (str.strip, str.lower, str.match)](https://pandas.pydata.org/docs/user_guide/text.html)
- [Python re module](https://docs.python.org/3/library/re.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.
