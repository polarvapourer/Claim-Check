# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Step D: make a spreadsheet for you to mark each claim true or false.
# Run: python make_labels.py
# Then open data/labels.csv, fill the "truth" column with true or false, and save.

import csv
import json
from pathlib import Path

from paths import APP_DIR

DATA = APP_DIR / "data"
TARGET = DATA / "labels.csv"


def main():
    # Never overwrite a file you may have spent an hour filling in.
    if TARGET.exists():
        raise SystemExit(f"{TARGET} already exists. Rename or delete it first if you want a fresh one.")
    claims = json.loads((DATA / "claims.json").read_text(encoding="utf-8"))
    with open(TARGET, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["claim_id", "claim", "truth"])
        for row in claims:
            writer.writerow([row["claim_id"], row["claim"], ""])
    print(f"Wrote {len(claims)} rows to {TARGET}. Fill the truth column with true or false.")


if __name__ == "__main__":
    main()
