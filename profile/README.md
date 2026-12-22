# Political datasets

Country-specific data in a common JSON format. Start with a dataset and a two-letter country code. No API key, account or language-specific library is required to read the files.

| Dataset | Estonia (`ee`) | Record ID example |
| --- | --- | --- |
| [Political parties](https://github.com/poliitika/parties) | [Registered and deregistered parties](https://github.com/poliitika/parties/blob/main/data/ee.json) | `ee:reg:80043147` |
| [Parliaments](https://github.com/poliitika/parliaments) | [Terms of the Riigikogu](https://github.com/poliitika/parliaments/blob/main/data/ee.json) | `ee:parliament:15` |
| [Governments](https://github.com/poliitika/governments) | [National cabinets](https://github.com/poliitika/governments/blob/main/data/ee.json) | `ee:government:54` |
| [Elections](https://github.com/poliitika/elections) | [Riigikogu, European Parliament and municipal council elections](https://github.com/poliitika/elections/blob/main/data/ee.json) | `ee:election:municipal:2025` |

## Other parliamentary elections and terms

- Finland (`fi`): [Eduskunta elections](https://github.com/poliitika/elections/blob/main/data/fi.json) · [terms](https://github.com/poliitika/parliaments/blob/main/data/fi.json)
- Latvia (`lv`): [Saeima elections](https://github.com/poliitika/elections/blob/main/data/lv.json) · [terms](https://github.com/poliitika/parliaments/blob/main/data/lv.json)
- Lithuania (`lt`): [Seimas elections](https://github.com/poliitika/elections/blob/main/data/lt.json) · [terms](https://github.com/poliitika/parliaments/blob/main/data/lt.json)

These files contain aggregate results and institutional dates, not individual candidates. Use `term_id` to join a parliamentary election to its term. See the [timeline tool](https://github.com/poliitika/.github#institutional-timeline) for polling days, runoffs and term boundaries.

## Using data in production

Choose a [versioned release](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) per dataset. For datasets without a first release, pin a reviewed commit instead of tracking `main`. Download only the countries you need at build time, verify their SHA-256 checksums and read the files locally. Each dataset's `docs/USAGE.md` has PHP, Node.js and Python examples.

## Reading and contributing data

Found a discrepancy? Check the record's optional `flags` for unresolved questions and their last review dates. [Report an issue or propose a correction](https://github.com/poliitika/.github/blob/main/docs/CONTRIBUTING.md).

- Use `data/<country_code>.json`. The filename, `country_code` and every institutional ID prefix must agree. Use lowercase ISO 3166-1 alpha-2 codes. Pin a commit for reproducible results.
- JSON fields, enum values, schemas, documentation and tooling are in English. Preserve official names in their original language. Use UTF-8 and ISO 8601 calendar dates.
- `sources` lists the official sources. `retrieved_on` dates the snapshot, not the last automated check. A future date is not a completed event. Derive events such as cabinet appointments from source records rather than maintaining a second calendar.
- Treat IDs as strings, not numbers or official URIs. Never reassign them. Document which register `reg` denotes and how identifiers are written in each country. A new legal entity gets a new ID, even if it uses an old name.
- To add a country, supply its own file, verify the sources and reuse terms, document coverage and local identifiers, and validate against the repository's JSON Schema. Keep country-specific import logic separate from the data format.

## People and privacy

[Candidacies](https://github.com/poliitika/candidacies/blob/main/data/ee.json) contains 9,434 named Riigikogu results from 1992–2023. [People](https://github.com/poliitika/people/blob/main/data/ee.json) links 1,391 results to 1,063 candidates, including all 968 candidates from 2023. Earlier coverage is partial. See the [Estonian Riigikogu coverage report](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md) for counts and unresolved discrepancies.

The following limits apply to all datasets, including offices, membership and events:

1. Only consider people whose candidacy in a public election is documented by an official electoral source. Keep a reference to the election and evidence. An office, party membership or a matching name is insufficient. Omit uncertain matches.
2. Do not retain any information about non-candidates, including in free text, raw files, logs or Git history. Record an office and its dates without the officeholder if necessary. Do not download party membership lists for filtering.
3. Never request, read, hash or match national personal identification codes. For an eligible person, assign a random UUIDv4 once and reuse it across countries and datasets. This is a project identifier, not anonymization.
4. Standing on a party list does not prove party membership. Any membership record requires both an eligible candidate and separate evidence. Candidacy is a scope restriction, not a legal basis. Assess lawful processing, necessity, retention and corrections before adding personal data.

## License

Our original code, documentation, schemas and protected contributions to datasets use the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/poliitika/.github/blob/main/LICENSE). This is a source-available license, not standard MIT. Check each repository’s README and LICENSE for scope and attribution. Third-party data retains its original terms.
