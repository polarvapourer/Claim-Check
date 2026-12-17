# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Step A: ask the model each question and keep its explanation.
# Run: python explain.py          (all 20 questions)
#      python explain.py 3        (only the first 3, good for a quick test)

import json
import sys
from pathlib import Path
from paths import APP_DIR

from ollama_client import MODEL, ask
from parsing import format_question, parse_answer_letter

HERE = APP_DIR
DATA = HERE / "data"


def main():
    # Optional number on the command line limits how many questions we run.
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    questions = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))[:limit]
    DATA.mkdir(exist_ok=True)

    results = []
    for item in questions:
        question_text = format_question(item)
        # Ask for the answer first, then a short explanation. Short keeps the
        # run fast on a CPU and gives us fewer claims to check by hand later.
        prompt = (f"{question_text}\n\nPick the best option. Start your reply with "
                  "'Answer: ' and the letter, then explain your reasoning in "
                  "3 or 4 short sentences.")
        print(f"\n--- Question {item['id']} ({MODEL}) ---")
        reply = ask(prompt, max_tokens=250, show=True)
        results.append({
            "question_id": item["id"],
            "question_text": question_text,
            "correct": item["correct"],
            "model_letter": parse_answer_letter(reply),
            "explanation": reply,
        })

    (DATA / "explanations.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    right = sum(1 for r in results if r["model_letter"] == r["correct"])
    print(f"\nSaved {len(results)} explanations. Model chose the correct option {right} times.")


if __name__ == "__main__":
    main()
