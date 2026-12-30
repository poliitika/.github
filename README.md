# Dataset checks

[Versioning, country-specific changes and GitHub Releases](docs/RELEASES.md)

The [organization profile](profile/README.md) defines the common format and privacy rules. Each dataset repository is self-contained. To check several sibling checkouts together, use Python 3.9+ with `jsonschema` 4.18+ installed and run from their parent directory:

```sh
python3 .github/tools/validate.py parties parliaments governments
python3 -B -m unittest discover -s .github/tools
```

The validator uses each repository's `<collection>.schema.json` and checks every `data/<country_code>.json`. It also rejects duplicate keys, mismatched country prefixes and reversed date ranges. For party histories, it checks register dates, evidence URLs against the source list, successor references and cycles. Undated mergers require a field-specific flag. Person UUIDs are global. Shared UUIDs must have matching birth and death dates, including their precision and qualifiers. Evidence URLs can differ. The country prefix check applies to their candidacy references. Direct Wikidata item URLs in person and date sources must map one-to-one to person UUIDs across snapshots. Source accuracy and the actual assignment of ISO codes still require review.

## Organization profile check

From the parent directory, run `python3 -I .github/tools/check_profile.py` to compare the [profile](profile/README.md) with the latest local commits of the public datasets. Missing checkouts are reported and skipped. For a full audit, check out all public datasets and compare the `PUBLIC` list in the script with `gh repo list poliitika --visibility public`. Review visibility before adding a new dataset. Never list private repositories.

To enable the local pre-commit check in trusted sibling clones, run this from their parent directory. This assumes Git's default hooks directory. If you already have a pre-commit hook, integrate the check instead of replacing it.

```sh
for repo in .github elections parliaments governments parties referendums candidacies people; do
  [ -d "$repo/.git/hooks" ] || continue
  ln -s ../../../.github/tools/check_profile.py "$repo/.git/hooks/pre-commit"
done
```

Commit dataset changes first. The hook checks staged country files against the committed profile and suggests corrected links and counts. Review changes in scope, schema, tools, privacy and licensing manually, including the repository's GitHub description. Then update and commit `profile/README.md` here. A mismatch blocks the profile commit, not the dataset commit. The hook runs offline and never edits, stages or publishes files.

In `people`, the hook also blocks people in a staged country file without a reciprocal link in the sibling `candidacies` commit. Commit verified candidacies first. Before publication, run the [full electoral checks](https://github.com/poliitika/people#checks) and verify each contest against the [inclusion rules](profile/README.md#people-and-privacy).

## Institutional timeline

Run from the parent directory of the local checkouts. Every country needs its `elections` file. National parliamentary and assembly elections also require the corresponding `parliaments` file.

```sh
python3 -B .github/tools/timeline.py ee
```

The command validates the country snapshots and includes `parliaments`, `governments`, `parties` and `referendums` when their files are available. Check `inputs` for coverage. It writes JSON to standard output. It does not update any repository. `inputs` contains each collection's `retrieved_on` and `sources`. `events` is ordered by date, type and record ID. Use `collection` and `record_id` to find the original record. Relevant `flags` follow the event.

- `party_registration` and `party_deregistration` are legal entity register dates. `party_merger` records a dated successor link, one event per predecessor. Use `successor_id` and `kind` to distinguish a new entity from an absorption. Merger and deletion dates can differ. `party_name_change` gives the `previous_name` on the date it was replaced, without guessing a ballot label. Undated links and names do not generate events.
- `parliamentary_election` includes `term_id`. A matching term must exist and its polling date, if given, must agree. Polling day is not emitted twice. A later `parliamentary_runoff` uses the same election ID without creating a second term link. After an annulment or insufficient turnout, each `parliamentary_rerun` and optional `parliamentary_rerun_runoff` also refers to the original election. Check `mixed_member.rerun` and any `mixed_member.later_reruns` for the dates and districts.
- `assembly_election` includes `assembly_id` from the election record. The linked body must exist in the country's `assemblies` map, and its opening must follow the last polling day. The opening appears separately as `assembly_start`.
- `european_parliament_election` records the country's polling day in a European Parliament election. It does not start a national parliamentary term. A separately effective `additional_seat` carries the original election ID, supporting `sources` and either `party_id` or the unique `other_list_name` in that result.
- `municipal_election` records the regular polling day once for all participating councils. It does not imply a common date for the first council meetings.
- An election with multiple regular polling days uses the first day as `date` and includes the last day as `election_end_date` when the source record provides it.
- `referendum` uses the first regular polling day as `date` and includes `referendum_end_date` for a multi-day poll. Look up each sorted `question_ids` entry in the record's `questions` map. Never sum participants across questions.
- `parliament_calendar_start` and `parliament_calendar_end` use the session calendar. `parliament_term_start` and `parliament_term_end` carry the documented `date_basis`, such as first sitting, result confirmation or the legislative period reported by the Riigikogu.
- `assembly_start` and `assembly_end` come from the parliamentary snapshot's `assemblies` map when present. Each event includes the body's name, the basis for its dates and its source.
- `government_start` and `government_end` use each cabinet's recorded dates. A same-day handover appears as two events. A cabinet can also end without a handover. Unknown end dates generate no event.
- Domestic and exile cabinets can overlap. Events for a cabinet in exile carry `in_exile: true`, including any `coalition_change`.
- When the cabinet includes coalition history, `government_start` carries the initial `partners` and their `sources`. A subsequent `coalition_change` gives the new full set under the same cabinet ID. Missing history does not mean a nonpartisan government.

`scheduled: true` means the date was after its source snapshot, even if the date has since passed. A past date alone does not confirm that an event occurred. Fix errors in the source dataset and regenerate the timeline instead of editing a second calendar.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository. It does not restrict reuse of public-domain facts or change the terms of third-party material.
