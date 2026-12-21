# Dataset checks

[Versioning, country-specific changes and GitHub Releases](docs/RELEASES.md)

The [organization profile](profile/README.md) defines the common format and privacy rules. Each dataset repository is self-contained. To check several sibling checkouts together, use Python 3.9+ with `jsonschema` 4.18+ installed and run from their parent directory:

```sh
python3 .github/tools/validate.py parties parliaments governments
python3 -B -m unittest discover -s .github/tools
```

The validator uses each repository's `<collection>.schema.json` and checks every `data/<country_code>.json`. It also rejects duplicate keys, mismatched country prefixes and reversed date ranges. Person UUIDs are global: the country prefix check applies to their candidacy references instead. Source accuracy and the actual assignment of ISO codes still require review.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).
