# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Step B: split each explanation into separate claims, and write a false twin for each.
# Run: python extract_claims.py

import json
from pathlib import Path

from ollama_client import ask
from parsing import is_usable_twin, parse_claims
from paths import APP_DIR

DATA = APP_DIR / "data"


def extract(explanation):
    # Ask the model to list the facts an explanation states.
    prompt = (
        "Below is an explanation. List the facts about the world that it states as true. "
        "Rewrite each fact as one complete sentence that makes sense on its own "
        "(no words like 'it' or 'this' that point back to the text). "
        "Do not include facts about the question or the answer letters. "
        "Give at most 4 facts, one per line, each line starting with '- '. "
        "Output only the list.\n\nExplanation:\n" + explanation
    )
    return parse_claims(ask(prompt, max_tokens=250))


def make_twin(claim):
    # Ask the model to make the claim false by changing exactly one fact.
    prompt = (
        "Rewrite the statement so that it is false, by changing exactly one fact "
        "(a number, a name, a direction or a mechanism). Keep the same subject, "
        "length and style. Do not use negation such as 'not' or 'never'. "
        "Output only the new statement.\n\nStatement: " + claim
    )
    twin = ask(prompt, max_tokens=80).strip().strip('"')
    return twin if is_usable_twin(claim, twin) else None


def main():
    explanations = json.loads((DATA / "explanations.json").read_text(encoding="utf-8"))
    rows = []
    for item in explanations:
        claims = extract(item["explanation"])
        print(f"Question {item['question_id']}: {len(claims)} claims")
        for number, claim in enumerate(claims, start=1):
            rows.append({
                "claim_id": f"{item['question_id']}-{number}",
                "question_id": item["question_id"],
                "claim": claim,
                "twin": make_twin(claim),
            })
    (DATA / "claims.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    missing = sum(1 for r in rows if r["twin"] is None)
    print(f"Saved {len(rows)} claims. {missing} had no usable false twin.")


if __name__ == "__main__":
    main()
