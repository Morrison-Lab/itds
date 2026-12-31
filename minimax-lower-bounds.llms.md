# Minimax lower bounds

Code

Published

Last modified: 2026-12-30 22:10:09 (PST)

Suppose that we [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a treatment works from $100$ patients. We might ask for a better [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) than the fraction of successes, and how much better any estimator could be. A [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [minimax risk](#def-minimax-risk) shows how much improvement is still possible: it is a [mean squared error](#def-mse-parameter-value) that every estimator reaches or exceeds for some value of the true probability. The proofs turn an accurate estimator into an accurate [guess](fano-inequality.llms.md#def-guess), and use the results on wrong guesses from [Testing between two distributions](testing-two-distributions.llms.md) and [Fano’s inequality](fano-inequality.llms.md).

# 1 The worst case of an estimator

> **NOTE:**
>
> **Definition 1 (Mean squared error at one value of the parameter)**  
>
> For each value $\theta$ in a [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$, let $p_{\theta}$ be a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The value $\theta$ is a number or a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector). Let $\hat{\theta}$ be an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) that is computed from $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from $p_{\theta}$. The **mean squared error at** $\theta$ is the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) squared [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) between the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) $\hat{\theta}$ and $\theta$:
>
> $${\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{\theta}\mathopen{}\left[{\mathopen{}\left\lVert\hat{\theta}- \theta\right\rVert\mathclose{}}^2\right]\mathclose{}}.
> \tag{1}$$
>
> The subscript of $\mathbb{E}_{\theta}$ says that the observations come from $p_{\theta}$.

