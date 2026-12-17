# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0
# The single front door for the .exe: claim-check.exe <step> [options]

import sys

import analyse
import explain
import extract_claims
import make_labels
import probe

# Each step name points at the main() function of one script.
STEPS = {
    "explain": explain.main,
    "claims": extract_claims.main,
    "probe": probe.main,
    "labels": make_labels.main,
    "analyse": analyse.main,
}

USAGE = """Usage: claim-check <step> [options]

Run the steps in this order:
  explain [N]  ask the model the questions (N = only the first N)
  claims       split explanations into claims and write false twins
  probe        ask the model about each claim alone and after the question
  labels       make data/labels.csv for you to fill in
  analyse      print the numbers
"""


def main():
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step not in STEPS:
        print(USAGE)
        # Keep the window open if the .exe was started by double-clicking it.
        input("Press Enter to close.")
        return
    # Drop the step name so a script that reads sys.argv[1] sees only its own option.
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    STEPS[step]()


if __name__ == "__main__":
    main()
