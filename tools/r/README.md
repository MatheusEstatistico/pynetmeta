# R reference fixtures

The scripts in this folder will generate the reference values that pynetmeta is tested against. They run outside CI, on a machine with R and netmeta installed, and their output is committed to `tests/fixtures/`.

## Planned script: `make_fixtures.R`

For each reference dataset listed in `docs/validation.md`, the script will:

1. Convert arm-level data with `pairwise()`.
2. Fit `netmeta()` with common and random effects and `method.tau = "DL"`, setting every option explicitly, because netmeta reads its defaults from global settings.
3. Run `decomp.design()`, `netrank()` and `netleague()`.
4. Write one JSON file per dataset to `tests/fixtures/`.

## Rules

- Record `R.version.string`, `packageVersion("meta")` and `packageVersion("netmeta")` in every fixture.
- Never edit fixtures by hand: regenerate them and review the diff.
- Keep this code independent of pynetmeta: it only calls netmeta and writes its output.
