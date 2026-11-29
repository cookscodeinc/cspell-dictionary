# Cook's Code CSpell Dictionary

Shared technical vocabulary for Cook's Code projects. The canonical accepted
word list lives in `dictionaries/cookscodeinc.txt`, one word per line.
The reusable `cspell.json` defines the dictionary and shared spelling policy.

## Usage

Import the configuration from a reviewed immutable Git commit using CSpell's
configuration import mechanism:

```json
{
    "version": "0.2",
    "import": [
        "https://raw.githubusercontent.com/cookscodeinc/cspell-dictionary/COMMIT_SHA/cspell.json"
    ]
}
```

Replace `COMMIT_SHA` with the reviewed commit SHA from the main branch.
For offline use, copy both the configuration
and dictionary into a local directory, keeping their relative paths intact.
Keep project-specific exclusions and vocabulary in the consuming project's
configuration. No npm publication is required.

## Contributions

Add legitimate technical terms to the dictionary rather than disabling
spelling checks. Preserve intentional capitalization variants and flagged
misspellings. Run `python3 scripts/validate.py` before submitting changes.

Changes follow numbered feature branches into develop, then main.

## License

AGPL-3.0-or-later. See [LICENSE.md](LICENSE.md).
