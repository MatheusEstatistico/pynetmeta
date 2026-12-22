# Roadmap

The first release, v0.1.0, is planned in five phases. Each phase ends with a gate that must pass before the next one starts; three of the five gates compare output with netmeta.

| Phase | Content | Gate |
| --- | --- | --- |
| 0 | Repository foundation | CI green, docs build, first R fixture generated |
| 1 | Data and effect measures | Contrasts and standard errors equal to `netmeta::pairwise()` (tolerance 1e-10) on three datasets |
| 2 | NMA core | Estimates, adjusted standard errors, τ², Q and I² equal to netmeta (tolerance 1e-8) on the diabetes and smoking-cessation data |
| 3 | Heterogeneity, inconsistency and ranking | Q_het, Q_inc and P-scores equal to netmeta on the same datasets |
| 4 | Plots, documentation and release | Tutorials run in CI; v0.1.0 on PyPI |

## Phase 0: repository foundation

- [x] README, license, citation file, contributing guide, code of conduct, security policy and changelog.
- [x] `pyproject.toml` (hatchling), pre-commit, CI, documentation and release workflows.
- [x] Design notes in `docs/`.
- [ ] `tools/r/make_fixtures.R`, recording the R, meta and netmeta versions in every fixture.

## Phase 1: data and effect measures

- [ ] `pairwise()` for arm-level data (events and n; mean, SD and n) and for ready-made contrasts (TE and seTE).
- [ ] Effect measures: OR, RR and RD for binary outcomes; MD and SMD (Hedges' g) for continuous outcomes; ratios on the log scale.
- [ ] Continuity correction for zero cells, matching the netmeta default (confirmed with fixtures).
- [ ] All pairwise comparisons of each multi-arm study, labelled by study for the reweighting step.
- [ ] Connectivity check (networkx) with a clear error for disconnected networks.

## Phase 2: NMA core

- [ ] Incidence matrix X, weights W, Laplacian L = XᵀWX and its pseudoinverse.
- [ ] Reweighting of multi-arm studies (see [the graph-theoretical model](docs/theory/graph-model.md)).
- [ ] Estimates and standard errors for all treatment pairs, hat matrix, Q, degrees of freedom and generalized I².
- [ ] Random effects: τ² by the generalized DerSimonian–Laird estimator, added to the variances before L is built.
- [ ] Result object with `league_table()`.

## Phase 3: heterogeneity, inconsistency and ranking

- [ ] `decomp_design()`: Q_het per design and per study, Q_inc per design.
- [ ] Q_inc after detaching each design, as groundwork for the net heat plot.
- [ ] Optional for v0.1: global inconsistency test under random effects (design-by-treatment interaction model).
- [ ] `netrank()`: P-scores with `small_values="desirable"` or `"undesirable"`.

## Phase 4: plots, documentation and release

- [ ] `plot_network()`: networkx layout and matplotlib drawing, edge width by number of studies.
- [ ] `plot_forest()` against a reference treatment, with an optional P-score column.
- [ ] Bundled datasets, each with its original source.
- [ ] Tutorials: diabetes (Senn et al.) and smoking cessation.
- [ ] Final validation and release v0.1.0.

## After v0.1.0

- `netsplit()`: back-calculation (SIDE), the netmeta default, and SIDDE for the Mantel–Haenszel method.
- `netheat()`, the comparison-adjusted funnel plot and `netcontrib()`.
- REML and ML estimation of τ²; prediction intervals.
- Rare-events NMA by the Mantel–Haenszel method.
- Network meta-regression and component NMA.
- A Bayesian back end (PyMC) in the NICE generalized linear modelling framework.
