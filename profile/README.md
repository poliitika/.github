# Political datasets

Compare election results and parliamentary terms in Estonia (EE), Finland (FI), Latvia (LV) and Lithuania (LT). The individual results also cover the [2024 European Parliament elections](https://github.com/poliitika/elections/blob/main/docs/EP-2024.md) in 20 countries. The Estonian datasets also cover referendums, cabinets and parties.

The [person index](https://github.com/poliitika/people) links 26,761 people to 31,221 candidacies in 57 elections. The [candidacy dataset](https://github.com/poliitika/candidacies) covers 42,426 candidacies in 59 elections. Of 12,803 initial wins, 9,164 link to 6,330 people.

| Elections | Initial mandates | Linked to a person |
| --- | ---: | ---: |
| Estonian Riigikogu, 1992–2023 | 909 | 874 |
| European Parliament in Estonia, 2004–2024 | 31 | 31 |
| Estonian municipal councils, 2013 | 2,951 | 2,949 |
| Estonian municipal councils, 2017 | 1,729 | 0 |
| Estonian municipal councils, 2021 | 1,717 | 1,716 |
| Estonian municipal councils, 2025 | 1,684 | 1,681 |
| Finnish Eduskunta, 1995–2023 | 1,600 | 869 |
| Latvian Saeima, 2010–2026 | 600 | 311 |
| Lithuanian Seimas, 1996–2024 | 1,122 | 300 |
| [European Parliament outside Estonia, 2024](https://github.com/poliitika/elections#european-parliament-in-2024) | 460 | 433 |

The [2024 European Parliament inventory](https://github.com/poliitika/elections/blob/main/docs/EP-2024.md) covers the polling dates and seats for all 27 countries. We verified 467 of 720 initial winners across 20 countries. Of those, 440 link to people. Another 27 results await identity checks and 253 seats await individual results.

The [2017 council results](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md#municipal-councils-in-2017) identify the winning entries in all 79 councils. Linking them to people in other elections requires independent evidence.

On 28 December 2026 we replaced the person index repository at the same address. Start with a fresh clone and discard previous exports. Do not merge old branches into the new history. See the [scope review and roadmap](https://github.com/poliitika/people/blob/main/docs/ROADMAP.md).

## Browse the data

Each country link opens a JSON file on `main`. The number is the record count, not a measure of completeness. Follow the dataset name for its schema, sources and coverage limits.

| Dataset | One record represents | Country files |
| --- | --- | --- |
| [Elections](https://github.com/poliitika/elections) | A national parliamentary, European Parliament, assembly or municipal election | [EE: 30](https://github.com/poliitika/elections/blob/main/data/ee.json) · [FI: 17](https://github.com/poliitika/elections/blob/main/data/fi.json) · [LV: 12](https://github.com/poliitika/elections/blob/main/data/lv.json) · [LT: 9](https://github.com/poliitika/elections/blob/main/data/lt.json) · [AT: 1](https://github.com/poliitika/elections/blob/main/data/at.json) · [BG: 1](https://github.com/poliitika/elections/blob/main/data/bg.json) · [HR: 1](https://github.com/poliitika/elections/blob/main/data/hr.json) · [CZ: 1](https://github.com/poliitika/elections/blob/main/data/cz.json) · [DK: 1](https://github.com/poliitika/elections/blob/main/data/dk.json) · [FR: 1](https://github.com/poliitika/elections/blob/main/data/fr.json) · [GR: 1](https://github.com/poliitika/elections/blob/main/data/gr.json) · [HU: 1](https://github.com/poliitika/elections/blob/main/data/hu.json) · [LU: 1](https://github.com/poliitika/elections/blob/main/data/lu.json) · [NL: 1](https://github.com/poliitika/elections/blob/main/data/nl.json) · [PL: 1](https://github.com/poliitika/elections/blob/main/data/pl.json) · [PT: 1](https://github.com/poliitika/elections/blob/main/data/pt.json) · [SK: 1](https://github.com/poliitika/elections/blob/main/data/sk.json) · [SI: 1](https://github.com/poliitika/elections/blob/main/data/si.json) · [ES: 1](https://github.com/poliitika/elections/blob/main/data/es.json) · [SE: 1](https://github.com/poliitika/elections/blob/main/data/se.json) |
| [Parliaments](https://github.com/poliitika/parliaments) | A parliamentary term, with dates and the basis for its boundaries | [EE: 15](https://github.com/poliitika/parliaments/blob/main/data/ee.json) · [FI: 16](https://github.com/poliitika/parliaments/blob/main/data/fi.json) · [LV: 11](https://github.com/poliitika/parliaments/blob/main/data/lv.json) · [LT: 8](https://github.com/poliitika/parliaments/blob/main/data/lt.json) |
| [Governments](https://github.com/poliitika/governments) | A cabinet, including changes in governing partners when documented | [EE: 53](https://github.com/poliitika/governments/blob/main/data/ee.json) |
| [Political parties](https://github.com/poliitika/parties) | A registered or deregistered legal entity, with documented name changes and mergers | [EE: 34](https://github.com/poliitika/parties/blob/main/data/ee.json) |
| [Referendums](https://github.com/poliitika/referendums) | A referendum, with separate results for each ballot question | [EE: 8](https://github.com/poliitika/referendums/blob/main/data/ee.json) |
| [Candidacies](https://github.com/poliitika/candidacies) | One candidacy in a direct public election | [EE: 38,644](https://github.com/poliitika/candidacies/blob/main/data/ee.json) · [FI: 1,615](https://github.com/poliitika/candidacies/blob/main/data/fi.json) · [LV: 609](https://github.com/poliitika/candidacies/blob/main/data/lv.json) · [LT: 1,133](https://github.com/poliitika/candidacies/blob/main/data/lt.json) · [AT: 20](https://github.com/poliitika/candidacies/blob/main/data/at.json) · [BG: 17](https://github.com/poliitika/candidacies/blob/main/data/bg.json) · [HR: 12](https://github.com/poliitika/candidacies/blob/main/data/hr.json) · [CZ: 21](https://github.com/poliitika/candidacies/blob/main/data/cz.json) · [DK: 15](https://github.com/poliitika/candidacies/blob/main/data/dk.json) · [FR: 81](https://github.com/poliitika/candidacies/blob/main/data/fr.json) · [GR: 21](https://github.com/poliitika/candidacies/blob/main/data/gr.json) · [HU: 21](https://github.com/poliitika/candidacies/blob/main/data/hu.json) · [LU: 6](https://github.com/poliitika/candidacies/blob/main/data/lu.json) · [NL: 31](https://github.com/poliitika/candidacies/blob/main/data/nl.json) · [PL: 53](https://github.com/poliitika/candidacies/blob/main/data/pl.json) · [PT: 21](https://github.com/poliitika/candidacies/blob/main/data/pt.json) · [SK: 15](https://github.com/poliitika/candidacies/blob/main/data/sk.json) · [SI: 9](https://github.com/poliitika/candidacies/blob/main/data/si.json) · [ES: 61](https://github.com/poliitika/candidacies/blob/main/data/es.json) · [SE: 21](https://github.com/poliitika/candidacies/blob/main/data/se.json) |
| [People](https://github.com/poliitika/people) | One person with a verified link to at least one direct public election | [EE: 25,235](https://github.com/poliitika/people/blob/main/data/ee.json) · [FI: 485](https://github.com/poliitika/people/blob/main/data/fi.json) · [LV: 315](https://github.com/poliitika/people/blob/main/data/lv.json) · [LT: 301](https://github.com/poliitika/people/blob/main/data/lt.json) · [AT: 20](https://github.com/poliitika/people/blob/main/data/at.json) · [BG: 17](https://github.com/poliitika/people/blob/main/data/bg.json) · [HR: 12](https://github.com/poliitika/people/blob/main/data/hr.json) · [CZ: 21](https://github.com/poliitika/people/blob/main/data/cz.json) · [DK: 15](https://github.com/poliitika/people/blob/main/data/dk.json) · [FR: 81](https://github.com/poliitika/people/blob/main/data/fr.json) · [GR: 21](https://github.com/poliitika/people/blob/main/data/gr.json) · [HU: 21](https://github.com/poliitika/people/blob/main/data/hu.json) · [LU: 6](https://github.com/poliitika/people/blob/main/data/lu.json) · [NL: 31](https://github.com/poliitika/people/blob/main/data/nl.json) · [PL: 53](https://github.com/poliitika/people/blob/main/data/pl.json) · [PT: 21](https://github.com/poliitika/people/blob/main/data/pt.json) · [SK: 15](https://github.com/poliitika/people/blob/main/data/sk.json) · [SI: 9](https://github.com/poliitika/people/blob/main/data/si.json) · [ES: 61](https://github.com/poliitika/people/blob/main/data/es.json) · [SE: 21](https://github.com/poliitika/people/blob/main/data/se.json) |

## Connecting the datasets

- **From an election to a parliament:** look up the election’s `term_id` in `terms`. Polling day, the first sitting and the legal start of a term can differ. The [timeline tool](https://github.com/poliitika/.github#institutional-timeline) puts elections, terms, cabinets, party changes and referendums in date order.
- For an assembly election, look up its `assembly_id` in the parliamentary snapshot’s `assemblies` map.
- Estonia's parliamentary snapshot also records Maapäev, Asutav Kogu and Rahvuskogu in `assemblies`. [Assembly dates and sources](https://github.com/poliitika/parliaments#other-representative-assemblies)
- **From a cabinet to a party:** follow a coalition partner’s `party_id` to the party register. Earlier records may have historical labels only. A change of name does not create a new party ID.
- For initial winners, select candidacies with `elected: true`. A missing outcome gives no information about success. Later service as a substitute is a separate question.
- For municipal results, use `election_id`, `council_code` and `ballot_number` together. Candidate numbers repeat across councils.
- For Finland in 1995 and 1999 use the [worksheet row](https://github.com/poliitika/candidacies#checking-constituency-results). In [Finland](https://github.com/poliitika/elections/blob/main/docs/FI.md#2003-initial-winners), numbers restart at 2 in each constituency from 2003 through 2023. In [Latvia](https://github.com/poliitika/people/blob/main/docs/LATVIA.md), multiple constituency entries were possible through 2006. Original positions are verified for 2010–2026. The 2010 results retain one entry removed from registration in Kurzeme. In [Lithuania](https://github.com/poliitika/elections/blob/main/docs/LT.md#definitions-and-ballot-coverage), count candidates standing in both tiers once.
- The aggregate results for Finland (1966–2023), Latvia (1993–2026) and Lithuania (1996–2024) cover 5,422 initial mandates in 35 parliamentary elections. We checked 5,322 winning entries. For the 100 seats in [Latvia in 1993](https://github.com/poliitika/elections/blob/main/docs/LV.md#initial-allocation-for-5-and-6-june-1993) we verified all five district allocations and the elected entries by list. Individual winning districts remain open. Four later winners in Lithuania’s repeat elections in 1997 and 2013 are counted separately.
- To find the person for a candidacy, follow `person_id` when present. Unlinked results retain their ballot names. See the identity checks for [Estonia](https://github.com/poliitika/people/blob/main/docs/COVERAGE.md), [Finland](https://github.com/poliitika/people/blob/main/docs/ROADMAP.md#linking-finnish-winners), [Latvia](https://github.com/poliitika/people/blob/main/docs/LATVIA.md#identity-checks), [Lithuania](https://github.com/poliitika/people/blob/main/docs/LITHUANIA.md#checking-the-winning-entries) and [European Parliament elections outside Estonia](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md#european-parliament-in-2024).

## Using data in production

For initial election outcomes, pin [elections](https://github.com/poliitika/elections/tree/9bdd7b0958bf04ef179f49767e1c2f1a1429a208), [people](https://github.com/poliitika/people/tree/7561cbccc7289df6eb722b85fb557346ae5bca16) and [candidacies](https://github.com/poliitika/candidacies/tree/f3de3f42730f8031306ebebbe22100f6f963ecb5) together. For other data, choose a [versioned release](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) per dataset. If there is no release, pin a reviewed commit instead of tracking `main`. Download the country files you need, verify their SHA-256 checksums and read them locally. See the [elections examples](https://github.com/poliitika/elections/blob/main/docs/USAGE.md) for PHP, Node.js and Python. No API key is required.

## Reading and contributing data

Check the record's optional `flags` for unresolved questions and their last review dates. [Open an issue or submit a pull request](https://github.com/poliitika/.github/blob/main/docs/CONTRIBUTING.md) in the relevant repository.

- Use `data/<country_code>.json`. The filename, `country_code` and every institutional ID prefix must agree. Use lowercase ISO 3166-1 alpha-2 codes. Pin a commit for reproducible results.
- JSON fields, enum values, schemas, documentation and tooling are in English. Preserve official names in their original language. Use UTF-8 and ISO 8601 calendar dates.
- `sources` lists the evidence used. `retrieved_on` dates the snapshot, not the last automated check. A future date is not a completed event. Derive events such as cabinet appointments from source records rather than maintaining a second calendar.
- Treat IDs as strings, not numbers or official URIs. Never reassign them. Document which register `reg` denotes and how identifiers are written in each country. A new legal entity gets a new ID, even if it uses an old name.
- To add a country, supply its own file, verify the sources and reuse terms, document coverage and local identifiers, and validate against the repository's JSON Schema. Keep country-specific import logic separate from the data format.

## People and privacy

For corrections to [people](https://github.com/poliitika/people/blob/main/docs/CONTRIBUTING.md) or [candidacies](https://github.com/poliitika/candidacies/blob/main/docs/CONTRIBUTING.md), cite the record and official source. Issues and pull requests are public. Leave out identity documents, contact details and private correspondence.

Map the election first. Verify the initial seat allocation and link elected candidates before expanding coverage to the remaining candidates. Apply the following limits to all datasets.

1. Include only people who voluntarily stood for political office in a public election decided directly by voters, whether they won or lost. Require official electoral evidence and a link to the specific contest. Check how the office was filled in that jurisdiction and year. Never match people by name alone.
2. Exclude appointments, indirect elections and unrelated offices, including for eligible candidates. A biography or office directory cannot establish candidacy. Record a ballot label only for the relevant contest. Do not collect organizational affiliations or membership histories. Never download membership lists for filtering.
3. Never request, read, hash or match national personal identification codes. Assign an eligible person a random UUIDv4 once. A shared ID remains personal data. Verify each country record independently. Keep personal details out of issues and logs.
4. Voluntary candidacy and the official result are public electoral facts. Check [source terms and the purpose of reuse](https://github.com/poliitika/people/blob/main/docs/PUBLICATION.md) for each dataset. Assess the need and legal basis for any further links, retention and redistribution.

## License

Our original code, documentation, schemas and protected contributions to datasets use the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/poliitika/.github/blob/main/LICENSE). This is a source-available license, not standard MIT. Check each repository’s README and LICENSE for scope and attribution. Third-party data retains its original terms.
