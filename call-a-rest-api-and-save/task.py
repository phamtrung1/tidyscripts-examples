import json
import time
import urllib.error
import urllib.request

import pandas as pd

from fake_api import TOKEN, start_server


def get_json(url, token, retries=5):
    req = urllib.request.Request(url,
                                 headers={"Authorization": f"Bearer {token}"})
    for _ in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code != 429:
                raise
            wait = int(err.headers.get("Retry-After", 1))
            print(f"  429 rate limited: waiting {wait}s, then retrying")
            time.sleep(wait)
    raise RuntimeError("still rate limited after retries")


def fetch_all(base, token):
    rows, page = [], 1
    while page:
        body = get_json(f"{base}/tickets?page={page}&per_page=25", token)
        rows += body["data"]
        print(f"page {page}: {len(body['data'])} records, {len(rows)} so far")
        page = body["next_page"]
    return rows


if __name__ == "__main__":
    server, base = start_server()
    rows = fetch_all(base, TOKEN)
    print(f"Fetched {len(rows)} records in {server.count} HTTP requests")
    ids = {r["id"] for r in rows}
    print(f"Unique ids: {len(ids)}")

    df = pd.json_normalize(rows, sep="_")
    df["tags"] = df["tags"].str.join(", ")
    df["created_at"] = pd.to_datetime(df["created_at"])
    print(f"Flattened columns: {', '.join(df.columns)}")

    by_status = df.pivot_table(index="priority", columns="status",
                               values="id", aggfunc="count", fill_value=0)
    by_plan = (df.groupby("customer_plan")["hours_to_resolve"]
               .agg(tickets="size", avg_hours="mean").round(1))
    with pd.ExcelWriter("tickets.xlsx", engine="openpyxl") as xl:
        df.to_excel(xl, sheet_name="Tickets", index=False)
        by_status.to_excel(xl, sheet_name="Priority x status")
        by_plan.to_excel(xl, sheet_name="By plan")
        for ws in xl.book.worksheets:
            ws.freeze_panes = "B2"
            for col in ws.columns:
                ws.column_dimensions[col[0].column_letter].width = 18
    print(by_status.to_string())
    print(by_plan.to_string())
    print("Saved tickets.xlsx")
    server.shutdown()
