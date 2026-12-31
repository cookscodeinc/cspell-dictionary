# Cook's Code, Inc. CSpell Dictionary

Shared technical vocabulary for Cook's Code, Inc. projects. The canonical accepted
word list lives in `dictionaries/cookscodeinc.txt`, one word per line.
The reusable `cspell.json` defines the dictionary and shared spelling policy.

## Usage

Each project keeps its own copy, so the spelling check needs no network and no access to this repository. Copy
`cspell.json`, `dictionaries/cookscodeinc.txt` and `LICENSE.md` from a reviewed commit into
`vendor/cspell-dictionary/`, keeping their relative paths, and import the copy:

```json
{
    "version": "0.2",
    "import": [
        "./vendor/cspell-dictionary/cspell.json"
    ]
}
```

Keep project-specific exclusions and vocabulary in the consuming project's
configuration. No npm publication is required.

## Contributions

Add legitimate technical terms to the dictionary rather than disabling
spelling checks. Preserve intentional capitalization variants and flagged
misspellings. Run `python3 scripts/validate.py` before submitting changes.

Changes follow numbered feature branches into develop, then main.

## License

AGPL-3.0-or-later. See [LICENSE.md](LICENSE.md).
