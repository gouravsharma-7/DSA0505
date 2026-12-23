# DSA0505 Task 4 | Gourav Sharma | 192424388
# Standardise mixed-format dates with pandas and time it
import time
import pandas as pd

FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d %b %Y", "%Y/%m/%d"]

def run():
    df = pd.read_csv("dates.csv", dtype=str, keep_default_na=False)
    result = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    for f in FORMATS:
        result = result.fillna(pd.to_datetime(df["raw_date"], format=f, errors="coerce"))
    df["iso_date"] = result.dt.strftime("%Y-%m-%d").fillna("")
    df.to_csv("clean_python.csv", index=False)
    return df

times = []
for _ in range(5):
    start = time.perf_counter()
    df = run()
    times.append((time.perf_counter() - start) * 1000)

bad = df[df["iso_date"] == ""]
print("Total:", len(df), "Parsed:", len(df) - len(bad), "Unparseable:", len(bad))
print("Runs (ms):", [round(t, 2) for t in times])
print("Average (ms):", round(sum(times) / 5, 2))
print("Unparseable values:", list(bad["raw_date"]))
