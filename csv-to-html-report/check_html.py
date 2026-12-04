"""Checks the report is safe to email: self-contained, no external files, small."""
import re
from pathlib import Path
html = Path("report_week47.html").read_text()
external = re.findall(r'(?:src|href)=["\']https?://', html)
print(f"Size: {len(html.encode()) / 1024:.1f} KB")
print(f"External images/links: {len(external)}")
print(f"<style> blocks: {html.count('<style')} (inline styles only)")
print(f"Tables: {html.count('<table')} · rows: {html.count('<tr') - 1}")
