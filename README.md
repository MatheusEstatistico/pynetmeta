# pynetmeta

**Frequentist network meta-analysis in pure Python, validated against the R package netmeta.**

[![CI](https://github.com/YOUR_GITHUB_USER/pynetmeta/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_GITHUB_USER/pynetmeta/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Status: pre-alpha](https://img.shields.io/badge/status-pre--alpha-lightgrey.svg)

> **Status: pre-alpha.** This repository holds the documentation and project scaffolding only; no code has been released yet. The first release, v0.1.0, is planned in [ROADMAP.md](ROADMAP.md).

## Why

Network meta-analysis (NMA) compares several treatments at once by combining direct and indirect evidence from randomized trials. In R, the netmeta package implements the frequentist, graph-theoretical approach used in many published NMAs. Python has pairwise meta-analysis (statsmodels, PyMARE) but no native NMA library, so Python users call R behind the scenes.

pynetmeta aims to fill that gap with a native implementation whose results match netmeta to within 1e-8 on published datasets.

## Planned scope for v0.1.0

- Conversion of arm-level data into contrasts for binary and continuous outcomes (OR, RR, RD, MD, SMD), and direct input of contrasts (TE, seTE).
- Common-effect and random-effects NMA with the graph-theoretical model, including studies with three or more arms.
- League table, P-scores and the decomposition of Cochran's Q into within-design heterogeneity and between-design inconsistency.
- Network graph and forest plot against a reference treatment.
- Two published analyses reproduced in the documentation.

Later versions add node splitting, the net heat plot, the comparison-adjusted funnel plot, the contribution matrix, rare-events NMA, network meta-regression, component NMA and a Bayesian back end. See [ROADMAP.md](ROADMAP.md).

## Planned API (not implemented yet)

```python
import pynetmeta as nm

contrasts = nm.pairwise(data, study="study", treatment="treat", event="r", n="n", sm="OR")
fit = nm.netmeta(contrasts, reference="Placebo", random=True)

fit.league_table()
fit.decomp_design()
nm.netrank(fit, small_values="desirable")
nm.plot_network(fit)
```

This API is a draft and may change before v0.1.0.

## How correctness is checked

Every estimate, standard error, τ², Q statistic and P-score is compared with netmeta output on published datasets. Reference values are produced by R scripts in [`tools/r/`](tools/r/) and stored as fixtures. Property-based tests cover invariances such as relabelling treatments. Details are in [docs/validation.md](docs/validation.md).

## Installation

pynetmeta is not on PyPI yet. After the first release:

```bash
pip install pynetmeta
```

## Documentation

The documentation sources live in [`docs/`](docs/) and will be published with the first release. They cover the statistical model ([docs/theory/](docs/theory/)), the validation plan and a map from netmeta functions to pynetmeta.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The project follows a clean-room rule: it is implemented from published papers and public documentation, not from the source code of netmeta.

## Citation

See [CITATION.cff](CITATION.cff). If you use pynetmeta, please also cite the methods papers in [docs/references.md](docs/references.md), in particular the netmeta paper by Balduzzi et al. (2023).

## Acknowledgements

pynetmeta is an independent project. It is not affiliated with or endorsed by the authors of netmeta, whose package and papers define the methods it reproduces.

## License

[MIT](LICENSE)
