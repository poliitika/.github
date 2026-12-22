# Dataset checks

[Versioning, country-specific changes and GitHub Releases](docs/RELEASES.md)

The [organization profile](profile/README.md) defines the common format and privacy rules. Each dataset repository is self-contained. To check several sibling checkouts together, use Python 3.9+ with `jsonschema` 4.18+ installed and run from their parent directory:

```sh
python3 .github/tools/validate.py parties parliaments governments
python3 -B -m unittest discover -s .github/tools
```

The validator uses each repository's `<collection>.schema.json` and checks every `data/<country_code>.json`. It also rejects duplicate keys, mismatched country prefixes and reversed date ranges. For party histories, it checks register dates, evidence URLs against the source list, successor references and cycles. Undated mergers require a field-specific flag. Person UUIDs are global: the country prefix check applies to their candidacy references instead. Source accuracy and the actual assignment of ISO codes still require review.

## Institutional timeline

With matching local `elections` and `parliaments` checkouts alongside this repository, run from their parent directory:

```sh
python3 -B .github/tools/timeline.py ee
```

The command validates both country snapshots and includes `governments`, `parties` and `referendums` independently when their country files are available. An absent collection is not evidence that no events took place. Check `inputs` for coverage. It writes JSON to standard output. It does not update any repository. `inputs` contains each collection's `retrieved_on` and `sources`. `events` is ordered by date, type and record ID. Use `collection` and `record_id` to find the original record. Relevant `flags` follow the event.

- `party_registration` and `party_deregistration` are legal entity register dates. `party_merger` records a dated successor link, one event per predecessor. Use `successor_id` and `kind` to distinguish a new entity from an absorption. Merger and deletion dates can differ. `party_name_change` gives the `previous_name` on the date it was replaced, without guessing a ballot label. Undated links and names do not generate events.
- `parliamentary_election` includes `term_id`. A matching term must exist and its polling date, if given, must agree. Polling day is not emitted twice. A later `parliamentary_runoff` uses the same election ID without creating a second term link. After annulment, `parliamentary_rerun` and its optional `parliamentary_rerun_runoff` also refer to the original election; see `mixed_member.rerun.districts` for the affected districts.
- `european_parliament_election` records the country's polling day in a European Parliament election. It does not start a national parliamentary term. A separately effective `additional_seat` carries the original election ID, `party_id` and supporting `sources`.
- `municipal_election` records the regular polling day once for all participating councils. It does not imply a common date for the first council meetings.
- `referendum` represents one polling day. Look up each `question_ids` entry in the record's `questions` map. The IDs are sorted, not ranked. Never sum participants across questions.
- `parliament_calendar_start` and `parliament_calendar_end` are session calendar boundaries, not legal mandate dates. `parliament_term_start` and `parliament_term_end` use the legislature's documented boundary: `date_basis` distinguishes a first sitting from confirmation of results.
- `government_start` and `government_end` preserve both sides of a handover on the same date. Unknown end dates generate no event.
- When the cabinet includes coalition history, `government_start` carries the initial `partners` and their `sources`. A subsequent `coalition_change` gives the new full set under the same cabinet ID. Missing history does not mean a nonpartisan government.

`scheduled: true` means the date was after its source snapshot, even if the date has since passed. A past date alone does not confirm that an event occurred. Fix errors in the source dataset and regenerate the timeline instead of editing a second calendar.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository. It does not restrict reuse of public-domain facts or change the terms of third-party material.
