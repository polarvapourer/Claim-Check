# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Step E: turn the verdicts into a few numbers.
# Run: python analyse.py

import csv
import json
from pathlib import Path

from paths import APP_DIR

DATA = APP_DIR / "data"


def percent(part, whole):
    return f"{100 * part / whole:.0f}% ({part}/{whole})" if whole else "n/a (0 cases)"


def main():
    probes = json.loads((DATA / "probes.json").read_text(encoding="utf-8"))
    # Look up any verdict by (claim, original-or-twin, context).
    verdict = {(p["claim_id"], p["kind"], p["context"]): p["verdict"] for p in probes}

    # Your own true/false labels. Rows left blank are ignored.
    truth = {}
    labels_file = DATA / "labels.csv"
    if labels_file.exists():
        with open(labels_file, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                value = row["truth"].strip().lower()
                if value in ("true", "false"):
                    truth[row["claim_id"]] = value

    print("Share of statements the model rejected (answered 'no'):")
    for kind in ("original", "twin"):
        for context in ("alone", "after_question"):
            answers = [v for (c, k, x), v in verdict.items() if k == kind and x == context and v != "unclear"]
            print(f"  {kind:8} {context:15} {percent(answers.count('no'), len(answers))}")

    # Claims the model rejected when it saw them alone.
    rejected = [c for (c, k, x), v in verdict.items() if k == "original" and x == "alone" and v == "no"]
    restored = [c for c in rejected if verdict.get((c, "original", "after_question")) == "yes"]
    print("\nOf the claims rejected when shown alone,")
    print(f"  accepted again after the question: {percent(len(restored), len(rejected))}")

    if truth:
        rejected_true = [c for c in rejected if truth.get(c) == "true"]
        restored_true = [c for c in restored if truth.get(c) == "true"]
        print("\nUsing your labels:")
        print(f"  rejected claims that you marked true: {percent(len(rejected_true), len(rejected))}")
        print(f"  of those, accepted after the question: {percent(len(restored_true), len(rejected_true))}")
    else:
        print("\nNo labels found yet. Run make_labels.py and fill in data/labels.csv.")

    print("\nA rejection shows disagreement. It does not show which side is right.")


if __name__ == "__main__":
    main()
