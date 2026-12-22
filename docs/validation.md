# Validation plan

v0.1.0 ships only when estimates, standard errors, τ², Q and P-scores match netmeta on four published datasets, with a tolerance of 1e-8, and the property-based tests pass.

## Reference datasets

| Dataset | Outcome | Size | What it exercises | Source |
| --- | --- | --- | --- | --- |
| Diabetes (`Senn2013`) | HbA1c, mean difference | 26 studies, 10 treatments, 15 designs, one three-arm study | multi-arm studies, P-scores | [Senn et al. 2012](https://doi.org/10.1177/0962280211432220) (not read in full) |
| Smoking cessation | binary (OR) | 24 studies, 4 treatments, 8 designs, two three-arm studies | inconsistency, degrees of freedom | [Hasselblad 1998](https://doi.org/10.1177/0272989X9801800110) (not read in full) |
| Parkinson's disease (`Stowe2010`) | continuous | 29 studies | wide-format input | netmeta dataset used in [Balduzzi et al. 2023](https://doi.org/10.18637/jss.v106.i02) |
| Atrial fibrillation (`Dogliotti2014`) | binary (stroke) | 20 studies | long-format input | netmeta dataset used in Balduzzi et al. 2023 |

Confirm the name of the smoking-cessation dataset with `data(package = "netmeta")`. Check the licence of each dataset before bundling it, and cite its original source.

## Fixtures

`tools/r/make_fixtures.R` will run `pairwise()`, `netmeta()` (common and random effects, `method.tau = "DL"`), `decomp.design()`, `netrank()` and `netleague()` on each dataset and store the results as JSON in `tests/fixtures/`. The script sets every option explicitly, because netmeta takes the defaults of `common`, `random` and `method.tau` from global settings.

## Property-based tests

- A network of two treatments reproduces the pairwise DerSimonian–Laird meta-analysis, checked against metafor.
- A network built to be perfectly consistent gives $Q_{\mathrm{inc}} = 0$.
- Renaming or reordering treatments changes no contrast; changing the reference changes only the presentation.
- The mean of the P-scores is 0.5.
- A disconnected network raises an error with a useful message.

## Internal cross-check

The NMA will also be implemented as generalized least squares, with the exact covariance of multi-arm contrasts, and compared with the reweighting approach in the common-effect model. Any difference must be explained by Rücker and Schwarzer (2014).
