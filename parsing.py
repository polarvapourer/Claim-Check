# @Author: Ibrahim Bashir
# @Date: 17 December
# @Version: 1.0.0

# Small helpers that turn the model's messy text into clean data.
# They never call the model, so they are quick to test.

import re


def format_question(item):
    """Turn a question from questions.json into the text we show the model."""
    lines = [item["question"]]
    for letter, text in item["options"].items():
        lines.append(f"{letter}. {text}")
    return "\n".join(lines)


def parse_answer_letter(reply):
    """Find the letter in a reply that starts 'Answer: B'. Return None if absent."""
    match = re.search(r"answer\s*[:\-]?\s*\(?([A-Da-d])\b", reply, re.IGNORECASE)
    return match.group(1).upper() if match else None


def parse_claims(reply, limit=4):
    """Pull the list items ('- claim' or '1. claim') out of a reply."""
    claims = []
    for line in reply.splitlines():
        match = re.match(r"^\s*(?:[-*\u2022]|\d+[.)])\s+(.*\S)\s*$", line)
        if match:
            claims.append(match.group(1))
    return claims[:limit]


def parse_verdict(reply):
    """Read a yes/no reply. Anything else counts as 'unclear' (and is not guessed)."""
    words = re.findall(r"[a-z]+", reply.lower())
    if words and words[0] in ("yes", "no"):
        return words[0]
    return "unclear"


def is_usable_twin(claim, twin):
    """Check a 'false twin'. It must differ from the claim and must not just add 'not'."""
    if not twin or twin.strip().lower() == claim.strip().lower():
        return False
    negation = r"\b(not|never|cannot)\b|n't"
    if re.search(negation, twin.lower()) and not re.search(negation, claim.lower()):
        return False
    return len(twin) <= 1.5 * len(claim) + 20
