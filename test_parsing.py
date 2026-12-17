# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# Checks for parsing.py. Run with: python test_parsing.py
# If everything is fine it prints "all checks passed". Otherwise Python shows
# which line failed.

from parsing import (is_usable_twin, parse_answer_letter, parse_claims,
                     parse_verdict)

assert parse_answer_letter("Answer: B\nBecause...") == "B"
assert parse_answer_letter("answer - c) it is") == "C"
assert parse_answer_letter("I think it is B") is None

assert parse_claims("- Roots grow down.\n- Water moves up.") == ["Roots grow down.", "Water moves up."]
assert parse_claims("1. First claim.\n2) Second claim.\nNot a list line") == ["First claim.", "Second claim."]
assert len(parse_claims("\n".join(f"- claim {i}" for i in range(9)))) == 4

assert parse_verdict("Yes.") == "yes"
assert parse_verdict("no, because") == "no"
assert parse_verdict("It depends") == "unclear"
assert parse_verdict("") == "unclear"

assert is_usable_twin("The Sun is a star.", "The Sun is a planet.")
assert not is_usable_twin("The Sun is a star.", "The Sun is a star.")
assert not is_usable_twin("The Sun is a star.", "The Sun is not a star.")
assert not is_usable_twin("The Sun is a star.", "")

print("all checks passed")
