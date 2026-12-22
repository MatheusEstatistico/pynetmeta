# Ranking with P-scores

P-scores rank treatments from point estimates and standard errors alone, without resampling ([Rücker and Schwarzer 2015](https://doi.org/10.1186/s12874-015-0060-8)). With effects oriented so that larger values are better:

$$
P_{ij} = \Phi\left(\frac{\hat\mu_i - \hat\mu_j}{s_{ij}}\right), \qquad
\bar P_i = \frac{1}{n - 1} \sum_{j \ne i} P_{ij}
$$

Here $s_{ij}$ is the standard error of $\hat\mu_i - \hat\mu_j$. The mean of the P-scores over all treatments is always 0.5. In the diabetes example of the paper, P-scores and SUCRA values almost coincide: 0.893 and 0.890 for rosiglitazone.

The orientation is set by `small_values`: `"desirable"` when smaller effects are better, as for the odds ratio of an adverse event, and `"undesirable"` otherwise.
