# Tidy Scripts: Python automation for real office work

Runnable code for every video on the [Tidy Scripts YouTube channel](https://www.youtube.com/@tidyscripts).
Each folder is a small, self-contained project. It generates its own sample data, does one real office task (Excel, CSV, PDF, files and folders, reports), and prints the same results you see in the video.

**[Subscribe on YouTube](https://www.youtube.com/@tidyscripts)** for new tutorials every Monday, Wednesday and Friday.

## Quick start

```bash
git clone https://github.com/phamtrung1/tidyscripts-examples.git
cd tidyscripts-examples
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Then open any folder and follow its README.

## Videos and code

| Date | Video | Code |
|---|---|---|
| 2026-11-24 | [Combine 12 Messy CSV Files into One Excel Report with Python (pandas)](https://www.youtube.com/watch?v=XWUHNCUTQ94) | [`csv-to-excel-report/`](csv-to-excel-report/) |
| 2026-11-27 | [Organize a Messy Downloads Folder Automatically with Python (pathlib, with Undo)](https://www.youtube.com/watch?v=TGNssYDxQkk) | [`organize-downloads/`](organize-downloads/) |
| 2026-12-01 | [Merge, Split and Extract Text from PDFs with Python (pypdf) — Invoices to CSV](https://www.youtube.com/watch?v=T-rEExsX9k4) | [`pdf-merge-split-extract/`](pdf-merge-split-extract/) |
| 2026-12-04 | [Split One Big Excel File into a File per Customer with Python (pandas + openpyxl)](https://www.youtube.com/watch?v=46CuLfMa8es) | [`split-excel-by-customer/`](split-excel-by-customer/) |
| 2026-12-08 | [Back Up Important Folders Automatically with Python: Snapshots, Verify and Restore](https://www.youtube.com/watch?v=Ec64lLlOTS8) | [`backup-folders/`](backup-folders/) |
| 2026-12-11 | [Compare Two Excel Files and Highlight Every Change with Python (pandas + openpyxl)](https://www.youtube.com/watch?v=5WuTjZJFP-M) | [`compare-excel-files/`](compare-excel-files/) |
| 2026-12-14 | Find Duplicate Files on Your Computer with Python (Safely — Nothing Gets Deleted) *(premieres 2026-12-14)* | [`find-duplicate-files/`](find-duplicate-files/) |
| 2026-12-16 | VLOOKUP vs pandas merge: Join Spreadsheets Without Silent Errors (Python) *(premieres 2026-12-16)* | [`vlookup-vs-merge/`](vlookup-vs-merge/) |
| 2026-12-18 | Turn a CSV into a Clean HTML Report You Can Email (Python, No Extra Libraries) *(premieres 2026-12-18)* | [`csv-to-html-report/`](csv-to-html-report/) |
| 2026-12-21 | Automate Excel Formatting with Python (openpyxl): Number Formats, Widths, Conditional Colours *(premieres 2026-12-21)* | [`excel-formatting/`](excel-formatting/) |
| 2026-12-23 | Clean Messy Names, Phone Numbers and Emails with Python (pandas) — and Know What to Flag *(premieres 2026-12-23)* | [`clean-customer-data/`](clean-customer-data/) |
| 2026-12-25 | Reconcile a Bank Statement Against Your Ledger with Python (pandas) — Find Every Difference *(premieres 2026-12-25)* | [`reconcile-bank-statement/`](reconcile-bank-statement/) |
| 2026-12-28 | Check Hundreds of Links for Broken URLs Automatically with Python (requests) *(premieres 2026-12-28)* | [`check-broken-links/`](check-broken-links/) |
| 2026-12-30 | Timesheets to Payroll with Python (pandas): Hours, Night Shifts and Weekly Overtime *(premieres 2026-12-30)* | [`timesheets-to-payroll/`](timesheets-to-payroll/) |
| 2027-01-01 | Bulk Rename Files with Python: Dates, Numbering, Dry Run and Undo (pathlib) *(premieres 2027-01-01)* | [`bulk-rename-files/`](bulk-rename-files/) |
| 2027-01-04 | Schedule Python Scripts on Windows and Mac: Task Scheduler, cron and launchd *(premieres 2027-01-04)* | [`schedule-python-scripts-on-windows-and/`](schedule-python-scripts-on-windows-and/) |
| 2027-01-06 | Generate a Weekly PDF Report with Charts in Python (pandas + fpdf2) *(premieres 2027-01-06)* | [`generate-a-weekly-pdf-report-with/`](generate-a-weekly-pdf-report-with/) |
| 2027-01-08 | Fill PDF Forms Automatically from a Spreadsheet with Python (pypdf) *(premieres 2027-01-08)* | [`fill-pdf-forms-automatically-from-a/`](fill-pdf-forms-automatically-from-a/) |
| 2027-01-11 | Generate 50 Word Documents from a Template with Python (No Word Needed) *(premieres 2027-01-11)* | [`generate-50-word-documents-from-a/`](generate-50-word-documents-from-a/) |
| 2027-01-13 | Batch Resize Images in Python: Resize, Rename and Compress 240 Photos (Pillow) *(premieres 2027-01-13)* | [`convert-hundreds-of-images-in-one/`](convert-hundreds-of-images-in-one/) |
| 2027-01-15 | Inventory Low-Stock Alerts from a Spreadsheet with Python (pandas + openpyxl) *(premieres 2027-01-15)* | [`inventory-low-stock-alerts-from-a/`](inventory-low-stock-alerts-from-a/) |
| 2027-01-18 | Find Errors in Excel with Python: Outliers, Duplicates and Broken Totals (pandas) *(premieres 2027-01-18)* | [`detect-outliers-and-errors-in-spreadsheets/`](detect-outliers-and-errors-in-spreadsheets/) |
| 2027-01-20 | Python Automation Setup for Beginners: Virtual Environments, Project Folders and Logging *(premieres 2027-01-20)* | [`your-first-automation-toolkit-virtual-environments/`](your-first-automation-toolkit-virtual-environments/) |
| 2027-01-22 | Download Email Attachments with Python: Sort Invoices from Your Inbox Automatically (IMAP) *(premieres 2027-01-22)* | [`read-and-sort-your-inbox-attachments/`](read-and-sort-your-inbox-attachments/) |
| 2027-01-25 | Categorize Expenses with Python: Turn Bank CSV Exports into a Spending Report *(premieres 2027-01-25)* | [`track-expenses-categorize-bank-csv-exports/`](track-expenses-categorize-bank-csv-exports/) |
| 2027-01-27 | Download a Table from a Website into Excel with Python (pandas.read_html): Every Page *(premieres 2027-01-27)* | [`web-table-to-excel/`](web-table-to-excel/) |
| 2027-01-29 | Build an Excel Dashboard with Python: Pivot Tables, Charts and KPIs (pandas + openpyxl) *(premieres 2027-01-29)* | [`excel-dashboard/`](excel-dashboard/) |
| 2027-02-01 | Turn 100 Invoice PDFs into One Spreadsheet with Python (pypdf + regex) — and Catch the Errors *(premieres 2027-02-01)* | [`invoice-pdfs-to-spreadsheet/`](invoice-pdfs-to-spreadsheet/) |
| 2027-02-03 | Fix Dates Excel Got Wrong: Mixed Formats, Serial Numbers and Text Dates *(premieres 2027-02-03)* | [`fix-dates-excel-got-wrong-mixed/`](fix-dates-excel-got-wrong-mixed/) |
| 2027-02-05 | Validate Excel Data with Python Before You Import It (pandas) *(premieres 2027-02-05)* | [`validate-a-spreadsheet-before-import-required/`](validate-a-spreadsheet-before-import-required/) |
| 2027-02-08 | Accounts Receivable Aging Report (30/60/90 Days) with Python and pandas *(premieres 2027-02-08)* | [`accounts-receivable-aging-report-with-pandas/`](accounts-receivable-aging-report-with-pandas/) |
| 2027-02-10 | Unpivot a Wide Spreadsheet into a Tidy Table with pandas melt *(premieres 2027-02-10)* | [`unpivot-a-wide-spreadsheet-into-a/`](unpivot-a-wide-spreadsheet-into-a/) |
| 2027-02-12 | Archive Old Files into Monthly Zip Files with Python (zipfile, Safe and Verified) *(premieres 2027-02-12)* | [`archive-old-files-into-monthly-zip/`](archive-old-files-into-monthly-zip/) |
| 2027-02-15 | JSON to Excel in Python: Flatten Nested Exports with pandas json_normalize *(premieres 2027-02-15)* | [`flatten-messy-json-exports-into-a/`](flatten-messy-json-exports-into-a/) |
| 2027-02-17 | Combine Every Sheet from 30 Excel Workbooks into One Table with Python *(premieres 2027-02-17)* | [`combine-every-sheet-from-30-excel/`](combine-every-sheet-from-30-excel/) |
| 2027-02-19 | Find and Replace Text Across 100 Word Documents with Python (Safely, No Extra Libraries) *(premieres 2027-02-19)* | [`find-and-replace-text-across-100/`](find-and-replace-text-across-100/) |
| 2027-02-22 | Compare Two Folders in Python and Copy Only What Changed (Safe Sync, Dry Run) *(premieres 2027-02-22)* | [`compare-two-folders-and-copy-only/`](compare-two-folders-and-copy-only/) |
| 2027-02-24 | Add Watermarks, Page Numbers and Stamps to PDFs with Python (pypdf + fpdf2) *(premieres 2027-02-24)* | [`add-watermarks-page-numbers-and-stamps/`](add-watermarks-page-numbers-and-stamps/) |
| 2027-02-26 | Watch a Folder in Python and Process New Files Automatically (No Extra Libraries) *(premieres 2027-02-26)* | [`watch-a-folder-and-process-new/`](watch-a-folder-and-process-new/) |
| 2027-03-01 | Generate QR Code Labels for Assets and Inventory from a Spreadsheet with Python *(premieres 2027-03-01)* | [`generate-qr-code-labels-for-assets/`](generate-qr-code-labels-for-assets/) |
| 2027-03-03 | Sales Commission Calculator in Python: Tiers, Caps and Excel Payout Report *(premieres 2027-03-03)* | [`sales-commission-calculator-with-tiers-and/`](sales-commission-calculator-with-tiers-and/) |

## License

MIT. Use the code at work, change it, share it. A link back to the channel is appreciated.

[Privacy policy](privacy.md) for the channel's upload tool.
