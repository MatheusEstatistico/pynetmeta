# Heterogeneity and inconsistency

A design is the set of treatments compared in a study. Following [Krahn, Binder and König (2013)](https://doi.org/10.1186/1471-2288-13-35), the network Q splits into variation within designs (heterogeneity) and between designs (inconsistency):

$$
Q_{\mathrm{net}} = Q_{\mathrm{het}} + Q_{\mathrm{inc}}, \qquad
Q_{\mathrm{inc}} = (\hat\theta_{\mathrm{dir}} - X_a \hat\theta_{\mathrm{net}})^\top V_a^{-1}
(\hat\theta_{\mathrm{dir}} - X_a \hat\theta_{\mathrm{net}})
$$

Here $\hat\theta_{\mathrm{dir}}$ holds the design-specific direct estimates, with covariance $V_a$, and $X_a$ maps the network estimates to the designs.

| Statistic | Degrees of freedom |
| --- | --- |
| $Q_{\mathrm{net}}$ | $\sum_s (N_s - 1) - T$ |
| $Q_{\mathrm{het}}$ | sum of the design-level degrees of freedom |
| $Q_{\mathrm{het}}$ of design $d$ | $\sum_{s \in d} (N_s - 1) - N_d + 1$ |
| $Q_{\mathrm{inc}}$ | $\sum_d (N_d - 1) - T$ |

$N_s$ is the number of arms of study $s$, $N_d$ the number of treatments in design $d$ and $T$ the number of treatments minus one.

A quick check: the smoking-cessation network has 24 studies, 4 treatments and 8 designs, two of them three-arm. $Q_{\mathrm{inc}}$ therefore has $(6 \times 1 + 2 \times 2) - 3 = 7$ degrees of freedom, as in [Higgins et al. (2012)](https://doi.org/10.1002/jrsm.1044).

## Detaching designs

Detaching a design means refitting the consistent model without the studies of that design. The net heat plot shows, for each pair of designs, how much the inconsistency changes when one of them is detached. Planned for v0.2.

## Design-by-treatment interaction

Higgins et al. (2012) add inconsistency parameters for each design, which gives a global χ² test of consistency. In the smoking-cessation data, the full model gave χ² = 5.11 on 7 degrees of freedom (p = 0.65). A random-effects version is optional for v0.1.

## Splitting direct and indirect evidence

`netsplit()` will separate direct from indirect evidence for each comparison. In netmeta, the default is back-calculation (SIDE), and SIDDE is used with the Mantel–Haenszel method ([Dias et al. 2010](https://doi.org/10.1002/sim.3767), not read in full; [König, Krahn and Binder 2013](https://doi.org/10.1002/sim.6001), not read in full). Planned for v0.2.
