# Political datasets

The person index covers 22 European countries and 250,262 distinct IDs. It includes 223,708 birth dates and 124,175 death dates at the precision documented by each source. The [coverage reports](https://github.com/poliitika/people#people) describe the gaps. Compare election results and parliamentary terms in Estonia (EE), Finland (FI), Latvia (LV) and Lithuania (LT). The Estonian datasets also cover parties, coalitions, referendums and individual results.

## Browse the data

Each country link opens a JSON file on `main`. The number is the record count, not a measure of completeness. Follow the dataset name for its schema, sources and coverage limits.

| Dataset | One record represents | Country files |
| --- | --- | --- |
| [Elections](https://github.com/poliitika/elections) | A parliamentary election, or in Estonia also an assembly, European Parliament or municipal election | [EE: 30](https://github.com/poliitika/elections/blob/main/data/ee.json) · [FI: 12](https://github.com/poliitika/elections/blob/main/data/fi.json) · [LV: 10](https://github.com/poliitika/elections/blob/main/data/lv.json) · [LT: 4](https://github.com/poliitika/elections/blob/main/data/lt.json) |
| [Parliaments](https://github.com/poliitika/parliaments) | A parliamentary term, with dates and the basis for its boundaries | [EE: 15](https://github.com/poliitika/parliaments/blob/main/data/ee.json) · [FI: 12](https://github.com/poliitika/parliaments/blob/main/data/fi.json) · [LV: 10](https://github.com/poliitika/parliaments/blob/main/data/lv.json) · [LT: 4](https://github.com/poliitika/parliaments/blob/main/data/lt.json) |
| [Governments](https://github.com/poliitika/governments) | A cabinet, including changes in governing partners when documented | [EE: 53](https://github.com/poliitika/governments/blob/main/data/ee.json) |
| [Political parties](https://github.com/poliitika/parties) | A registered or deregistered legal entity, with documented name changes and mergers | [EE: 34](https://github.com/poliitika/parties/blob/main/data/ee.json) |
| [Referendums](https://github.com/poliitika/referendums) | A referendum, with separate results for each ballot question | [EE: 8](https://github.com/poliitika/referendums/blob/main/data/ee.json) |
| [Candidacies](https://github.com/poliitika/candidacies) | One candidate’s result in one Riigikogu election, whether elected or not | [EE: 9,434](https://github.com/poliitika/candidacies/blob/main/data/ee.json) |
| [People](https://github.com/poliitika/people) | A person with source evidence and available birth and death dates | [AD: 364](https://github.com/poliitika/people/blob/main/data/ad.json) · [AT: 14,082](https://github.com/poliitika/people/blob/main/data/at.json) · [BE: 9,807](https://github.com/poliitika/people/blob/main/data/be.json) · [CZ: 11,356](https://github.com/poliitika/people/blob/main/data/cz.json) · [DK: 6,826](https://github.com/poliitika/people/blob/main/data/dk.json) · [EE: 28,870](https://github.com/poliitika/people/blob/main/data/ee.json) · [FI: 17,908](https://github.com/poliitika/people/blob/main/data/fi.json) · [DE: 54,238](https://github.com/poliitika/people/blob/main/data/de.json) · [HU: 11,206](https://github.com/poliitika/people/blob/main/data/hu.json) · [IS: 696](https://github.com/poliitika/people/blob/main/data/is.json) · [IE: 3,464](https://github.com/poliitika/people/blob/main/data/ie.json) · [LV: 1,611](https://github.com/poliitika/people/blob/main/data/lv.json) · [LI: 410](https://github.com/poliitika/people/blob/main/data/li.json) · [LT: 4,616](https://github.com/poliitika/people/blob/main/data/lt.json) · [LU: 1,828](https://github.com/poliitika/people/blob/main/data/lu.json) · [MT: 361](https://github.com/poliitika/people/blob/main/data/mt.json) · [NL: 15,788](https://github.com/poliitika/people/blob/main/data/nl.json) · [NO: 17,511](https://github.com/poliitika/people/blob/main/data/no.json) · [PL: 28,944](https://github.com/poliitika/people/blob/main/data/pl.json) · [SK: 4,025](https://github.com/poliitika/people/blob/main/data/sk.json) · [SE: 14,027](https://github.com/poliitika/people/blob/main/data/se.json) · [CH: 12,074](https://github.com/poliitika/people/blob/main/data/ch.json) |

## Connecting the datasets

- **From an election to a parliament:** look up the election’s `term_id` in `terms`. Polling day, the first sitting and the legal start of a term can differ. The [timeline tool](https://github.com/poliitika/.github#institutional-timeline) puts elections, terms, cabinets, party changes and referendums in date order.
- For an assembly election, look up its `assembly_id` in the parliamentary snapshot’s `assemblies` map.
- Estonia's parliamentary snapshot also records Maapäev, Asutav Kogu and Rahvuskogu in `assemblies`. [Assembly dates and sources](https://github.com/poliitika/parliaments#other-representative-assemblies)
- **From a cabinet to a party:** follow a coalition partner’s `party_id` to the party register. Earlier records may have historical labels only. A change of name does not create a new party ID.
- **From a result to a person:** follow `person_id` when present. An unlinked result is not proof of a different person. See the [person index coverage report](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md) for links by election year and gaps in the archive.

## Using data in production

Choose a [versioned release](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) per dataset. If there is no release, pin a reviewed commit instead of tracking `main`. Download the country files you need, verify their SHA-256 checksums and read them locally. See the [elections examples](https://github.com/poliitika/elections/blob/main/docs/USAGE.md) for PHP, Node.js and Python. No API key is required.

## Reading and contributing data

For non-personal corrections, check the record's optional `flags` for unresolved questions and their last review dates. [Report an issue or propose a correction](https://github.com/poliitika/.github/blob/main/docs/CONTRIBUTING.md).

- Use `data/<country_code>.json`. The filename, `country_code` and every institutional ID prefix must agree. Use lowercase ISO 3166-1 alpha-2 codes. Pin a commit for reproducible results.
- JSON fields, enum values, schemas, documentation and tooling are in English. Preserve official names in their original language. Use UTF-8 and ISO 8601 calendar dates.
- `sources` lists the evidence used. `retrieved_on` dates the snapshot, not the last automated check. A future date is not a completed event. Derive events such as cabinet appointments from source records rather than maintaining a second calendar.
- Treat IDs as strings, not numbers or official URIs. Never reassign them. Document which register `reg` denotes and how identifiers are written in each country. A new legal entity gets a new ID, even if it uses an old name.
- To add a country, supply its own file, verify the sources and reuse terms, document coverage and local identifiers, and validate against the repository's JSON Schema. Keep country-specific import logic separate from the data format.

## People and privacy

The country files in the person index and the Estonian results contain personal data. Birth and death coverage varies by source. An absent death date leaves vital status unknown. Do not post personal details in public issues or pull requests.

The following limits apply to all datasets, including offices, membership and events:

1. The person index accepts sourced public biographies without a linked candidacy in every country it covers. Check the [coverage and evidence for each country](https://github.com/poliitika/people#people) before using it. Never link people by name alone.
2. Outside this index, retain the existing limit to documented public candidacies. Keep the official evidence for each link. Exclude personal details from logs and issues. Do not download party membership lists for filtering.
3. Never request, read, hash or match national personal identification codes. For an eligible person, assign a random UUIDv4 once and reuse it across countries and datasets. This is a project identifier, not anonymization.
4. Standing on a party list does not prove party membership. Any membership record requires both an eligible candidate and separate evidence. Public availability alone does not establish a legal basis. Assess lawful processing, necessity, retention and corrections before adding personal data.

## License

Our original code, documentation, schemas and protected contributions to datasets use the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/poliitika/.github/blob/main/LICENSE). This is a source-available license, not standard MIT. Check each repository’s README and LICENSE for scope and attribution. Third-party data retains its original terms.
