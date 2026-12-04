import pandas as pd
import testsite

url = testsite.start()
try:
    tables = pd.read_html(url)
except Exception as e:
    print(f"{type(e).__name__}: {e}")
