# Add Dropdown Lists (Data Validation) to Excel Files with Python and openpyxl

▶ **Video:** https://www.youtube.com/watch?v=AJEOKTQCOLM (published 2026-12-26)

A shared Excel tracker fills up with typos: in progress, In-progress, WIP, Done with a trailing space. In this video we use openpyxl data validation to add dropdown lists to a template, plus a date rule and a number rule, then write a second script that audits the existing rows and highlights every value that is not on the list. We also cover the real limits: validation does not check old data, pasting can bypass it, and typed lists are capped at 255 characters. The sample data is synthetic and generated with a fixed seed, and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd add-dropdown-lists-to-excel-files
python make_data.py
python build_template.py
python audit.py
python export_visuals.py
head -n 6 issues.csv
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). pandas is only used to generate the sample file.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [openpyxl: Validating cells](https://openpyxl.readthedocs.io/en/stable/validation.html)
- [openpyxl API: DataValidation](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.worksheet.datavalidation.html)
- [openpyxl: Simple usage (loading and saving existing workbooks)](https://openpyxl.readthedocs.io/en/stable/usage.html)
- [Microsoft: Apply data validation to cells](https://support.microsoft.com/en-us/office/apply-data-validation-to-cells-29fecbcc-d1b9-42c1-9d76-eff3ce5f7249)
- [Microsoft: Create a drop-down list](https://support.microsoft.com/en-us/office/create-a-drop-down-list-7693307a-59ef-400a-b769-c5402dce407b)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
