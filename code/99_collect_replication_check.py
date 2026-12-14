"""
99_collect_replication_check.py — combine every script's paper-vs-ours checks into one table.

What: reads output/tables/repcheck_*.csv (one per script, so we never edit the same file),
      writes output/tables/replication_check.csv and prints a summary by table.
Why:  one honest overview of how well we replicate the paper (for the report and video).
"""
import pandas as pd

from utils import TABLES

files = sorted(TABLES.glob("repcheck_*.csv"))
allchecks = pd.concat([pd.read_csv(f, dtype={"table": str, "column": str}) for f in files], ignore_index=True)
allchecks.to_csv(TABLES / "replication_check.csv", index=False)

summary = (allchecks.groupby("table")["status"].value_counts().unstack(fill_value=0)
           .reindex(columns=["match", "close", "differs"], fill_value=0))
summary["total"] = summary.sum(axis=1)
print("Replication check: paper vs ours, by table")
print(summary.to_string())
print(f"\nTotal: {len(allchecks)} numbers; "
      + ", ".join(f"{k} = {v}" for k, v in allchecks.status.value_counts().items()))
not_match = allchecks[allchecks.status != "match"]
if len(not_match):
    print("\nNot exact matches (each is explained in docs/replication_results.md):")
    print(not_match[["table", "column", "item", "kind", "paper", "ours", "status", "note"]]
          .to_string(index=False))
