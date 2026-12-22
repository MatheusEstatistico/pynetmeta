# The graph-theoretical model

pynetmeta implements the frequentist model of the R package netmeta, described by [Balduzzi et al. (2023)](https://doi.org/10.18637/jss.v106.i02) and introduced by [Rücker (2012)](https://doi.org/10.1002/jrsm.1058) (not read in full). Treatments are the vertices of a graph and pairwise comparisons are its edges.

## Notation

- $n$ treatments and $m$ pairwise comparisons.
- $X$: the $m \times n$ edge–vertex incidence matrix. The row of a comparison of treatment $j$ against $k$ has $+1$ in column $j$, $-1$ in column $k$ and 0 elsewhere.
- $\hat\theta$: the $m$ observed effects (`TE`), with standard errors $s$ (`seTE`).
- $W = \operatorname{diag}(1/s^2)$, after the reweighting of multi-arm studies.
- $J$: the $n \times n$ matrix of ones.

## Common-effect model

$$
L = X^\top W X, \qquad L^{+} = \left(L - \tfrac{1}{n} J\right)^{-1} + \tfrac{1}{n} J
$$

$$
\hat\theta_{\mathrm{NMA}} = X L^{+} X^\top W \hat\theta = H \hat\theta,
\qquad \operatorname{Var}(\hat\theta_{\mathrm{NMA}}) = X L^{+} X^\top
$$

$L$ is the Laplacian of the weighted graph and $L^{+}$ its Moore–Penrose pseudoinverse; the closed form holds for a connected network. The variance of the estimated difference between treatments $i$ and $j$ is the resistance distance between their vertices:

$$
\operatorname{Var}(\hat\mu_i - \hat\mu_j) = L^{+}_{ii} + L^{+}_{jj} - 2 L^{+}_{ij}
$$

## Heterogeneity

$$
Q = (\hat\theta - H\hat\theta)^\top W (\hat\theta - H\hat\theta),
\qquad \mathrm{df} = \sum_s (p_s - 1) - (n - 1)
$$

Here $p_s$ is the number of arms of study $s$. The generalized $I^2$ is $\max\{(Q - \mathrm{df})/Q,\ 0\}$.

## Multi-arm studies

A study with $p$ arms contributes all $p(p-1)/2$ pairwise comparisons, which are correlated. netmeta handles this by reweighting the comparisons of each multi-arm study and reports the adjusted standard errors as `seTE.adj`. Balduzzi et al. (2023) refer to [Rücker and Schwarzer (2014)](https://doi.org/10.1002/sim.6236) (not read in full) for the method.

:::{admonition} Working hypothesis, to be confirmed
:class: warning

Treat the observed variances of the study's comparisons as resistance distances $R$ (a $p \times p$ matrix with zero diagonal), recover the study's Laplacian by double centring and read the adjusted weights from its off-diagonal entries:

$$
L_s^{+} = -\tfrac{1}{2} P R P, \quad P = I - \tfrac{1}{p} J,
\qquad w_{jk} = -\left[(L_s^{+})^{+}\right]_{jk}
$$

The adjusted standard error of comparison $jk$ is then $1/\sqrt{w_{jk}}$. Confirm this against Rücker (2012) and against `seTE.adj` in the fixtures before implementing it.
:::

## Random effects

By default, netmeta estimates the between-study variance $\tau^2$ with a generalized DerSimonian–Laird method of moments ([Jackson, White and Riley 2013](https://doi.org/10.1002/bimj.201200152), not read in full); ML and REML are alternatives. The estimate is added to each variance before $L$ is built, and the model is refitted.

For networks of two-arm studies, the moment estimator follows from

$$
\mathrm{E}[Q] = \mathrm{df} + \tau^2 \operatorname{tr}\left(W - W X L^{+} X^\top W\right),
$$

which gives $\hat\tau^2 = \max\{0,\ (Q - \mathrm{df}) / \operatorname{tr}(W - W X L^{+} X^\top W)\}$. The multi-arm case still has to be derived and checked against netmeta.
