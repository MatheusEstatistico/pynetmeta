# Effect measures

`pairwise()` will turn arm-level data into one contrast for each pair of arms within a study. The formulas below are for arm 1 against arm 2.

## Binary outcomes

With $a$ events among $n_1$ participants in arm 1 and $c$ events among $n_2$ in arm 2, $b = n_1 - a$, $d = n_2 - c$ and $p_k$ the event proportion in arm $k$:

| Measure | Estimate | Variance |
| --- | --- | --- |
| log OR | $\log(ad / bc)$ | $1/a + 1/b + 1/c + 1/d$ |
| log RR | $\log[(a/n_1) / (c/n_2)]$ | $1/a - 1/n_1 + 1/c - 1/n_2$ |
| RD | $a/n_1 - c/n_2$ | $p_1(1 - p_1)/n_1 + p_2(1 - p_2)/n_2$ |

Studies with a zero cell need a continuity correction. The planned default adds 0.5 to every cell of those studies only; the exact netmeta behaviour will be confirmed with fixtures before release.

## Continuous outcomes

With means $m_k$, standard deviations $\mathrm{sd}_k$ and sample sizes $n_k$:

| Measure | Estimate | Variance |
| --- | --- | --- |
| MD | $m_1 - m_2$ | $\mathrm{sd}_1^2/n_1 + \mathrm{sd}_2^2/n_2$ |
| SMD (Hedges' $g$) | $J\,(m_1 - m_2)/s_p$ | $(n_1 + n_2)/(n_1 n_2) + g^2 / [2(n_1 + n_2)]$ |

Here $s_p$ is the pooled standard deviation and $J = 1 - 3/[4(n_1 + n_2) - 9]$ the small-sample correction. Several variance formulas for $g$ are in use; the one that matches netmeta will be fixed with fixtures.
