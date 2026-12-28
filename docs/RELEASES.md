# Dataset releases

**Consumers:** choose a GitHub Release and download one country file during the build. When shipping it with your app, include the matching `LICENSE` and `README.md` for scope and attribution, and preserve any required third-party notices. See `docs/USAGE.md` in each dataset for PHP, Node.js and Python examples. No runtime network access is required.

## Version policy

Use [SemVer](https://semver.org/) tags such as `v0.1.0`. Each repository has its own version, shared by all its countries. Use the highest impact of any change in that repository. List changed country codes in the notes; use `all` for a shared schema change.

| Change | From 1.2.3 |
| --- | --- |
| Correct a fact, source or flag without changing the contract | `v1.2.4` |
| Add records, countries or optional fields | `v1.3.0` |
| Remove a country, ID or field; change a field's type or meaning; break existing readers | `v2.0.0` |

Before `v1.0.0` the format is provisional. Use a patch for corrections, a minor for additions or breaking changes, and label breaking changes explicitly. Readers should ignore unknown optional fields. Pin exact versions even for corrections: results may change.

Example: a Finnish correction bumps the whole package's patch version. Release notes say `Changed countries: fi`. The Estonian file and its checksum stay identical. An Estonia-only app can keep its existing pin.

## Publish a reviewed snapshot

1. Merge changes, check out the approved commit and run the [checks](../README.md) plus dataset tests. Ensure the checkout is clean. Review source permissions before public distribution. For `people`, require [official evidence of voluntary candidacy in a direct public election](../profile/README.md#people-and-privacy) for every country record. Pin the matching candidacy commit and describe changes to country and ID coverage.
2. From the dataset root, prepare assets outside the repository. GitHub provides the tagged source ZIP automatically. Each country file and the matching schema are also individual assets.

```sh
set -eu
version=v0.1.0
repo=parties
changed=ee
commit=$(git rev-parse HEAD)
test -z "$(git status --porcelain)"
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$commit"
if [ "$repo" = people ]; then
  python3 -I ../.github/tools/validate.py . ../candidacies ../elections
  for file in data/*.json; do
    python3 -I ../candidacies/tools/validate.py "../candidacies/$file" "../elections/$file"
    python3 -I tools/check_links.py "$file" "../candidacies/$file" "../elections/$file"
  done
fi
assets=$(mktemp -d)
cp data/*.json *.schema.json LICENSE README.md "$assets/"
(cd "$assets" && sha256sum *.json LICENSE README.md > SHA256SUMS)
```

3. With approval, create the release in the same shell. Edit `repo`, `version`, `changed` and the summary for each release. Include migration instructions for breaking changes.

```sh
gh release create "$version" "$assets"/* --repo "poliitika/$repo" \
  --target "$commit" --title "$version" \
  --notes "Changed countries: $changed. Initial snapshot."
```

4. Download the published assets in a clean directory and run `sha256sum -c SHA256SUMS`. Never move a published tag or replace an asset. Publish a new version instead. Keep `retrieved_on` unchanged for countries whose source snapshots did not change.
