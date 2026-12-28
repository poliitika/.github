# Political datasets

Compare election results and parliamentary terms in Estonia (EE), Finland (FI), Latvia (LV) and Lithuania (LT). The Estonian datasets also cover individual candidacies, referendums, cabinets and parties.

**The [person index](https://github.com/poliitika/people) is under review.** Of 593,692 distinct IDs in v0.7.1, 1,063 link to 1,391 Estonian parliamentary candidacies. The full inventory includes people selected by public office alone. See the [scope review](https://github.com/poliitika/people/blob/main/docs/ROADMAP.md#scope-review) before using any counts.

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
| [People](https://github.com/poliitika/people) | A person ID in a country file. Only records with verified electoral participation qualify | [51 countries](https://github.com/poliitika/people#country-files) |

<details>
<summary>Historical person inventory by country, including unverified records</summary>

| Country | Person IDs |
| --- | ---: |
| Albania | [AL: 1,335](https://github.com/poliitika/people/blob/main/data/al.json) |
| Andorra | [AD: 364](https://github.com/poliitika/people/blob/main/data/ad.json) |
| Armenia | [AM: 1,613](https://github.com/poliitika/people/blob/main/data/am.json) |
| Austria | [AT: 14,655](https://github.com/poliitika/people/blob/main/data/at.json) |
| Azerbaijan | [AZ: 1,362](https://github.com/poliitika/people/blob/main/data/az.json) |
| Belarus | [BY: 2,653](https://github.com/poliitika/people/blob/main/data/by.json) |
| Belgium | [BE: 10,057](https://github.com/poliitika/people/blob/main/data/be.json) |
| Bosnia and Herzegovina | [BA: 534](https://github.com/poliitika/people/blob/main/data/ba.json) |
| Bulgaria | [BG: 5,158](https://github.com/poliitika/people/blob/main/data/bg.json) |
| Croatia | [HR: 1,069](https://github.com/poliitika/people/blob/main/data/hr.json) |
| Cyprus | [CY: 1,151](https://github.com/poliitika/people/blob/main/data/cy.json) |
| Czechia | [CZ: 11,979](https://github.com/poliitika/people/blob/main/data/cz.json) |
| Denmark | [DK: 6,870](https://github.com/poliitika/people/blob/main/data/dk.json) |
| Estonia | [EE: 28,873](https://github.com/poliitika/people/blob/main/data/ee.json) |
| Finland | [FI: 18,596](https://github.com/poliitika/people/blob/main/data/fi.json) |
| France | [FR: 121,789](https://github.com/poliitika/people/blob/main/data/fr.json) |
| Georgia | [GE: 1,764](https://github.com/poliitika/people/blob/main/data/ge.json) |
| Germany | [DE: 60,386](https://github.com/poliitika/people/blob/main/data/de.json) |
| Greece | [GR: 5,745](https://github.com/poliitika/people/blob/main/data/gr.json) |
| Hungary | [HU: 11,272](https://github.com/poliitika/people/blob/main/data/hu.json) |
| Iceland | [IS: 714](https://github.com/poliitika/people/blob/main/data/is.json) |
| Ireland | [IE: 3,516](https://github.com/poliitika/people/blob/main/data/ie.json) |
| Italy | [IT: 24,963](https://github.com/poliitika/people/blob/main/data/it.json) |
| Kazakhstan | [KZ: 1,174](https://github.com/poliitika/people/blob/main/data/kz.json) |
| Kosovo | [XK: 167](https://github.com/poliitika/people/blob/main/data/xk.json) |
| Latvia | [LV: 1,636](https://github.com/poliitika/people/blob/main/data/lv.json) |
| Liechtenstein | [LI: 420](https://github.com/poliitika/people/blob/main/data/li.json) |
| Lithuania | [LT: 4,776](https://github.com/poliitika/people/blob/main/data/lt.json) |
| Luxembourg | [LU: 1,871](https://github.com/poliitika/people/blob/main/data/lu.json) |
| Malta | [MT: 418](https://github.com/poliitika/people/blob/main/data/mt.json) |
| Moldova | [MD: 1,108](https://github.com/poliitika/people/blob/main/data/md.json) |
| Monaco | [MC: 281](https://github.com/poliitika/people/blob/main/data/mc.json) |
| Montenegro | [ME: 307](https://github.com/poliitika/people/blob/main/data/me.json) |
| Netherlands | [NL: 15,993](https://github.com/poliitika/people/blob/main/data/nl.json) |
| North Macedonia | [MK: 676](https://github.com/poliitika/people/blob/main/data/mk.json) |
| Norway | [NO: 18,572](https://github.com/poliitika/people/blob/main/data/no.json) |
| Poland | [PL: 29,430](https://github.com/poliitika/people/blob/main/data/pl.json) |
| Portugal | [PT: 4,838](https://github.com/poliitika/people/blob/main/data/pt.json) |
| Romania | [RO: 11,942](https://github.com/poliitika/people/blob/main/data/ro.json) |
| Russia | [RU: 26,862](https://github.com/poliitika/people/blob/main/data/ru.json) |
| San Marino | [SM: 995](https://github.com/poliitika/people/blob/main/data/sm.json) |
| Serbia | [RS: 1,176](https://github.com/poliitika/people/blob/main/data/rs.json) |
| Slovakia | [SK: 4,159](https://github.com/poliitika/people/blob/main/data/sk.json) |
| Slovenia | [SI: 2,258](https://github.com/poliitika/people/blob/main/data/si.json) |
| Spain | [ES: 47,253](https://github.com/poliitika/people/blob/main/data/es.json) |
| Sweden | [SE: 15,941](https://github.com/poliitika/people/blob/main/data/se.json) |
| Switzerland | [CH: 12,455](https://github.com/poliitika/people/blob/main/data/ch.json) |
| Türkiye | [TR: 12,395](https://github.com/poliitika/people/blob/main/data/tr.json) |
| Ukraine | [UA: 7,444](https://github.com/poliitika/people/blob/main/data/ua.json) |
| United Kingdom | [GB: 52,275](https://github.com/poliitika/people/blob/main/data/gb.json) |
| Vatican City | [VA: 1,050](https://github.com/poliitika/people/blob/main/data/va.json) |

</details>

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

The country files in the person index and the Estonian results contain personal data. Do not post personal details in public issues or pull requests.

These limits apply to all datasets.

1. Include only people who voluntarily stood for political office in a public election decided directly by voters, whether they won or lost. Require official electoral evidence and a link to the specific contest. Check how the office was filled in that jurisdiction and year. Never match people by name alone.
2. Exclude appointments, indirect elections and unrelated offices, including for eligible candidates. A biography or office directory cannot establish candidacy. Record a ballot label only for the relevant contest. Do not collect organizational affiliations or membership histories. Never download membership lists for filtering.
3. Never request, read, hash or match national personal identification codes. Assign an eligible person a random UUIDv4 once. A shared ID remains personal data. Verify each country record independently. Keep personal details out of issues and logs.
4. Assess lawful processing, necessity, source terms, retention and corrections before adding or redistributing personal data. Neither candidacy nor public availability establishes a legal basis by itself. Follow the [inclusion and correction rules](https://github.com/poliitika/people/blob/main/docs/CONTRIBUTING.md).

## License

Our original code, documentation, schemas and protected contributions to datasets use the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/poliitika/.github/blob/main/LICENSE). This is a source-available license, not standard MIT. Check each repository’s README and LICENSE for scope and attribution. Third-party data retains its original terms.
