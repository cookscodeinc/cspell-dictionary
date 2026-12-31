# SPDX-License-Identifier: AGPL-3.0-or-later
"""Validate the canonical shared vocabulary."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
config = json.loads((ROOT / "cspell.json").read_text(encoding="utf-8"))
content = (ROOT / "dictionaries/cookscodeinc.txt").read_text(encoding="utf-8")
words = content.splitlines()
assert content.endswith("\n")
assert words and all(word and word == word.strip() for word in words)
assert all(not any(char.isspace() for char in word) for word in words)
assert len(words) == len(set(words)), "Duplicate dictionary entries"
assert not {w.casefold() for w in words} & {w.casefold() for w in config["flagWords"]}
assert "cookscodeinc" in config["dictionaries"]
assert config["dictionaryDefinitions"][0]["path"] == "./dictionaries/cookscodeinc.txt"
print(f"Validated {len(words)} accepted words")
