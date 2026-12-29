# Report uncertainty or correct a record

Open an issue in the relevant dataset repository with the country, record ID, disputed field and a public source. If you have a fix, fork the repository or create a branch, commit the smallest supported change to `data/<country_code>.json` and open a pull request. Cite the source, the date you checked it and why the change is warranted.

This also applies to [people](https://github.com/poliitika/people/blob/main/docs/CONTRIBUTING.md) and [candidacies](https://github.com/poliitika/candidacies/blob/main/docs/CONTRIBUTING.md). One issue or pull request is enough for linked records. These discussions and changes are public. Use the record reference to avoid repeating personal details. Do not attach identity documents, contact details or private correspondence.

## Sources

Every country file must preserve the public HTTPS links to its sources in `sources` and the snapshot date in `retrieved_on`. Document which fields or records each source supplies in the dataset's `docs/` folder. Prefer a stable dataset, dated release or official announcement over a changing homepage. Keep sources for accepted corrections in the dataset even after removing a flag. Do not archive personal data or raw membership lists.

## Open flags

A record can have several independent questions. Add an entry to `flags` for each one. An absent `flags` property means no open questions have been recorded, not that every value has been verified.

```json
{
  "start_date": "1992-09-28",
  "end_date": "1995-03-10",
  "election_date": "1992-09-20",
  "flags": [
    {
      "field": "start_date",
      "checked_on": "2026-12-17",
      "comment": "The API calendar starts before the first sitting. The reason is unclear.",
      "source": "https://www.riigikogu.ee/en/introduction-and-history/history-riigikogu/7th-riigikogu/"
    }
  ]
}
```

- `comment` (required): describe the uncertainty in English, what was retained and what evidence would clarify it. Do not replace a sourced value with a guess.
- `checked_on` (required): the date someone last checked this question, `YYYY-MM-DD`. Refresh it only after checking the evidence. It is independent of the snapshot's `retrieved_on`.
- `field` (optional): one existing data field on this record. Omit it for an issue affecting the record as a whole.
- `source` (required): a public HTTPS link to the evidence, especially when it differs from the snapshot sources.

## Resolving a flag

If evidence is inconclusive, revise the comment and check date. If it settles the question, correct the value if necessary and remove only that flag. Omit `flags` when none remain. Keep the evidence in the commit or pull request so the reasoning survives in Git. Do not change stable IDs or refresh `retrieved_on` for a note-only edit.

Run the [dataset checks](../README.md) before submitting. Valid JSON does not establish that the facts are correct.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
