# Fixtures

Reference values produced by `tools/r/make_fixtures.R`, one JSON file per dataset. The schema below is a draft, to be settled in Phase 0 of the roadmap.

```json
{
  "dataset": "Senn2013",
  "generated_with": {"R": "...", "meta": "...", "netmeta": "..."},
  "options": {"sm": "MD", "common": true, "random": true, "method.tau": "DL", "reference.group": "..."},
  "contrasts": [
    {"studlab": "...", "treat1": "...", "treat2": "...", "TE": 0.0, "seTE": 0.0, "seTE.adj": 0.0}
  ],
  "common": {"TE": {}, "seTE": {}},
  "random": {"TE": {}, "seTE": {}, "tau2": 0.0},
  "Q": {"Q": 0.0, "df": 0, "Q.heterogeneity": 0.0, "Q.inconsistency": 0.0, "I2": 0.0},
  "pscore": {"common": {}, "random": {}}
}
```

Do not edit these files by hand; regenerate them with the R script.
