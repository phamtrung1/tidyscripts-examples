# Tidy Scripts: Python automation for real office work

Runnable code for every video on the [Tidy Scripts YouTube channel](https://www.youtube.com/@tidyscripts).
Each folder is a small, self-contained project. It generates its own sample data, does one real office task (Excel, CSV, PDF, files and folders, reports), and prints the same results you see in the video.

**[Subscribe on YouTube](https://www.youtube.com/@tidyscripts)** for new tutorials every day.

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
| 2026-12-13 | [Sort Photos into Folders by Date Taken (EXIF) with Python, with Undo](https://www.youtube.com/watch?v=YPhIt9_rHdo) | [`sort-photos-into-folders-by-date/`](sort-photos-into-folders-by-date/) |
| 2026-12-13 | [Find Duplicate Files on Your Computer with Python (Safely — Nothing Gets Deleted)](https://www.youtube.com/watch?v=-sDUSu9KdQE) | [`find-duplicate-files/`](find-duplicate-files/) |
| 2026-12-13 | [VLOOKUP vs pandas merge: Join Spreadsheets Without Silent Errors (Python)](https://www.youtube.com/watch?v=HZtovgGmq1M) | [`vlookup-vs-merge/`](vlookup-vs-merge/) |
| 2026-12-14 | [Turn a CSV into a Clean HTML Report You Can Email (Python, No Extra Libraries)](https://www.youtube.com/watch?v=t4Kb9k6EnkI) | [`csv-to-html-report/`](csv-to-html-report/) |
| 2026-12-14 | [Automate Excel Formatting with Python (openpyxl): Number Formats, Widths, Conditional Colours](https://www.youtube.com/watch?v=ihLAAM-tgts) | [`excel-formatting/`](excel-formatting/) |
| 2026-12-14 | [Clean Messy Names, Phone Numbers and Emails with Python (pandas) — and Know What to Flag](https://www.youtube.com/watch?v=wr0XFcxMk3Y) | [`clean-customer-data/`](clean-customer-data/) |
| 2026-12-15 | [Reconcile a Bank Statement Against Your Ledger with Python (pandas) — Find Every Difference](https://www.youtube.com/watch?v=7L5OxUVfyo4) | [`reconcile-bank-statement/`](reconcile-bank-statement/) |
| 2026-12-15 | [Check Hundreds of Links for Broken URLs Automatically with Python (requests)](https://www.youtube.com/watch?v=wzWZ4sbdgG0) | [`check-broken-links/`](check-broken-links/) |
| 2026-12-15 | [Timesheets to Payroll with Python (pandas): Hours, Night Shifts and Weekly Overtime](https://www.youtube.com/watch?v=BCIsmDRyvBA) | [`timesheets-to-payroll/`](timesheets-to-payroll/) |
| 2026-12-16 | [Bulk Rename Files with Python: Dates, Numbering, Dry Run and Undo (pathlib)](https://www.youtube.com/watch?v=I3JaSYOr6NM) | [`bulk-rename-files/`](bulk-rename-files/) |
| 2026-12-16 | [Schedule Python Scripts on Windows and Mac: Task Scheduler, cron and launchd](https://www.youtube.com/watch?v=zqrR8oiQTjg) | [`schedule-python-scripts-on-windows-and/`](schedule-python-scripts-on-windows-and/) |
| 2026-12-16 | [Generate a Weekly PDF Report with Charts in Python (pandas + fpdf2)](https://www.youtube.com/watch?v=SFWBd-D5TQI) | [`generate-a-weekly-pdf-report-with/`](generate-a-weekly-pdf-report-with/) |
| 2026-12-17 | [Fill PDF Forms Automatically from a Spreadsheet with Python (pypdf)](https://www.youtube.com/watch?v=nQQJpqBBxSc) | [`fill-pdf-forms-automatically-from-a/`](fill-pdf-forms-automatically-from-a/) |
| 2026-12-17 | [Generate 50 Word Documents from a Template with Python (No Word Needed)](https://www.youtube.com/watch?v=X_KO7Tf3fYo) | [`generate-50-word-documents-from-a/`](generate-50-word-documents-from-a/) |
| 2026-12-17 | [Batch Resize Images in Python: Resize, Rename and Compress 240 Photos (Pillow)](https://www.youtube.com/watch?v=fJ2v39pKvpE) | [`convert-hundreds-of-images-in-one/`](convert-hundreds-of-images-in-one/) |
| 2026-12-18 | [Inventory Low-Stock Alerts from a Spreadsheet with Python (pandas + openpyxl)](https://www.youtube.com/watch?v=ccPsPjPAPqU) | [`inventory-low-stock-alerts-from-a/`](inventory-low-stock-alerts-from-a/) |
| 2026-12-18 | [Find Errors in Excel with Python: Outliers, Duplicates and Broken Totals (pandas)](https://www.youtube.com/watch?v=m6gBuwJc7GM) | [`detect-outliers-and-errors-in-spreadsheets/`](detect-outliers-and-errors-in-spreadsheets/) |
| 2026-12-18 | [Python Automation Setup for Beginners: Virtual Environments, Project Folders and Logging](https://www.youtube.com/watch?v=bqvZa_k_1z0) | [`your-first-automation-toolkit-virtual-environments/`](your-first-automation-toolkit-virtual-environments/) |
| 2026-12-19 | [Download Email Attachments with Python: Sort Invoices from Your Inbox Automatically (IMAP)](https://www.youtube.com/watch?v=oWKAiGDAuS0) | [`read-and-sort-your-inbox-attachments/`](read-and-sort-your-inbox-attachments/) |
| 2026-12-19 | [Categorize Expenses with Python: Turn Bank CSV Exports into a Spending Report](https://www.youtube.com/watch?v=36wwq96OFuE) | [`track-expenses-categorize-bank-csv-exports/`](track-expenses-categorize-bank-csv-exports/) |
| 2026-12-19 | [Download a Table from a Website into Excel with Python (pandas.read_html): Every Page](https://www.youtube.com/watch?v=1_1RmOguifU) | [`web-table-to-excel/`](web-table-to-excel/) |
| 2026-12-20 | [Build an Excel Dashboard with Python: Pivot Tables, Charts and KPIs (pandas + openpyxl)](https://www.youtube.com/watch?v=Il4vcO7SmME) | [`excel-dashboard/`](excel-dashboard/) |
| 2026-12-20 | [Turn 100 Invoice PDFs into One Spreadsheet with Python (pypdf + regex) — and Catch the Errors](https://www.youtube.com/watch?v=e_1We_0eXIE) | [`invoice-pdfs-to-spreadsheet/`](invoice-pdfs-to-spreadsheet/) |
| 2026-12-20 | [Fix Dates Excel Got Wrong: Mixed Formats, Serial Numbers and Text Dates](https://www.youtube.com/watch?v=V52sAILxDMc) | [`fix-dates-excel-got-wrong-mixed/`](fix-dates-excel-got-wrong-mixed/) |
| 2026-12-21 | [Validate Excel Data with Python Before You Import It (pandas)](https://www.youtube.com/watch?v=SaJ99XZy1sE) | [`validate-a-spreadsheet-before-import-required/`](validate-a-spreadsheet-before-import-required/) |
| 2026-12-21 | [Accounts Receivable Aging Report (30/60/90 Days) with Python and pandas](https://www.youtube.com/watch?v=f7ay9_kLvzQ) | [`accounts-receivable-aging-report-with-pandas/`](accounts-receivable-aging-report-with-pandas/) |
| 2026-12-21 | [Unpivot a Wide Spreadsheet into a Tidy Table with pandas melt](https://www.youtube.com/watch?v=ErpZRnJpfsE) | [`unpivot-a-wide-spreadsheet-into-a/`](unpivot-a-wide-spreadsheet-into-a/) |
| 2026-12-22 | [Archive Old Files into Monthly Zip Files with Python (zipfile, Safe and Verified)](https://www.youtube.com/watch?v=jNF5hTBV9tw) | [`archive-old-files-into-monthly-zip/`](archive-old-files-into-monthly-zip/) |
| 2026-12-22 | [JSON to Excel in Python: Flatten Nested Exports with pandas json_normalize](https://www.youtube.com/watch?v=FXtyxSk_vkU) | [`flatten-messy-json-exports-into-a/`](flatten-messy-json-exports-into-a/) |
| 2026-12-22 | [Combine Every Sheet from 30 Excel Workbooks into One Table with Python](https://www.youtube.com/watch?v=jOxIvSxmSH4) | [`combine-every-sheet-from-30-excel/`](combine-every-sheet-from-30-excel/) |
| 2026-12-23 | [Find and Replace Text Across 100 Word Documents with Python (Safely, No Extra Libraries)](https://www.youtube.com/watch?v=r6dkeZSgtYM) | [`find-and-replace-text-across-100/`](find-and-replace-text-across-100/) |
| 2026-12-23 | [Compare Two Folders in Python and Copy Only What Changed (Safe Sync, Dry Run)](https://www.youtube.com/watch?v=1kgc2nwOqFI) | [`compare-two-folders-and-copy-only/`](compare-two-folders-and-copy-only/) |
| 2026-12-23 | [Add Watermarks, Page Numbers and Stamps to PDFs with Python (pypdf + fpdf2)](https://www.youtube.com/watch?v=zSUgz50hjUw) | [`add-watermarks-page-numbers-and-stamps/`](add-watermarks-page-numbers-and-stamps/) |
| 2026-12-24 | [Watch a Folder in Python and Process New Files Automatically (No Extra Libraries)](https://www.youtube.com/watch?v=mrUi6gq9k6s) | [`watch-a-folder-and-process-new/`](watch-a-folder-and-process-new/) |
| 2026-12-24 | [Generate QR Code Labels for Assets and Inventory from a Spreadsheet with Python](https://www.youtube.com/watch?v=Zbu-3r9eC-0) | [`generate-qr-code-labels-for-assets/`](generate-qr-code-labels-for-assets/) |
| 2026-12-24 | [Sales Commission Calculator in Python: Tiers, Caps and Excel Payout Report](https://www.youtube.com/watch?v=1z46LshJsKY) | [`sales-commission-calculator-with-tiers-and/`](sales-commission-calculator-with-tiers-and/) |
| 2026-12-25 | [Budget vs Actual Variance Report in Python with pandas (Excel Output)](https://www.youtube.com/watch?v=Hj1f0A2OxKo) | [`budget-vs-actual-variance-report-with/`](budget-vs-actual-variance-report-with/) |
| 2026-12-25 | [Password-Protect and Encrypt PDFs in Bulk with Python (pypdf, AES-256)](https://www.youtube.com/watch?v=Q_pErc9L70c) | [`password-protect-and-encrypt-pdfs-in/`](password-protect-and-encrypt-pdfs-in/) |
| 2026-12-25 | [Compare Two Excel Files with Python: Find Added, Removed and Changed Rows](https://www.youtube.com/watch?v=LCJxoisb5MU) | [`detect-changes-between-two-versions-of/`](detect-changes-between-two-versions-of/) |
| 2026-12-26 | [Add Dropdown Lists (Data Validation) to Excel Files with Python and openpyxl](https://www.youtube.com/watch?v=AJEOKTQCOLM) | [`add-dropdown-lists-to-excel-files/`](add-dropdown-lists-to-excel-files/) |
| 2026-12-26 | Split a Full Name Column into First and Last Name Correctly in Python (pandas) *(premieres 2026-12-26)* | [`split-a-full-name-column-into/`](split-a-full-name-column-into/) |
| 2026-12-26 | Currency Conversion in pandas: Convert a Spreadsheet to USD with a Rates Table *(premieres 2026-12-26)* | [`convert-currencies-in-a-spreadsheet-with/`](convert-currencies-in-a-spreadsheet-with/) |
| 2026-12-27 | Pandas: Split Comma Separated Values into Rows (explode a Survey Column) *(premieres 2026-12-27)* | [`explode-a-cell-with-multiple-values/`](explode-a-cell-with-multiple-values/) |
| 2026-12-27 | pypdf Rotate Pages: Rotate, Reorder and Delete PDF Pages in Bulk *(premieres 2026-12-27)* | [`rotate-reorder-and-delete-pdf-pages/`](rotate-reorder-and-delete-pdf-pages/) |
| 2026-12-27 | Generate PDF Invoices from Excel with Python (fpdf2 + pandas) *(premieres 2026-12-27)* | [`create-professional-pdf-invoices-from-excel/`](create-professional-pdf-invoices-from-excel/) |
| 2026-12-28 | Match Payments to Invoices Automatically with Python (Fuzzy Matching) *(premieres 2026-12-28)* | [`match-payments-to-invoices-automatically-with/`](match-payments-to-invoices-automatically-with/) |
| 2026-12-28 | Fill Down Blank Cells in Merged-Cell Excel Reports with Python (pandas ffill) *(premieres 2026-12-28)* | [`fill-down-blank-cells-in-merged/`](fill-down-blank-cells-in-merged/) |
| 2026-12-28 | Delete Old Files with Python: Clean Up Temp and Log Files Safely (Dry Run + Log) *(premieres 2026-12-28)* | [`clean-up-old-temp-and-log/`](clean-up-old-temp-and-log/) |
| 2026-12-29 | Images to PDF with Python: Combine Receipt Photos and Scans into One PDF (Pillow) *(premieres 2026-12-29)* | [`convert-images-to-a-single-pdf/`](convert-images-to-a-single-pdf/) |
| 2026-12-29 | Amortization Schedule in Python: Build a Loan Table and Verify It Against Excel PMT *(premieres 2026-12-29)* | [`loan-amortization-schedule-in-python/`](loan-amortization-schedule-in-python/) |
| 2026-12-29 | API to Excel with Python: Pagination, Rate Limits and Retries (pandas) *(premieres 2026-12-29)* | [`call-a-rest-api-and-save/`](call-a-rest-api-and-save/) |
| 2026-12-30 | Word Tables to Excel with Python: Extract Every Table from a .docx *(premieres 2026-12-30)* | [`read-every-table-from-a-word/`](read-every-table-from-a-word/) |
| 2026-12-30 | Split a Multi-Invoice PDF into Separate Files by Invoice Number with Python (pypdf) *(premieres 2026-12-30)* | [`split-a-multi-invoice-pdf-into/`](split-a-multi-invoice-pdf-into/) |
| 2026-12-30 | Compress Large PDFs with Python Before Emailing Them (pypdf + Pillow) *(premieres 2026-12-30)* | [`compress-large-pdfs-with-python-before/`](compress-large-pdfs-with-python-before/) |
| 2026-12-31 | Python Regex Tutorial for Office Work: Extract IDs, Dates and Amounts *(premieres 2026-12-31)* | [`python-regex-for-office-workers-extract/`](python-regex-for-office-workers-extract/) |
| 2026-12-31 | Generate Payslips with Python: PDF Payslips for Every Employee from One Spreadsheet *(premieres 2026-12-31)* | [`generate-payslips-as-pdfs-for-every/`](generate-payslips-as-pdfs-for-every/) |

## License

MIT. Use the code at work, change it, share it. A link back to the channel is appreciated.

[Privacy policy](privacy.md) for the channel's upload tool.