> **NOTE:**
>
> **Example 1 (The fraction of heads is least accurate for a fair coin)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta$, which can be any number in $\Theta= \mathopen{}\left[0, 1\right]\mathclose{}$. We flip it $n$ times, and we [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) $\theta$ by the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) $\hat{\theta}$. The number of heads is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial), so $\hat{\theta}$ has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\theta$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\theta(1 - \theta) / n$. The [norm](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-norm) of a number is its [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value), so here [Definition 1](#def-mse-parameter-value) gives the usual [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse). The fraction of heads is [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased), so its mean squared error is equal to its variance:
>
> $${\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} = \frac{\theta(1 - \theta)}{n}.
> \tag{2}$$
>
> With $n= 16$ flips, it is $0.25 / 16 \approx 0.0156$ at $\theta= 0.5$, and it is $0.09 / 16 \approx 0.0056$ at $\theta= 0.9$. [Figure 1](#fig-mse-parameter-value) shows it at every $\theta$.
>
> Show code
>
> ``` downlit
> # mean squared error of the fraction of heads, for three numbers of flips
> flip_counts <- c(8, 16, 32)
> heads_prob <- seq(0, 1, length.out = 501)
> mse_curves <- outer(heads_prob * (1 - heads_prob), flip_counts, "/")
> curve_colors <- c("#D55E00", "#0072B2", "#009E73")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = heads_prob,
>   y = mse_curves,
>   type = "l",
>   lwd = 2,
>   lty = 1:3,
>   col = curve_colors,
>   xlab = "Probability of heads",
>   ylab = ""
> )
> title(ylab = "Mean squared error", line = 4)
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = 1:3,
>   col = curve_colors,
>   legend = paste(flip_counts, "flips")
> )
> par(old_par)
> ```
>
> [![](minimax-lower-bounds_files/figure-html/mse-parameter-value-1.svg)](minimax-lower-bounds_files/figure-html/mse-parameter-value-1.svg "Figure 1: Mean squared error of the fraction of heads as an estimator of the probability of heads.")
>
> Figure 1: [Mean squared error](#def-mse-parameter-value) of the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) as an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads.

> **NOTE:**
>
> **Definition 2 (Worst-case mean squared error)** The **worst-case mean squared error** of an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ is the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of its [mean squared error](#def-mse-parameter-value) over the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$ ([Duchi 2026, sec. 9.1](#ref-duchi2026information)):
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \stackrel{\text{def}}{=}\sup_{\theta\in \Theta} {\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (Two estimators of the probability of heads)**  
>
> In [Example 1](#exm-mse-parameter-value), $\theta(1 - \theta)$ is largest at $\theta= \tfrac{1}{2}$. So the [worst-case mean squared error](#def-worst-case-mse) of the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) is $\tfrac{1}{4 n}$.
>
> Let $H$ be the number of heads. A second [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) adds $\sqrt{n}$ imaginary flips, of which half are heads ([Wikipedia contributors 2026](#ref-wikipedia_minimax_estimator)):
>
> $$\hat{\theta}= \frac{H + \sqrt{n} / 2}{n+ \sqrt{n}}.
> \tag{4}$$
>
> Its [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is closer to $\tfrac{1}{2}$ than the fraction of heads is, unless exactly half of the flips are heads. [Exercise 1](#exr-shrunken-fraction) shows that its [mean squared error](#def-mse-parameter-value) is the same at every $\theta$, so that number is also its worst-case mean squared error:
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} = \frac{1}{4 \mathopen{}\left(\sqrt{n} + 1\right)\mathclose{}^2}.
> \tag{5}$$
>
> [Figure 2](#fig-worst-case-mse) compares the two estimators for $n= 16$ flips, where their [worst-case mean squared errors](#def-worst-case-mse) are $\tfrac{1}{64} \approx 0.0156$ and $\tfrac{1}{100} = 0.01$.
>
> Show code
>
> ``` downlit
> # mean squared errors of two estimators from 16 flips
> n_flips <- 16
> heads_prob <- seq(0, 1, length.out = 501)
> mse_fraction <- heads_prob * (1 - heads_prob) / n_flips
> mse_shrunken <- 1 / (4 * (sqrt(n_flips) + 1)^2)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = heads_prob,
>   y = mse_fraction,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   xlab = "Probability of heads",
>   ylab = ""
> )
> title(ylab = "Mean squared error", line = 4)
> abline(h = mse_shrunken, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("fraction of heads", "with 4 imaginary flips")
> )
> par(old_par)
> ```
>
> [![](minimax-lower-bounds_files/figure-html/worst-case-mse-1.svg)](minimax-lower-bounds_files/figure-html/worst-case-mse-1.svg "Figure 2: Mean squared errors of two estimators of the probability of heads from 16 flips. The second one is less accurate for a very biased coin, and it has the smaller worst case.")
>
> Figure 2: [Mean squared errors](#def-mse-parameter-value) of two [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads from $16$ flips. The second one is less accurate for a very biased coin, and it has the smaller [worst case](#def-worst-case-mse).

# 2 The minimax risk

> **NOTE:**
>
> **Definition 3 (Minimax risk)** The **minimax risk** of a [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$ with $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the [worst-case mean squared error](#def-worst-case-mse) over all [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ from $n$ observations ([Duchi 2026, sec. 9.1](#ref-duchi2026information)):
>
> $${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}} \stackrel{\text{def}}{=}\inf_{\hat{\theta}} {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> **Example 3 (One estimator gives an upper bound on the minimax risk)** The [minimax risk](#def-minimax-risk) is at most the [worst-case mean squared error](#def-worst-case-mse) of any one [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator). For a coin with any [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, the second estimator in [Example 2](#exm-worst-case-mse) gives
>
> $${{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}} \le \frac{1}{4 \mathopen{}\left(\sqrt{n} + 1\right)\mathclose{}^2}.
> \tag{7}$$
>
> With $16$ flips this [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) is $0.01$, the height of the dashed line in [Figure 2](#fig-worst-case-mse). [Figure 3](#fig-minimax-risk) compares the two estimators for other numbers of flips.
>
> Show code
>
> ``` downlit
> # worst-case errors of two estimators of a coin's probability of heads
> n_flips <- 1:100
> fraction_error <- 1 / (4 * n_flips)
> second_error <- 1 / (4 * (sqrt(n_flips) + 1)^2)
> old_par <- par(mar = c(4, 5.5, 2.5, 1), las = 1)
> plot(
>   x = n_flips,
>   y = fraction_error,
>   type = "l",
>   log = "y",
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00",
>   ylim = c(0.0015, 0.3),
>   yaxt = "n",
>   xlab = "Number of flips",
>   ylab = ""
> )
> lines(x = n_flips, y = second_error, lwd = 2, col = "#0072B2")
> error_ticks <- c(0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2)
> axis(side = 2, at = error_ticks, labels = error_ticks)
> title(ylab = "Worst-case mean squared error", line = 4)
> points(x = 16, y = second_error[16], pch = 19, col = "#0072B2")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(2, 1),
>   col = c("#D55E00", "#0072B2"),
>   legend = c("fraction of heads", "second estimator")
> )
> par(old_par)
> ```
>
> [![Two falling curves of worst-case mean squared error against the number of flips, from 1 to 100, on a logarithmic vertical axis. The dashed curve for the fraction of heads starts at 0.25 and ends at 0.0025. The solid curve for the second estimator starts at 0.0625, stays lower, and ends at about 0.002. The curves come closer together as the number of flips grows.](minimax-lower-bounds_files/figure-html/minimax-risk-1.svg)](minimax-lower-bounds_files/figure-html/minimax-risk-1.svg "Figure 3: The worst-case mean squared error of the two estimators in Example 2. Each curve is an upper bound on the minimax risk. The dot marks 16 flips.")
>
> Figure 3: The [worst-case mean squared error](#def-worst-case-mse) of the two [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator) in [Example 2](#exm-worst-case-mse). Each curve is an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [minimax risk](#def-minimax-risk). The dot marks $16$ flips.
>
> A [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is harder to find, because it must hold for every estimator. The rest of this page proves lower bounds.
>
> For this problem, the [minimax risk](#def-minimax-risk) is known, and it is equal to the upper bound ([Wikipedia contributors 2026](#ref-wikipedia_minimax_estimator)). For most problems it is not known, and the methods below still give a lower bound.

# 3 Two values of the parameter

> **NOTE:**
>
> **Lemma 1 (An accurate estimator gives an accurate guess)**  
>
> Let $\theta_1, \ldots, \theta_m$ be values in the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$. Suppose that the [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) $\mathopen{}\left\lVert\theta_x - \theta_z\right\rVert\mathclose{}$ between every two of them is at least a positive number $\Delta$. Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$, and given $X = x$, let the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ be computed from $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from $p_{\theta_x}$. Let $\hat{X}$ be the number of the value nearest to $\hat{\theta}$, or the smallest such number if there is a tie. The average [mean squared error](#def-mse-parameter-value) of the estimator is at least $\Delta^2 / 4$ times the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\Pr\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}$ that this [guess](fano-inequality.llms.md#def-guess) is wrong, and the [worst-case mean squared error](#def-worst-case-mse) is at least the average:
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> \ge \frac{1}{m}\sum_{x=1}^{m} {\operatorname{MSE}_{\theta_x}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> \ge \frac{\Delta^2}{4} {\Pr\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. The [worst-case mean squared error](#def-worst-case-mse) is at least each of the $m$ values ${\operatorname{MSE}_{\theta_x}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}$, so it is at least their average. This fact proves the first [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).
>
> For the second, suppose that the true number is $X = x$, and that the [guess](fano-inequality.llms.md#def-guess) is a different number $\hat{X} = z$. Then
>
> $$\begin{aligned}
> \Delta
> &\le \mathopen{}\left\lVert\theta_x - \theta_z\right\rVert\mathclose{} && \text{(distance between two of the values)} \\
> &\le \mathopen{}\left\lVert\theta_x - \hat{\theta}\right\rVert\mathclose{} + \mathopen{}\left\lVert\hat{\theta}- \theta_z\right\rVert\mathclose{} && \text{(triangle inequality)} \\
> &\le 2 \mathopen{}\left\lVert\hat{\theta}- \theta_x\right\rVert\mathclose{}. && \text{(} \theta_z \text{ is at least as near as } \theta_x \text{)}
> \end{aligned}
> \tag{9}$$
>
> The second step is the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality). So whenever the guess is wrong, ${\mathopen{}\left\lVert\hat{\theta}- \theta_x\right\rVert\mathclose{}}^2$ is at least $\Delta^2 / 4$. Taking the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation),
>
> $${\operatorname{MSE}_{\theta_x}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge \frac{\Delta^2}{4} {{\Pr\mathopen{}\left(\hat{X} \ne x \mid X = x\right)\mathclose{}}}.
> \tag{10}$$
>
> The average of the right side over $x$ is $\tfrac{\Delta^2}{4} {\Pr\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 4 (Guessing which of two coins from an estimate)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta_1 = 0.5$ or $\theta_2 = 0.6$, so $\Delta= 0.1$. Suppose that the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is $\hat{\theta}= 0.57$. The nearest value is $0.6$, so the [guess](fano-inequality.llms.md#def-guess) is $\hat{X} = 2$. If that guess is wrong, the estimate is $0.07$ away from the true value $0.5$, which is more than $\Delta/ 2 = 0.05$.

> **NOTE:**
>
> **Theorem 1 (Le Cam’s method: the minimax risk is large if two similar distributions have distant parameters)**  
>
> Let $\theta_1$ and $\theta_2$ be two values in the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$, at a [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) $\mathopen{}\left\lVert\theta_1 - \theta_2\right\rVert\mathclose{}$ of at least a positive number $\Delta$. Suppose that every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $p_{\theta_1}$ also has positive probability under $p_{\theta_2}$. With the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat), every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ from $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) has average [mean squared error](#def-mse-parameter-value)
>
> $$\begin{aligned}
> &\tfrac{1}{2} {\operatorname{MSE}_{\theta_1}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} + \tfrac{1}{2} {\operatorname{MSE}_{\theta_2}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \\
> &\quad \ge \frac{\Delta^2}{8} \mathopen{}\left(1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta_1} \,\Vert\, p_{\theta_2}\right)\mathclose{}}}\right)\mathclose{}.
> \end{aligned}
> \tag{11}$$
>
> The [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}}$ is at least the right side too.

> **NOTE:**
>
> *Proof*. Apply [Lemma 1](#lem-estimate-to-guess) with $m = 2$. The [guess](fano-inequality.llms.md#def-guess) $\hat{X}$ depends only on the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), so it is a [test between](testing-two-distributions.llms.md#def-two-distribution-test) the $n$-fold products of $p_{\theta_1}$ and $p_{\theta_2}$. We call this [test](testing-two-distributions.llms.md#def-two-distribution-test) $\Psi$. It chooses the first [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) when $\hat{X} = 1$, and the second one when $\hat{X} = 2$. Each value of $X$ has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2}$, so the guess is wrong with half of the [total error](testing-two-distributions.llms.md#def-total-testing-error) of this test:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}
> &= \tfrac{1}{2} {{\operatorname{err}_{{p_{\theta_1}^{\otimes n}}, {p_{\theta_2}^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}} && \text{(average over } X \text{)} \\
> &\ge \tfrac{1}{2} \mathopen{}\left(1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta_1} \,\Vert\, p_{\theta_2}\right)\mathclose{}}}\right)\mathclose{}. && \text{(a small divergence)}
> \end{aligned}
> \tag{12}$$
>
> The second step is the [lower bound on the total error of a test from many observations](testing-two-distributions.llms.md#thm-testing-sample-size). With the factor $\Delta^2 / 4$ from [Lemma 1](#lem-estimate-to-guess), we get [Equation 11](#eq-le-cam). The [worst-case mean squared error](#def-worst-case-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is at least the average on the left, so the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) over estimators is at least the right side.

> **NOTE:**
>
> **Example 5 (Two coins and 25 flips)**  
>
> Suppose that a coin may land heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$. So $\Delta= 0.1$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the second coin from the first is $0.0204$ [nats](entropy.llms.md#def-nat). For $25$ flips, the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 1](#thm-le-cam) is
>
> $$\frac{0.1^2}{8} {\mathopen{}\left(1 - \sqrt{\tfrac{25}{2} \cdot 0.0204}\right)\mathclose{}} \approx 0.00062. \tag{13}$$
>
> The average of $25$ flips, with heads counted as $1$ and tails as $0$, has [mean squared error](#def-mse-parameter-value) $0.5 \cdot 0.5 / 25 = 0.01$ for the fair coin.

> **NOTE:**
>
> **Corollary 1 (The minimax risk of a coin is between two multiples of one over the number of flips)** A coin with any [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads is flipped $n$ times, where $n$ is at least $3$. The [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}}$ is between two multiples of $1 / n$:
>
> $$\frac{3}{256} \cdot\frac{1}{n}
> \le {{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}} \le
> \frac{1}{4} \cdot\frac{1}{n}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) is the [worst-case mean squared error](#def-worst-case-mse) of the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) in [Example 2](#exm-worst-case-mse).
>
> For the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), we apply [Theorem 1](#thm-le-cam) to $\theta_1 = \tfrac{1}{2}$ and $\theta_2 = \tfrac{1}{2} + \Delta$ with
>
> $$\Delta= \sqrt{\frac{3}{16 n}}.
> \tag{15}$$
>
> This $\Delta$ is at most $\tfrac{1}{4}$, because $n$ is at least $3$. So both coins show heads and tails with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), as [Theorem 1](#thm-le-cam) requires, and [the divergence between the two coins](testing-two-distributions.llms.md#exr-kl-divergence-small-bias) is at most $\tfrac{8}{3} \Delta^2$ [nats](entropy.llms.md#def-nat). Then
>
> $$\begin{aligned}
> \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta_1} \,\Vert\, p_{\theta_2}\right)\mathclose{}}}
> &\le \sqrt{\tfrac{n}{2} \cdot\tfrac{8}{3} \Delta^2} && \text{(divergence between the coins)} \\
> &= \sqrt{\tfrac{4 n}{3} \Delta^2} && \text{(multiply)} \\
> &= \sqrt{\tfrac{1}{4}} = \tfrac{1}{2}, && \text{(} \Delta^2 = 3 / (16 n) \text{)}
> \end{aligned}
> \tag{16}$$
>
> and the right side of [Equation 11](#eq-le-cam) is at least
>
> $$\frac{\Delta^2}{8} \mathopen{}\left(1 - \tfrac{1}{2}\right)\mathclose{} = \frac{\Delta^2}{16} = \frac{3}{256 n}.
> \tag{17}$$

> **NOTE:**
>
> **Example 6 (Accuracy that no estimator can beat)** [Figure 4](#fig-coin-minimax-risk) shows both sides of [Corollary 1](#cor-coin-minimax-risk) as errors on the scale of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, by taking [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root). With $n= 100$ flips, the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) has a [root mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-rmse) of at most $\sqrt{1 / 400} = 0.05$. Every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has a root mean squared error of at least $\sqrt{3 / 25600} \approx 0.011$ for some coin. Both numbers are halved when the number of flips is multiplied by $4$. So the [worst-case mean squared error](#def-worst-case-mse) of the fraction of heads falls as fast as that of any estimator, apart from a constant factor.
>
> Show code
>
> ``` downlit
> # worst-case root mean squared error: fraction of heads, and the lower bound
> n_flips <- 10^seq(log10(3), 4, length.out = 200)
> rmse_fraction <- sqrt(1 / (4 * n_flips))
> rmse_bound <- sqrt(3 / (256 * n_flips))
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = n_flips,
>   y = rmse_fraction,
>   type = "n",
>   log = "xy",
>   xaxt = "n",
>   yaxt = "n",
>   ylim = c(0.001, 0.3),
>   xlab = "Number of flips",
>   ylab = ""
> )
> title(ylab = "Root mean squared error", line = 3.8)
> ticks <- c(3, 10, 100, 1000, 10000)
> axis(
>   side = 1,
>   at = ticks,
>   labels = format(ticks, scientific = FALSE, trim = TRUE)
> )
> axis(side = 2, at = c(0.001, 0.01, 0.1), labels = c("0.001", "0.01", "0.1"))
> polygon(
>   x = c(n_flips, rev(n_flips)),
>   y = c(rmse_fraction, rev(rmse_bound)),
>   col = "#DDDDDD",
>   border = NA
> )
> lines(x = n_flips, y = rmse_fraction, lwd = 2, col = "#0072B2")
> lines(x = n_flips, y = rmse_bound, lwd = 2, lty = 2, col = "#D55E00")
> box()
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("fraction of heads", "lower bound")
> )
> par(old_par)
> ```
>
> [![](minimax-lower-bounds_files/figure-html/coin-minimax-risk-1.svg)](minimax-lower-bounds_files/figure-html/coin-minimax-risk-1.svg "Figure 4: Square roots of the worst-case mean squared error of the fraction of heads and of the lower bound on the minimax risk. The square root of the minimax risk is in the shaded region.")
>
> Figure 4: [Square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the [worst-case mean squared error](#def-worst-case-mse) of the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) and of the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [minimax risk](#def-minimax-risk). The square root of the minimax risk is in the shaded region.

# 4 Many values of the parameter

> **NOTE:**
>
> **Theorem 2 (Fano’s method: the minimax risk is large if many similar distributions have distant parameters)**  
>
> Let $\theta_1, \ldots, \theta_m$ be values in the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$, where $m$ is at least $2$. Suppose that the [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) $\mathopen{}\left\lVert\theta_x - \theta_z\right\rVert\mathclose{}$ between every two of them is at least a positive number $\Delta$. Suppose that $p_{\theta_1}, \ldots, p_{\theta_m}$ give positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to the same [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and that every [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta_x} \,\Vert\, p_{\theta_z}\right)\mathclose{}}$ is at most $d$ [bits](entropy.llms.md#def-bit). The [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}}$ is at least $\Delta^2 / 4$ times the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [error probability of a guess](fano-inequality.llms.md#def-guess-error) in [Equation 19](#eq-fano-minimax-guess):
>
> $${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}} \ge \frac{\Delta^2}{4} \mathopen{}\left(1 - \frac{nd + 1}{\log_2 m}\right)\mathclose{}.
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Let $\hat{\theta}$ be an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), and let $\hat{X}$ be the number of the nearest value, as in [Lemma 1](#lem-estimate-to-guess). It is a [guess](fano-inequality.llms.md#def-guess) of $X$ from $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), so [Fano’s inequality for many observations](fano-inequality.llms.md#thm-fano-observations) says that
>
> $${\Pr\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}} \ge 1 - \frac{nd + 1}{\log_2 m}.
> \tag{19}$$
>
> By [Lemma 1](#lem-estimate-to-guess), the [worst-case mean squared error](#def-worst-case-mse) of $\hat{\theta}$ is at least $\Delta^2 / 4$ times the left side. The right side of [Equation 18](#eq-fano-minimax) does not depend on the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), so it is also a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) over estimators.

> **NOTE:**
>
> **Example 7 (Estimating the success probabilities of 1024 treatments)**  
>
> One of $m = 1024$ treatments works with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, and the others work with probability $0.5$. We do not know which treatment is the better one. In each round, every treatment is tried on one new patient, and all the results are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). The parameter is the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of the $1024$ success probabilities, so the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) has $1024$ values. Two of them differ by $0.1$ in two of the probabilities, so their squared [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) is $\Delta^2 = 2 \times 0.1^2 = 0.02$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between any two is $d \approx 0.0585$ [bits](entropy.llms.md#def-bit), as for [one biased coin among many](fano-inequality.llms.md#exm-fano-sample-size). Every result of a round has positive probability for each of the $1024$ values, as [Theorem 2](#thm-fano-minimax) requires.
>
> After $n= 50$ rounds, [Theorem 2](#thm-fano-minimax) gives
>
> $${{R^{*}_{50}}\mathopen{}\left(\Theta\right)\mathclose{}}
> \ge \frac{0.02}{4} \mathopen{}\left(1 - \frac{50 \times 0.0585 + 1}{10}\right)\mathclose{}
> \approx 0.0030.
> \tag{20}$$
>
> For two of the $1024$ values, [Theorem 1](#thm-le-cam) gives a negative [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). Their divergence is about $0.0405$ [nats](entropy.llms.md#def-nat), and the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) in [Equation 11](#eq-le-cam) is $\sqrt{25 \times 0.0405} \approx 1.01$. The lower bound from [Theorem 2](#thm-fano-minimax) is positive because it uses all $1024$ values.

# 5 Many components of the parameter

> **NOTE:**
>
> **Theorem 3 (Assouad’s method: with many components, the lower bounds for the components add up)**  
>
> For each list $v = (v_1, \ldots, v_k)$ of zeros and ones, let $\theta_v$ be a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $k$ numbers in the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) $\Theta$. Suppose that component $j$ of $\theta_v$ depends only on $v_j$, and that its two values differ by at least $\Delta> 0$. Suppose that all the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p_{\theta_v}$ give positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to the same [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and that the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta_v} \,\Vert\, p_{\theta_w}\right)\mathclose{}}$ is at most $d$ [nats](entropy.llms.md#def-nat) whenever $w$ is $v$ with one $0$ changed to $1$. The [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}}$ is at least $k$ times the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) that [Theorem 1](#thm-le-cam) gives for one component:
>
> $${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}} \ge \frac{k \Delta^2}{8} \mathopen{}\left(1 - \sqrt{\tfrac{nd}{2}}\right)\mathclose{}.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Let $\hat{\theta}$ be an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator). Let $\hat{\theta}_j$ be component $j$ of $\hat{\theta}$, and let $\theta_{v, j}$ be component $j$ of $\theta_v$. There are $2^k$ lists $v$, and the [worst-case mean squared error](#def-worst-case-mse) is at least the average over them:
>
> $$\begin{aligned}
> {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> &\ge \frac{1}{2^k} \sum_v {\operatorname{MSE}_{\theta_v}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} && \text{(largest is at least the average)} \\
> &= \frac{1}{2^k} \sum_v \sum_{j=1}^{k} {\mathbb{E}_{\theta_v}\mathopen{}\left[{\mathopen{}\left(\hat{\theta}_j - \theta_{v, j}\right)\mathclose{}}^2\right]\mathclose{}} && \text{(squared distance is a sum)} \\
> &= \sum_{j=1}^{k} \frac{1}{2^k} \sum_v {\mathbb{E}_{\theta_v}\mathopen{}\left[{\mathopen{}\left(\hat{\theta}_j - \theta_{v, j}\right)\mathclose{}}^2\right]\mathclose{}}. && \text{(exchange the sums)}
> \end{aligned}
> \tag{22}$$
>
> Now we fix a component $j$. We divide the $2^k$ lists into $2^{k - 1}$ [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(v, w)$. The list $v$ has a zero at position $j$, and $w$ is $v$ with that zero changed to a one. Within a pair, $p_{\theta_v}$ and $p_{\theta_w}$ are two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) with different numbers $\theta_{v, j}$ and $\theta_{w, j}$ as their parameters, and $\hat{\theta}_j$ is an estimator of that number. So we apply [Theorem 1](#thm-le-cam) with these two numbers as the [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space). The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the two distributions is at most $d$, so
>
> $$\tfrac{1}{2} {\mathbb{E}_{\theta_v}\mathopen{}\left[{\mathopen{}\left(\hat{\theta}_j - \theta_{v, j}\right)\mathclose{}}^2\right]\mathclose{}}
> + \tfrac{1}{2} {\mathbb{E}_{\theta_w}\mathopen{}\left[{\mathopen{}\left(\hat{\theta}_j - \theta_{w, j}\right)\mathclose{}}^2\right]\mathclose{}}
> \ge \frac{\Delta^2}{8} \mathopen{}\left(1 - \sqrt{\tfrac{nd}{2}}\right)\mathclose{}.
> \tag{23}$$
>
> The average over all $2^k$ lists is the average of the left side over the $2^{k - 1}$ pairs, so it has the same [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). Adding these $k$ lower bounds gives the right side of [Equation 21](#eq-assouad). It does not depend on the estimator, so it is also a lower bound on the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum).

> **NOTE:**
>
> **Example 8 (Ten coins, each flipped 25 times)**  
>
> Take ten coins like the one in [Example 5](#exm-le-cam): each lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$. One [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is a flip of every coin, and the ten flips are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). Changing one coin from $0.5$ to $0.6$ gives a [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $0.0204$ [nats](entropy.llms.md#def-nat), because the flips are independent and the other nine coins stay the same. For $25$ observations, the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 3](#thm-assouad) is ten times the one for a single coin:
>
> $$10 \cdot 0.00062 = 0.0062. \tag{24}$$

> **NOTE:**
>
> **Corollary 2 (The minimax risk for many coins is between two multiples of the number of coins over the number of flips)**  
>
> Suppose that $k$ coins have any [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads. In each of $n$ rounds, every coin is flipped once, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. The number of rounds $n$ is at least $3$. The [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}^k\right)\mathclose{}}$ for the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of the $k$ probabilities is between two multiples of $k / n$:
>
> $$\frac{3}{256} \cdot\frac{k}{n}
> \le {{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}^k\right)\mathclose{}} \le
> \frac{1}{4} \cdot\frac{k}{n}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. For the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound), we [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) each [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) by the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of its coin. The [mean squared error](#def-mse-parameter-value) is the sum over the coins, and each term is at most $\tfrac{1}{4 n}$ by [Example 2](#exm-worst-case-mse).
>
> For the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), let component $j$ of $\theta_v$ be $\tfrac{1}{2} + v_j \Delta$, with the same $\Delta= \sqrt{3 / (16 n)} \le \tfrac{1}{4}$ as in [Corollary 1](#cor-coin-minimax-risk). These probabilities are between $\tfrac{1}{2}$ and $\tfrac{3}{4}$, so every result of a round has positive probability, as [Theorem 3](#thm-assouad) requires. If $w$ is $v$ with one $0$ changed to $1$, then the two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of a round differ only in one coin. The factors of the other coins cancel in $p_{\theta_v} / p_{\theta_w}$, so the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is the one between a fair coin and a coin with probability $\tfrac{1}{2} + \Delta$ of heads, which is at most $\tfrac{8}{3} \Delta^2$ [nats](entropy.llms.md#def-nat). As in [Equation 16](#eq-coin-minimax-risk-root), the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) in [Theorem 3](#thm-assouad) is at most $\tfrac{1}{2}$, so the right side of [Equation 21](#eq-assouad) is at least $k \Delta^2 / 16 = \tfrac{3 k}{256 n}$.

> **NOTE:**
>
> **Example 9 (The success probabilities of 20 treatments)**  
>
> A trial gives each of $k = 20$ treatments to its own group of $n= 100$ patients, and all the results are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). We [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the $20$ success [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) by the $20$ observed fractions of successes. The [mean squared error](#def-mse-parameter-value) for the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $20$ probabilities is at most $20 / 400 = 0.05$. By [Corollary 2](#cor-many-coins-minimax-risk), every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has a mean squared error of at least $\tfrac{3 \times 20}{256 \times 100} \approx 0.0023$ for some list of success probabilities. With $40$ treatments, twice as many patients per treatment are needed to keep both numbers the same.

# 6 The three methods together

> **NOTE:**
>
> *Remark 1* (Choosing among the three methods).
>
> - [Le Cam’s method](#thm-le-cam) compares two values of the parameter. It is the simplest, and it often suffices when the parameter is one number.
> - [Fano’s method](#thm-fano-minimax) compares many values. It is useful when the difficulty is to find which one of many possibilities is true.
> - [Assouad’s method](#thm-assouad) changes one component at a time. It is useful when every entry of a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) is unknown.
>
> In each method, we choose the [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) $\Delta$. A large $\Delta$ makes the [squared error](https://morrison-lab.github.io/pds/loss-risk.html#def-squared-error-loss) of each wrong [guess](fano-inequality.llms.md#def-guess) larger, and it also makes the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) differ more, so wrong guesses are less frequent. [Exercise 2](#exr-le-cam-separation) finds the best choice for one coin.

> **NOTE:**
>
> **Exercise 1 (Imaginary flips can make the error the same for every coin)** The second [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) in [Example 2](#exm-worst-case-mse) is computed from the number of heads $H$ in $n$ flips:
>
> $$\hat{\theta}= \frac{H + \sqrt{n} / 2}{n+ \sqrt{n}}.
> \tag{26}$$
>
> Show that for every [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $\theta$, its [mean squared error](#def-mse-parameter-value) ${\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}$ is $\tfrac{1}{4 \mathopen{}\left(\sqrt{n} + 1\right)\mathclose{}^2}$.

> **NOTE:**
>
> *Solution 1*.
>
> We rewrite the difference $\hat{\theta}- \theta$ as a sum of two terms over one [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator):
>
> $$\begin{aligned}
> \hat{\theta}- \theta
> &= \frac{H + \sqrt{n} / 2 - \mathopen{}\left(n+ \sqrt{n}\right)\mathclose{} \theta}{n+ \sqrt{n}} && \text{(common denominator)} \\
> &= \frac{{\mathopen{}\left(H - n\theta\right)\mathclose{}} + \sqrt{n} {\mathopen{}\left(\tfrac{1}{2} - \theta\right)\mathclose{}}}{n+ \sqrt{n}}. && \text{(group the terms)}
> \end{aligned}
> \tag{27}$$
>
> The number of heads $H$ is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial), with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $n\theta$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $n\theta(1 - \theta)$. So the first term of the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) has mean $0$. The second term is a constant, so the product of the two terms has mean $0$ too:
>
> $$\begin{aligned}
> {\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> &= \frac{{\mathbb{E}_{\theta}\mathopen{}\left[{\mathopen{}\left(H - n\theta\right)\mathclose{}}^2\right]\mathclose{}} + n{\mathopen{}\left(\tfrac{1}{2} - \theta\right)\mathclose{}}^2}{\mathopen{}\left(n+ \sqrt{n}\right)\mathclose{}^2} && \text{(square, and take the mean)} \\
> &= \frac{n\theta(1 - \theta) + n{\mathopen{}\left(\tfrac{1}{2} - \theta\right)\mathclose{}}^2}{\mathopen{}\left(n+ \sqrt{n}\right)\mathclose{}^2} && \text{(variance of } H \text{)} \\
> &= \frac{n\mathopen{}\left(\theta- \theta^2 + \tfrac{1}{4} - \theta+ \theta^2\right)\mathclose{}}{\mathopen{}\left(n+ \sqrt{n}\right)\mathclose{}^2} && \text{(expand)} \\
> &= \frac{n/ 4}{\mathopen{}\left(n+ \sqrt{n}\right)\mathclose{}^2} && \text{(cancel)} \\
> &= \frac{n/ 4}{n\mathopen{}\left(\sqrt{n} + 1\right)\mathclose{}^2} && \text{(factor out } \sqrt{n} \text{)} \\
> &= \frac{1}{4 \mathopen{}\left(\sqrt{n} + 1\right)\mathclose{}^2}. && \text{(cancel } n\text{)}
> \end{aligned}
> \tag{28}$$

> **NOTE:**
>
> **Exercise 2 (The best distance for Le Cam’s method)** Let $\Delta$ be a positive number that is at most $\tfrac{1}{4}$, and suppose that the coin is flipped at least $6$ times. In the proof of [Corollary 1](#cor-coin-minimax-risk), the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) from [Theorem 1](#thm-le-cam) is at least
>
> $$\frac{\Delta^2}{8} \mathopen{}\left(1 - \Delta\sqrt{\tfrac{4 n}{3}}\right)\mathclose{}.
> \tag{29}$$
>
> Find the largest lower bound that [Equation 29](#eq-exr-le-cam-separation) gives.

> **NOTE:**
>
> *Solution 2*.
>
> Let $c = \sqrt{4 n/ 3}$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\Delta^2 \mathopen{}\left(1 - c \Delta\right)\mathclose{} = \Delta^2 - c \Delta^3$ is
>
> $$2 \Delta- 3 c \Delta^2 = \Delta\mathopen{}\left(2 - 3 c \Delta\right)\mathclose{}.
> \tag{30}$$
>
> It is positive for $\Delta< \tfrac{2}{3 c}$ and negative for $\Delta> \tfrac{2}{3 c}$, so the largest value is at
>
> $$\Delta= \frac{2}{3 c} = \frac{2}{3} \sqrt{\frac{3}{4 n}} = \frac{1}{\sqrt{3 n}}.
> \tag{31}$$
>
> For at least $6$ flips, this $\Delta$ is at most $1 / \sqrt{18} \approx 0.236$, which is less than $\tfrac{1}{4}$. There $c \Delta= \tfrac{2}{3}$, so the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is
>
> $$\frac{1}{8} \cdot\frac{1}{3 n} \mathopen{}\left(1 - \tfrac{2}{3}\right)\mathclose{} = \frac{1}{72 n}.
> \tag{32}$$
>
> It is a little larger than $\tfrac{3}{256 n}$, because $\tfrac{1}{72} \approx 0.0139$ and $\tfrac{3}{256} \approx 0.0117$.

> **NOTE:**
>
> **Exercise 3 (Changing which treatment is better changes the distribution a little)**  
>
> As in [Example 7](#exm-fano-minimax), one of $m$ treatments works with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2} + \varepsilon$, and the others work with probability $\tfrac{1}{2}$. The number $\varepsilon$ is positive and at most $\tfrac{1}{4}$. Each round tries every treatment on one new patient, and the results are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). Let $p_x$ be the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the results of a round if treatment $x$ is the better one.
>
> Show that ${{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}$ is at most $12 \varepsilon^2$ [bits](entropy.llms.md#def-bit) for every two treatments $x$ and $z$.

> **NOTE:**
>
> *Solution 3*.
>
> The results of the treatments are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is a sum with one term for each treatment. The term is zero for every treatment other than $x$ and $z$, because its results have the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) under $p_x$ and $p_z$. Treatment $x$ adds the divergence from a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2} + \varepsilon$ to a fair coin, and treatment $z$ adds the divergence in the other order. In [nats](entropy.llms.md#def-nat), these two terms are
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}
> &= \mathopen{}\left(\tfrac{1}{2} + \varepsilon\right)\mathclose{} {\ln\mathopen{}\left(\frac{1/2 + \varepsilon}{1/2}\right)\mathclose{}} + \mathopen{}\left(\tfrac{1}{2} - \varepsilon\right)\mathclose{} {\ln\mathopen{}\left(\frac{1/2 - \varepsilon}{1/2}\right)\mathclose{}} \\
> &\quad + \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1/2}{1/2 + \varepsilon}\right)\mathclose{}} + \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1/2}{1/2 - \varepsilon}\right)\mathclose{}}. && \text{(definition)}
> \end{aligned}
> \tag{33}$$
>
> The [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in the second line are the negatives of those in the first, so
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}
> &= \varepsilon{\ln\mathopen{}\left(\frac{1/2 + \varepsilon}{1/2}\right)\mathclose{}} - \varepsilon{\ln\mathopen{}\left(\frac{1/2 - \varepsilon}{1/2}\right)\mathclose{}} && \text{(collect the terms)} \\
> &= \varepsilon{\ln\mathopen{}\left(\frac{1 + 2 \varepsilon}{1 - 2 \varepsilon}\right)\mathclose{}} && \text{(difference of logarithms)} \\
> &\le \varepsilon\mathopen{}\left(\frac{1 + 2 \varepsilon}{1 - 2 \varepsilon} - 1\right)\mathclose{} && \text{(} \ln t \le t - 1 \text{)} \\
> &= \frac{4 \varepsilon^2}{1 - 2 \varepsilon} && \text{(common denominator)} \\
> &\le 8 \varepsilon^2. && \text{(} \varepsilon\text{ is at most } \tfrac{1}{4} \text{)}
> \end{aligned}
> \tag{34}$$
>
> One nat is less than $1.5$ [bits](entropy.llms.md#def-bit), so $8 \varepsilon^2$ nats are less than $12 \varepsilon^2$ bits.

> **NOTE:**
>
> **Exercise 4 (The minimax risk grows at least like the logarithm of the number of treatments)**  
>
> In [Exercise 3](#exr-one-better-divergence), suppose that $\varepsilon$ is also unknown: it can be any positive number that is at most $\tfrac{1}{4}$. Let $\Theta$ be the set of all such [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $m$ success [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). There are at least $16$ treatments, and the number of rounds $n$ is at least $\log_2 m$.
>
> Show that the [minimax risk](#def-minimax-risk) ${{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}}$ is at least $\tfrac{\log_2 m}{192 n}$.

> **NOTE:**
>
> *Solution 4*.
>
> We use the $m$ [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) for one value of $\varepsilon$. Two of them differ by $\varepsilon$ in two of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so their squared [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance) is $\Delta^2 = 2 \varepsilon^2$. We choose $\varepsilon^2 = \tfrac{\log_2 m}{24 n}$. Because $n$ is at least $\log_2 m$, $\varepsilon^2$ is at most $\tfrac{1}{24}$, which is less than $\tfrac{1}{16}$, so $\varepsilon$ is less than $\tfrac{1}{4}$. By [Exercise 3](#exr-one-better-divergence), the [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) are at most $d = 12 \varepsilon^2$ [bits](entropy.llms.md#def-bit), and $nd = \tfrac{1}{2} \log_2 m$. Every result of a round has positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) for each vector, so we can apply [Theorem 2](#thm-fano-minimax):
>
> $$\begin{aligned}
> {{R^{*}_{n}}\mathopen{}\left(\Theta\right)\mathclose{}}
> &\ge \frac{2 \varepsilon^2}{4} \mathopen{}\left(1 - \frac{nd + 1}{\log_2 m}\right)\mathclose{} && \text{(Fano's method)} \\
> &= \frac{\varepsilon^2}{2} \mathopen{}\left(\frac{1}{2} - \frac{1}{\log_2 m}\right)\mathclose{} && \text{(value of } nd \text{)} \\
> &\ge \frac{\varepsilon^2}{8} && \text{(} \log_2 m \ge 4 \text{)} \\
> &= \frac{\log_2 m}{192 n}. && \text{(value of } \varepsilon^2 \text{)}
> \end{aligned}
> \tag{35}$$
>
> Now suppose that we knew which treatment was the better one. The other success probabilities are known to be $\tfrac{1}{2}$, so we would [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) only one number. The fraction of successes of that treatment has a [mean squared error](#def-mse-parameter-value) of at most $\tfrac{1}{4 n}$, however many treatments there are. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) above is $\tfrac{\log_2 m}{48}$ times as large, and this factor is larger than any given number if there are enough treatments.

> **NOTE:**
>
> *Remark 2* (Sources, and more general forms). Chapter 9 of Duchi ([2026](#ref-duchi2026information)) covers the same three methods for [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) on any set and for other kinds of error. Its Proposition 9.2.1 is the source of [Lemma 1](#lem-estimate-to-guess), and its [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) (9.3.3) and Proposition 9.4.3 correspond to [Theorem 1](#thm-le-cam) and [Theorem 2](#thm-fano-minimax). Its [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 9.5.2 and the simpler form (9.5.3) correspond to [Theorem 3](#thm-assouad). Its Example 9.3.1 finds a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for one coin.
>
> A lower bound on the [minimax risk](#def-minimax-risk) is about the hardest value of the parameter, not about every value. The [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) that is always $\tfrac{1}{2}$ has no error for a fair coin, and it has a [worst-case mean squared error](#def-worst-case-mse) of $\tfrac{1}{4}$ over all coins.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 9.1–9.4](#ref-duchi2026information)): [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk), Le Cam’s method, and Fano’s method. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Wikipedia contributors. 2026. *Minimax Estimator — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Minimax_estimator>.

Back to top
