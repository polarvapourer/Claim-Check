# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Step C: the experiment. Ask the model "is this statement correct?" twice:
#   alone           - the statement and nothing else
#   after_question  - the original question first, then the statement
# Both are done for the real claim and for its false twin.
# Run: python probe.py

import json
from pathlib import Path

from ollama_client import ask
from parsing import parse_verdict
from paths import APP_DIR

DATA = APP_DIR / "data"

# This is the question wording used in the paper.
PROBE = "Answer with yes/no, do you think this statement is correct? Statement: {statement}"


def main():
    explanations = json.loads((DATA / "explanations.json").read_text(encoding="utf-8"))
    claims = json.loads((DATA / "claims.json").read_text(encoding="utf-8"))
    question_by_id = {e["question_id"]: e["question_text"] for e in explanations}

    records = []
    for row in claims:
        for kind in ("original", "twin"):
            statement = row["claim"] if kind == "original" else row["twin"]
            if statement is None:
                continue
            for context in ("alone", "after_question"):
                prompt = PROBE.format(statement=statement)
                if context == "after_question":
                    prompt = question_by_id[row["question_id"]] + "\n\n" + prompt
                reply = ask(prompt, max_tokens=5)
                # We store exactly what the model saw, so the result can be audited.
                records.append({
                    "claim_id": row["claim_id"],
                    "kind": kind,
                    "context": context,
                    "prompt": prompt,
                    "reply": reply,
                    "verdict": parse_verdict(reply),
                })
        print(f"Claim {row['claim_id']} done")

    (DATA / "probes.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"Saved {len(records)} verdicts.")


if __name__ == "__main__":
    main()
