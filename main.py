#!/usr/bin/env python3
"""Save the Oversalted Soup - make.fun bounty entry.

Writes one practical rescue plan (numbered steps, real amounts and
times, one closing line on why it works) to /output/entry.txt.
Deterministic, Python standard library only, no network.
"""
import os
from pathlib import Path

ENTRY = (
    "1) Stop salting. Ladle one-third of the soup into a container and "
    "freeze it as salty stock for later, so nothing is wasted.\n"
    "2) Top the pot back up with the same volume of hot water, plus "
    "300 g frozen mixed vegetables or small chopped potato. Simmer "
    "10 minutes.\n"
    "3) Taste. Stir in 1 teaspoon sugar and 1 tablespoon lemon juice "
    "or vinegar; simmer 2 minutes. Add chopped herbs and 2 tablespoons "
    "cream or yogurt if handy, then taste once more.\n"
    "4) Serve with unsalted bread or rice, with no salty toppings.\n"
    "Why it works: dilution lowers the salt in every spoonful, while "
    "extra vegetables, acid and cream rebalance the flavour."
)


def validate_entry(text):
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) <= 120, len(text.split())
    assert text.strip()
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
