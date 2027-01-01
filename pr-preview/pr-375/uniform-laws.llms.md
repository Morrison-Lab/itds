# Uniform laws and M-estimation

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

The [concentration inequalities](concentration-inequalities.llms.md) say how far one [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) can be from its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation). An [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) often uses many sample means. For example, a [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) estimator compares the average [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) of every parameter value. This page [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) the largest of these errors, and then uses the bound for estimators that minimize an average [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function). The number of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) enters only through its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), which is a number of [nats](entropy.llms.md#def-nat). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are in [nats](entropy.llms.md#def-nat).

# 1 The largest deviation over a set of functions

> **NOTE:**
>
> **Definition 1 (Uniform deviation)**  
>
> Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) with the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$. Let $\mathcal{F}$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), each of which gives a number to each value of $X$. The **uniform deviation** ${\Delta_{n}}$ is the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) over $\mathcal{F}$ of the absolute difference between a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) and the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) that it [estimates](https://morrison-lab.github.io/sds/estimation.html#def-estimate):
>
> $${\Delta_{n}} \stackrel{\text{def}}{=}\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} {g\mathopen{}\left(X_{i}\right)\mathclose{}} - {\mathbb{E}\mathopen{}\left[{g\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}\right|\mathclose{}.
> \tag{1}$$
>
> We use only sets for which ${\Delta_{n}}$ is a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable).

> **NOTE:**
>
> **Example 1 (The empirical CDF)** For each number $s$, let $g_s$ be the function that is $1$ for values that are at most $s$ and $0$ for larger values. We say that $g_s$ switches at $s$. Let $\mathcal{F}$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of all of these [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function).
>
> The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g_s(X)$ is the [CDF](https://morrison-lab.github.io/pds/cumulative-distributions.html#def-cdf) of $X$ at $s$. The [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of $g_s(X_1), \ldots, g_s(X_{n})$ is the [empirical CDF](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-cdf) at $s$. So ${\Delta_{n}}$ is the largest vertical gap between the two curves in [Figure 1](#fig-uniform-deviation-cdf).
>
> Show code
>
> ``` downlit
> # largest gap between an empirical CDF and the CDF of the uniform distribution
> set.seed(20261225)
> n_obs <- 40
> values <- sort(runif(n = n_obs))
> gap_above <- seq_len(n_obs) / n_obs - values
> gap_below <- values - (seq_len(n_obs) - 1) / n_obs
> is_above <- max(gap_above) >= max(gap_below)
> widest <- if (is_above) which.max(gap_above) else which.max(gap_below)
> step_height <- if (is_above) widest / n_obs else (widest - 1) / n_obs
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = c(0, values, 1),
>   y = c(0, seq_len(n_obs), n_obs) / n_obs,
>   type = "s",
>   lwd = 2,
>   xlab = "Value",
>   ylab = "Cumulative probability"
> )
> abline(a = 0, b = 1, lwd = 2, lty = 2, col = "#0072B2")
> segments(
>   x0 = values[widest],
>   y0 = values[widest],
>   y1 = step_height,
>   lwd = 4,
>   col = "#D55E00"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = c(2, 2, 4),
>   lty = c(1, 2, 1),
>   col = c("black", "#0072B2", "#D55E00"),
>   legend = c("empirical CDF", "CDF", "largest gap")
> )
> par(old_par)
> ```
>
> [![](uniform-laws_files/figure-html/uniform-deviation-cdf-1.svg)](uniform-laws_files/figure-html/uniform-deviation-cdf-1.svg "Figure 1: The empirical CDF of 40 simulated observations from the uniform distribution on the interval from 0 to 1, and the CDF. The uniform deviation is the length of the vertical segment.")
>
> Figure 1: The [empirical CDF](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-cdf) of $40$ simulated [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from the [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform) on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $0$ to $1$, and the [CDF](https://morrison-lab.github.io/pds/cumulative-distributions.html#def-cdf). The [uniform deviation](#def-uniform-deviation) is the length of the vertical segment.

> **NOTE:**
>
> **Theorem 1 (A uniform deviation over finitely many functions is small with high probability)** Let $\mathcal{F}$ hold $K$ [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with values in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [uniform deviation](#def-uniform-deviation) is at least $t$ is at most $K$ times the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for one function:
>
> $${\Pr\mathopen{}\left({\Delta_{n}} \ge t\right)\mathclose{}} \le 2 K \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 nt^2}{w^2}\right\}\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. If ${\Delta_{n}} \ge t$, then at least one of the $K$ [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) has a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) at least $t$ from its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation). For one function, the [variance proxy](concentration-inequalities.llms.md#def-variance-proxy) of each term is $w^2 / 4$ by [the theorem on bounded variables](concentration-inequalities.llms.md#thm-bounded-variance-proxy). Then [the corollary for a sample mean](concentration-inequalities.llms.md#cor-sub-gaussian-mean) [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) by $2 \, {\operatorname{exp}\mathopen{}\left\{-2 nt^2 / w^2\right\}\mathclose{}}$. The [union bound](https://morrison-lab.github.io/sds/multiple-testing.html#thm-union-bound) adds these $K$ probabilities.

> **NOTE:**
>
> **Example 2 (The logarithm of the number of functions)**  
>
> Let the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) have values between $0$ and $1$. The right side of [Equation 2](#eq-finite-uniform-deviation) is $0.05$ for
>
> $$n= \frac{{\ln\mathopen{}\left(40 K\right)\mathclose{}}}{2 t^2}.
> \tag{3}$$
>
> For $t= 0.05$, one function needs $738$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) and a million functions need $3501$. The [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size grows with ${\ln\mathopen{}\left(K\right)\mathclose{}}$, the number of [nats](entropy.llms.md#def-nat) that name one function out of $K$.

> **NOTE:**
>
> **Theorem 2 (The uniform deviation is close to its mean)** Let the values of all the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in $\mathcal{F}$ be in one [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [uniform deviation](#def-uniform-deviation) is at least $t$ above its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is small:
>
> $${\Pr\mathopen{}\left({\Delta_{n}} - {\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}} \ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{2 nt^2}{w^2}\right\}\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Suppose that one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) changes. For each $g$ in $\mathcal{F}$, one term of the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) changes by at most $w$, so the sample mean changes by at most $w/ n$. The absolute difference in [Equation 1](#eq-uniform-deviation) then changes by at most $w/ n$ for every $g$, and so does its [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum). So ${\Delta_{n}}$ has [bounded differences](bounded-differences.llms.md#def-bounded-differences) with [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $w/ n$. The sum of the [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the $n$ bounds is $w^2 / n$. [McDiarmid’s inequality](bounded-differences.llms.md#thm-bounded-differences) gives [Equation 4](#eq-uniform-deviation-concentration).

> **NOTE:**
>
> **Example 3 (The same bound for every set of functions)**  
>
> Let the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) have values between $0$ and $1$, and let the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) have $n= 1000$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [uniform deviation](#def-uniform-deviation) is at least $0.05$ above its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is small:
>
> $${\Pr\mathopen{}\left({\Delta_{n}} - {\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}} \ge 0.05\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-2 \times 1000 \times 0.05^2\right\}\mathclose{}} = \text{e}^{-5} \approx 0.0067.
> \tag{5}$$
>
> This number is the same for one function and for [infinitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-infinite-set) functions. A larger [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of functions can have a larger mean uniform deviation, so we still need an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the mean.

# 2 Random signs

> **NOTE:**
>
> **Definition 2 (Rademacher complexity)**  
>
> Let $\varepsilon_{1}, \ldots, \varepsilon_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [random](https://morrison-lab.github.io/pds/notation.html#def-random) signs. Each is equal to $1$ or $-1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2}$. They are also independent of the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). The **Rademacher complexity** ${\mathfrak{R}_{n}}$ of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $\mathcal{F}$ of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is
>
> $${\mathfrak{R}_{n}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} \varepsilon_{i} {g\mathopen{}\left(X_{i}\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}}.
> \tag{6}$$
>
> It is large if some function in the set can match random signs well.

> **NOTE:**
>
> **Example 4 (One function and all functions)**  
>
> - Let $\mathcal{F}$ hold one function that is always $1$. Then ${\mathfrak{R}_{n}}$ is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of an average of $n$ [random](https://morrison-lab.github.io/pds/notation.html#def-random) signs. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the average is $1 / n$, so by [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) for the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), ${\mathfrak{R}_{n}} \le 1 / \sqrt{n}$.
> - Let $\mathcal{F}$ hold every function with values $1$ and $-1$, and let $X$ be a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv). Then the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are all different with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, so some function in the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) equals $\varepsilon_{i}$ at $X_{i}$ for every $i$. The average for this function is $1$, because each term is $\varepsilon_{i}^2 = 1$, so ${\mathfrak{R}_{n}} = 1$ for every $n$.

> **NOTE:**
>
> **Theorem 3 (The mean uniform deviation is at most twice the Rademacher complexity)** Let $\mathcal{F}$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with values in one [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [uniform deviation](#def-uniform-deviation) is at most twice the [Rademacher complexity](#def-rademacher-complexity):
>
> $${\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}} \le 2 {\mathfrak{R}_{n}}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Let $X'_1, \ldots, X'_{n}$ be a second [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) with the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). It is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the first sample. Given the first sample, ${\mathbb{E}\mathopen{}\left[{g\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$ is the [conditional expectation](https://morrison-lab.github.io/pds/expectation.html#def-cond-expectation) of the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of $g$ in the second sample. The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of a [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is at most the mean of the absolute value, and the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of a mean is at most the mean of the supremum. Then we take the mean over the first sample. By the [law of iterated expectations](https://morrison-lab.github.io/pds/fubini-tonelli.html#thm-lie),
>
> $${\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}}
> \le {\mathbb{E}\mathopen{}\left[\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} {\mathopen{}\left({g\mathopen{}\left(X_{i}\right)\mathclose{}} - {g\mathopen{}\left(X'_{i}\right)\mathclose{}}\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}}.
> \tag{8}$$
>
> If $X_{i}$ and $X'_{i}$ trade places, their [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) does not change and the difference changes its sign. So we can multiply each difference by a [random](https://morrison-lab.github.io/pds/notation.html#def-random) sign:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}}
> &\le {\mathbb{E}\mathopen{}\left[\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} \varepsilon_{i} {\mathopen{}\left({g\mathopen{}\left(X_{i}\right)\mathclose{}} - {g\mathopen{}\left(X'_{i}\right)\mathclose{}}\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}} \\
> &\le {\mathbb{E}\mathopen{}\left[\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} \varepsilon_{i} {g\mathopen{}\left(X_{i}\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[\sup_{g\in \mathcal{F}} \mathopen{}\left|\frac{1}{n}\sum_{i=1}^{n} \varepsilon_{i} {g\mathopen{}\left(X'_{i}\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}} \\
> &= 2 {\mathfrak{R}_{n}}.
> \end{aligned}
> \tag{9}$$
>
> For each function, the absolute value of a sum is at most the sum of the absolute values. The supremum of a sum is at most the sum of the suprema, and the [mean of a sum is the sum of the means](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation). These facts give the second step. The last step holds because the two samples have the same distribution.

> **NOTE:**
>
> **Lemma 1 (The largest of several sub-Gaussian variables is small on average)**  
>
> Let $Z_1, \ldots, Z_K$ have [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and [variance proxy](concentration-inequalities.llms.md#def-variance-proxy) ${\nu^2}$. They can depend on each other. The mean of their largest [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) grows slowly with $K$:
>
> $${\mathbb{E}\mathopen{}\left[\max_{k} \mathopen{}\left|Z_k\right|\mathclose{}\right]\mathclose{}} \le \sqrt{2 {\nu^2}{\ln\mathopen{}\left(2 K\right)\mathclose{}}}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. Let $\lambda> 0$. The [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), so [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) gives the first step. The number ${\operatorname{exp}\mathopen{}\left\{\lambda\mathopen{}\left|Z_k\right|\mathclose{}\right\}\mathclose{}}$ is the larger of ${\operatorname{exp}\mathopen{}\left\{\lambda Z_k\right\}\mathclose{}}$ and ${\operatorname{exp}\mathopen{}\left\{-\lambda Z_k\right\}\mathclose{}}$. The largest of positive numbers is at most their sum, which gives the second step. The third step uses the [variance proxy](concentration-inequalities.llms.md#def-variance-proxy):
>
> $$\begin{aligned}
> {\operatorname{exp}\mathopen{}\left\{\lambda{\mathbb{E}\mathopen{}\left[\max_{k} \mathopen{}\left|Z_k\right|\mathclose{}\right]\mathclose{}}\right\}\mathclose{}}
> &\le {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda\max_{k} \mathopen{}\left|Z_k\right|\mathclose{}\right\}\mathclose{}}\right]\mathclose{}} \\
> &\le {\sum_{k=1}^{K} \mathopen{}\left({\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda Z_k\right\}\mathclose{}}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{-\lambda Z_k\right\}\mathclose{}}\right]\mathclose{}}\right)\mathclose{}} \\
> &\le 2 K \, {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}.
> \end{aligned}
> \tag{11}$$
>
> We take [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) and multiply both sides by $1 / \lambda$:
>
> $${\mathbb{E}\mathopen{}\left[\max_{k} \mathopen{}\left|Z_k\right|\mathclose{}\right]\mathclose{}} \le \frac{{\ln\mathopen{}\left(2 K\right)\mathclose{}}}{\lambda} + \frac{\lambda{\nu^2}}{2}.
> \tag{12}$$
>
> For $\lambda= \sqrt{2 {\ln\mathopen{}\left(2 K\right)\mathclose{}} / {\nu^2}}$, each term on the right is $\sqrt{{\nu^2}{\ln\mathopen{}\left(2 K\right)\mathclose{}} / 2}$, so their sum is $\sqrt{2 {\nu^2}{\ln\mathopen{}\left(2 K\right)\mathclose{}}}$.

> **NOTE:**
>
> **Definition 3 (Value pattern)**  
>
> Let $x_1, \ldots, x_{n}$ be a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of values of $X$. The **value pattern** of a function $g$ on this list is the list of its values:
>
> $$\text{value pattern of } g\stackrel{\text{def}}{=}\mathopen{}\left({g\mathopen{}\left(x_1\right)\mathclose{}}, \ldots, {g\mathopen{}\left(x_{n}\right)\mathclose{}}\right)\mathclose{}.
> \tag{13}$$

> **NOTE:**
>
> **Example 5 (The value patterns of functions that switch from 1 to 0)**  
>
> Take the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of [Example 1](#exm-uniform-deviation-cdf) and the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $0.2, 0.5, 0.9$. The function that switches at $0.6$ has the [value pattern](#def-value-pattern) $1, 1, 0$. The other functions of the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) give only three more patterns:
>
> - $0, 0, 0$ if the function switches below $0.2$
> - $1, 0, 0$ if it switches at $0.2$ or above, but below $0.5$
> - $1, 1, 1$ if it switches at $0.9$ or above

> **NOTE:**
>
> **Theorem 4 (A set with few patterns has a small Rademacher complexity)**  
>
> Let the values of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in $\mathcal{F}$ be between $-1$ and $1$. Suppose that for every [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $x_1, \ldots, x_{n}$, the functions in $\mathcal{F}$ have at most $K$ different [value patterns](#def-value-pattern). The [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) can be infinite. Its [Rademacher complexity](#def-rademacher-complexity) is at most the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for $K$ functions:
>
> $${\mathfrak{R}_{n}} \le \sqrt{\frac{2 {\ln\mathopen{}\left(2 K\right)\mathclose{}}}{n}}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Fix the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). Each pattern gives one [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $\frac{1}{n}\sum_{i=1}^{n} \varepsilon_{i} {g\mathopen{}\left(X_{i}\right)\mathclose{}}$, so the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) is over at most $K$ variables. Each term $\varepsilon_{i} {g\mathopen{}\left(X_{i}\right)\mathclose{}} / n$ has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and is in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $2 / n$. By [the theorem on bounded variables](concentration-inequalities.llms.md#thm-bounded-variance-proxy), its [variance proxy](concentration-inequalities.llms.md#def-variance-proxy) is $\mathopen{}\left(2 / n\right)\mathclose{}^2 / 4 = 1 / n^2$. [Variance proxies add](concentration-inequalities.llms.md#thm-variance-proxy-sum), so the variance proxy of the average is $1 / n$. By [Lemma 1](#lem-maximum-sub-gaussian), the mean of the supremum over the signs is at most $\sqrt{2 {\ln\mathopen{}\left(2 K\right)\mathclose{}} / n}$. This [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is the same [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) observations, so it holds for the mean over the observations too.

> **NOTE:**
>
> **Corollary 1 (The empirical CDF is close to the CDF everywhere)** For the [uniform deviation](#def-uniform-deviation) in [Example 1](#exm-uniform-deviation-cdf), [Theorem 3](#thm-symmetrization) and [Theorem 4](#thm-few-patterns) give an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) that tends to $0$:
>
> $${\mathbb{E}\mathopen{}\left[{\Delta_{n}}\right]\mathclose{}} \le 2 \sqrt{\frac{2 {\ln\mathopen{}\left(2 n+ 2\right)\mathclose{}}}{n}}.
> \tag{15}$$
>
> For every positive number $t$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that ${\Delta_{n}} \ge t$ tends to $0$ as $n$ grows.

> **NOTE:**
>
> *Proof*. Put a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $n$ values in increasing order. A function in the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) is $1$ at the first values in this order and $0$ at the others. So its [value pattern](#def-value-pattern) depends only on the number of ones, which is between $0$ and $n$. There are at most $n+ 1$ patterns. [Theorem 4](#thm-few-patterns) with $n+ 1$ patterns and [Theorem 3](#thm-symmetrization) give [Equation 15](#eq-empirical-cdf-uniform).
>
> For large $n$ the right side is at most $t/ 2$. Then ${\Delta_{n}} \ge t$ only if ${\Delta_{n}}$ is at least $t/ 2$ above its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation). By [Theorem 2](#thm-uniform-deviation-concentration) with $w= 1$, this [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is at most ${\operatorname{exp}\mathopen{}\left\{-nt^2 / 2\right\}\mathclose{}}$, which tends to $0$.

> **NOTE:**
>
> **Example 6 (The empirical CDF of a thousand observations)**  
>
> For $n= 1000$, the right side of [Equation 15](#eq-empirical-cdf-uniform) is about $0.247$. In $10{,}000$ simulated [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) from a [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${\Delta_{n}}$ was about $0.027$. The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) is nine times too large. It holds for every distribution, and it falls almost as fast as $1 / \sqrt{n}$.

# 3 Covering numbers

> **NOTE:**
>
> **Definition 4 (Finite cover)**  
>
> Let $\delta$ be a positive number, and let $\mathcal{F}$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). Functions $g_1, \ldots, g_m$ are a **finite cover** of $\mathcal{F}$ at tolerance $\delta$ if every $g$ in $\mathcal{F}$ is within $\delta$ of one of them at every value of $X$:
>
> $$\sup_{x} \mathopen{}\left|{g\mathopen{}\left(x\right)\mathclose{}} - g_j(x)\right|\mathclose{} \le \delta\text{ for some } j \le m. \tag{16}$$

> **NOTE:**
>
> **Example 7 (Five lines that cover all the others)**  
>
> For each $\theta$ between $0$ and $1$, let $g_{\theta}(x) = \theta x$ for $x$ between $0$ and $1$. The [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with the [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $0.1$, $0.3$, $0.5$, $0.7$, and $0.9$ are a [finite cover](#def-finite-cover) at tolerance $0.1$. Every slope between $0$ and $1$ is within $0.1$ of one of these five, and two of the functions differ by at most the absolute difference of their slopes.

> **NOTE:**
>
> **Definition 5 (Covering number)**  
>
> Let $\delta$ be a positive number, and let $\mathcal{F}$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). The **covering number** ${N\mathopen{}\left(\delta\right)\mathclose{}}$ is the smallest size of a [finite cover](#def-finite-cover) of $\mathcal{F}$ at tolerance $\delta$:
>
> $${N\mathopen{}\left(\delta\right)\mathclose{}} \stackrel{\text{def}}{=}\min {\mathopen{}\left\{m : \text{some } m \text{ functions are a finite cover at tolerance } \delta\right\}\mathclose{}}.
> \tag{17}$$
>
> It is infinite if $\mathcal{F}$ has no finite cover at this tolerance.

> **NOTE:**
>
> **Definition 6 (Metric entropy)**  
>
> The **metric entropy** of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) at tolerance $\delta$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of its [covering number](#def-covering-number):
>
> $$\text{metric entropy at tolerance } \delta\stackrel{\text{def}}{=}{\ln\mathopen{}\left({N\mathopen{}\left(\delta\right)\mathclose{}}\right)\mathclose{}}.
> \tag{18}$$
>
> It is the number of [nats](entropy.llms.md#def-nat) that name one function of the cover, so it is the length of a description of any function in the set with an error of at most $\delta$.

> **NOTE:**
>
> **Example 8 (Lines through the origin)** Take all the lines of [Example 7](#exm-finite-cover). Two of these [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) differ most at $x= 1$, where they differ by the absolute difference of their [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope). So a function with slope $\theta_1$ covers the slopes within $\delta$ of $\theta_1$, which are an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $2 \delta$. No other function covers a wider interval of slopes, because its value at $x= 1$ is within $\delta$ of every slope that it covers. The slopes fill an interval of width $1$, so the [covering number](#def-covering-number) is $1 / (2 \delta)$ rounded up to an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers). [Figure 2](#fig-covering-number) shows its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), the [metric entropy](#def-metric-entropy).
>
> Show code
>
> ``` downlit
> # logarithm of the number of intervals of width 2 * tolerance that cover [0, 1]
> tolerance <- seq(from = 0.01, to = 0.6, by = 0.0005)
> covering_number <- ceiling(1 / (2 * tolerance))
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = tolerance,
>   y = log(covering_number),
>   type = "s",
>   lwd = 2,
>   xlab = "Tolerance",
>   ylab = "Metric entropy (nats)"
> )
> par(old_par)
> ```
>
> [![](uniform-laws_files/figure-html/covering-number-1.svg)](uniform-laws_files/figure-html/covering-number-1.svg "Figure 2: The metric entropy of the lines through the origin with slopes between 0 and 1.")
>
> Figure 2: The [metric entropy](#def-metric-entropy) of the lines through the origin with [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) between $0$ and $1$.

> **NOTE:**
>
> **Theorem 5 (With a finite cover, the uniform deviation is small for a large sample)** Let the values of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in $\mathcal{F}$ be between $0$ and $1$. Let $t$ be a positive number for which the [covering number](#def-covering-number) at tolerance $t/ 3$ is finite, and suppose that the values of the functions in some cover of this size are between $0$ and $1$. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [uniform deviation](#def-uniform-deviation) is at least $t$ is small for a large [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample):
>
> $${\Pr\mathopen{}\left({\Delta_{n}} \ge t\right)\mathclose{}} \le 2 \, {N\mathopen{}\left(\tfrac{t}{3}\right)\mathclose{}} \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 nt^2}{9}\right\}\mathclose{}}.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. Let $g$ be in $\mathcal{F}$, and let $g_j$ be a function of the cover within $t/ 3$ of $g$. If we replace $g$ by $g_j$, the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) changes by at most $t/ 3$ and the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) changes by at most $t/ 3$. The absolute difference between the sample mean and the mean then changes by at most $2 t/ 3$. So the [uniform deviation](#def-uniform-deviation) over $\mathcal{F}$ is at most $2 t/ 3$ more than the uniform deviation over the cover.
>
> Suppose that the uniform deviation over $\mathcal{F}$ is at least $t$. Then the uniform deviation over the cover is at least $t- 2 t/ 3 = t/ 3$. The cover is finite, so we apply [Theorem 1](#thm-finite-uniform-deviation) to it at $t/ 3$. The result is [Equation 19](#eq-covering-uniform-deviation).

> **NOTE:**
>
> **Example 9 (All the lines at once)**  
>
> Take the lines in [Example 8](#exm-covering-number). Let $t= 0.1$. The [covering number](#def-covering-number) at tolerance $t/ 3$ is $15$. The cover can use [slopes](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) between $0$ and $1$, so its values are between $0$ and $1$ too. For $n= 5000$, the right side of [Equation 19](#eq-covering-uniform-deviation) is
>
> $$2 \times 15 \times{\operatorname{exp}\mathopen{}\left\{-\frac{2 \times 5000 \times 0.1^2}{9}\right\}\mathclose{}} \approx 0.0004.
> \tag{20}$$

# 4 Estimators that minimize an average loss

> **NOTE:**
>
> **Definition 7 (M-estimator)**  
>
> Let ${L\mathopen{}\left(x, \theta\right)\mathclose{}}$ be the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of the parameter value $\theta$ for the [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x$, a number that is small if $\theta$ fits $x$ well. Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) observations with the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$. An **M-estimator** $\hat{\theta}$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the average loss of the observations, the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk):
>
> $${\hat{R}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \le {\hat{R}\mathopen{}\left(\theta\right)\mathclose{}} \text{ for every } \theta, \text{ where } {\hat{R}\mathopen{}\left(\theta\right)\mathclose{}} = \frac{1}{n}\sum_{i=1}^{n} {L\mathopen{}\left(X_{i}, \theta\right)\mathclose{}}.
> \tag{21}$$
>
> It [estimates](https://morrison-lab.github.io/sds/estimation.html#def-estimate) a minimizer ${\theta^{*}}$ of the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) ${R\mathopen{}\left(\theta\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(X, \theta\right)\mathclose{}}\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 10 (The log-odds of a coin)** Let $X$ be $1$ or $0$, and let $\theta$ be the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of $1$ in a model. Let the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) be the negative [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the model gives to $x$,
>
> $${L\mathopen{}\left(x, \theta\right)\mathclose{}} = {\ln\mathopen{}\left(1 + \text{e}^{\theta}\right)\mathclose{}} - x\theta.
> \tag{22}$$
>
> Then the [M-estimator](#def-m-estimator) is the [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator).
>
> A fair coin has ${\theta^{*}}= 0$. In $50$ flips with $30$ heads, the [M-estimate](#def-m-estimator) is the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) log-odds, $\hat{\theta}= {\ln\mathopen{}\left(30 / 20\right)\mathclose{}} \approx 0.405$. [Figure 3](#fig-m-estimator) shows the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) and the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk).
>
> Show code
>
> ``` downlit
> # risk of a log-odds value for a fair coin, and empirical risk for 30 heads
> log_odds <- seq(from = -1, to = 1, by = 0.01)
> mean_loss <- function(log_odds, fraction_heads) {
>   log(1 + exp(log_odds)) - fraction_heads * log_odds
> }
> fractions <- c(0.5, 0.6)
> lowest <- qlogis(fractions)
> curves <- vapply(
>   X = fractions,
>   FUN = mean_loss,
>   FUN.VALUE = numeric(length(log_odds)),
>   log_odds = log_odds
> )
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = log_odds,
>   y = curves,
>   type = "l",
>   lwd = 2,
>   lty = 1:2,
>   col = c("black", "#0072B2"),
>   xlab = "Log-odds",
>   ylab = "Mean loss (nats)"
> )
> points(
>   x = lowest,
>   y = mean_loss(log_odds = lowest, fraction_heads = fractions),
>   pch = 19,
>   col = c("black", "#0072B2")
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = 1:2,
>   col = c("black", "#0072B2"),
>   legend = c("risk", "empirical risk")
> )
> par(old_par)
> ```
>
> [![](uniform-laws_files/figure-html/m-estimator-1.svg)](uniform-laws_files/figure-html/m-estimator-1.svg "Figure 3: The risk for a fair coin and the empirical risk for 30 heads in 50 flips. Each dot is at the lowest value of its curve.")
>
> Figure 3: The [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) for a fair coin and the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk) for $30$ heads in $50$ flips. Each dot is at the lowest value of its curve.

> **NOTE:**
>
> **Definition 8 (Excess risk)**  
>
> Let ${\theta^{*}}$ be a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk). The **excess risk** of a parameter value $\theta$ is the difference between its risk and the smallest risk:
>
> $$\text{excess risk of } \theta\stackrel{\text{def}}{=}{R\mathopen{}\left(\theta\right)\mathclose{}} - {R\mathopen{}\left({\theta^{*}}\right)\mathclose{}}.
> \tag{23}$$

> **NOTE:**
>
> **Example 11 (The excess risk of an estimated log-odds)**  
>
> For the fair coin in [Example 10](#exm-m-estimator), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $X$ is $1 / 2$, so the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) is ${R\mathopen{}\left(\theta\right)\mathclose{}} = {\ln\mathopen{}\left(1 + \text{e}^{\theta}\right)\mathclose{}} - \theta/ 2$. At $\hat{\theta}= {\ln\mathopen{}\left(1.5\right)\mathclose{}}$ it is ${\ln\mathopen{}\left(2.5\right)\mathclose{}} - {\ln\mathopen{}\left(1.5\right)\mathclose{}} / 2 \approx 0.7136$. The smallest risk is ${R\mathopen{}\left(0\right)\mathclose{}} = {\ln\mathopen{}\left(2\right)\mathclose{}} \approx 0.6931$. So the [excess risk](#def-excess-risk) of $\hat{\theta}$ is about $0.0204$.

> **NOTE:**
>
> **Theorem 6 (The excess risk is at most twice the uniform deviation)** Let $\hat{\theta}$ be an [M-estimator](#def-m-estimator), and let ${\theta^{*}}$ be a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk). Let $\mathcal{F}$ hold the function $x\mapsto {L\mathopen{}\left(x, \theta\right)\mathclose{}}$ for every $\theta$. The [excess risk](#def-excess-risk) of $\hat{\theta}$ is at most twice the [uniform deviation](#def-uniform-deviation) over $\mathcal{F}$:
>
> $${R\mathopen{}\left(\hat{\theta}\right)\mathclose{}} - {R\mathopen{}\left({\theta^{*}}\right)\mathclose{}} \le 2 {\Delta_{n}}.
> \tag{24}$$

> **NOTE:**
>
> *Proof*. The [excess risk](#def-excess-risk) is the sum of three differences:
>
> $$\begin{aligned}
> {R\mathopen{}\left(\hat{\theta}\right)\mathclose{}} - {R\mathopen{}\left({\theta^{*}}\right)\mathclose{}}
> &= \mathopen{}\left({R\mathopen{}\left(\hat{\theta}\right)\mathclose{}} - {\hat{R}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}\right)\mathclose{} \\
> &\quad + \mathopen{}\left({\hat{R}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} - {\hat{R}\mathopen{}\left({\theta^{*}}\right)\mathclose{}}\right)\mathclose{} \\
> &\quad + \mathopen{}\left({\hat{R}\mathopen{}\left({\theta^{*}}\right)\mathclose{}} - {R\mathopen{}\left({\theta^{*}}\right)\mathclose{}}\right)\mathclose{}.
> \end{aligned}
> \tag{25}$$
>
> The second difference is not positive, because $\hat{\theta}$ [minimizes](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin) the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk). The first and the third are each at most ${\Delta_{n}}$ by [Equation 1](#eq-uniform-deviation).

> **NOTE:**
>
> **Corollary 2 (The divergence of a fitted model from the true one is at most twice the uniform deviation)**  
>
> In [Theorem 6](#thm-excess-risk), let the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) be $-{\ln\mathopen{}\left(p_{\theta}(x)\right)\mathclose{}}$ for a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p_{\theta}$, and let the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) have the mass function $p_{{\theta^{*}}}$. Suppose that $p_{\theta}(x) > 0$ for every $\theta$ and every $x$, and that the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of every $\theta$ is finite. Then the [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ satisfies
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p_{{\theta^{*}}} \,\Vert\, p_{\hat{\theta}}\right)\mathclose{}} \le 2 {\Delta_{n}}.
> \tag{26}$$

> **NOTE:**
>
> *Proof*. The [mean of a difference is the difference of the means](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation), and the difference of two [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is the logarithm of a [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio). So the difference between the [risks](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of $\theta$ and ${\theta^{*}}$ is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $$\begin{aligned}
> {R\mathopen{}\left(\theta\right)\mathclose{}} - {R\mathopen{}\left({\theta^{*}}\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[-{\ln\mathopen{}\left(p_{\theta}(X)\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[-{\ln\mathopen{}\left(p_{{\theta^{*}}}(X)\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(p_{{\theta^{*}}}(X)\right)\mathclose{}} - {\ln\mathopen{}\left(p_{\theta}(X)\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{p_{{\theta^{*}}}(X)}{p_{\theta}(X)}\right)\mathclose{}}\right]\mathclose{}} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p_{{\theta^{*}}} \,\Vert\, p_{\theta}\right)\mathclose{}}.
> \end{aligned}
> \tag{27}$$
>
> The divergence is [never negative](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative), so ${\theta^{*}}$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the risk. [Theorem 6](#thm-excess-risk) gives the result.

> **NOTE:**
>
> **Example 12 (The fitted coin)**  
>
> In [Example 10](#exm-m-estimator), the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the coin with [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) $0.405$ from the fair coin is $0.0204$ [nats](entropy.llms.md#def-nat). The [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) and the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk) differ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) by $\mathopen{}\left(0.6 - 0.5\right)\mathclose{} \mathopen{}\left|\theta\right|\mathclose{}$. If the parameter values are the numbers from $-1$ to $1$, the [uniform deviation](#def-uniform-deviation) is $0.1$, so [Corollary 2](#cor-excess-divergence) gives the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) $0.2$.
>
> The upper bound is ten times too large here. A uniform deviation counts all parameter values, also those far from the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate).

> **NOTE:**
>
> **Theorem 7 (If the loss function curves enough, an M-estimator is close to the best parameter value)** Let the parameter values be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$, and let ${\theta^{*}}$ be strictly between $a$ and $b$. Suppose that for each $x$, the [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) has a [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) in $\theta$ on $\mathopen{}\left[a, b\right]\mathclose{}$. Let $\kappa$ be a positive number that is at most every value of this second derivative. Suppose that the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the loss function at ${\theta^{*}}$ has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and is always in an interval of positive width $w$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [M-estimator](#def-m-estimator) $\hat{\theta}$ is at least $t$ from the best parameter value is small:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|\hat{\theta}- {\theta^{*}}\right|\mathclose{} \ge t\right)\mathclose{}} \le 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 n\kappa^2 t^2}{w^2}\right\}\mathclose{}}.
> \tag{28}$$

> **NOTE:**
>
> *Proof*. Let $\hat{R}'$ be the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the [empirical risk](https://morrison-lab.github.io/sds/model-validation.html#def-empirical-risk). The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of the empirical risk is at least $\kappa$ too, because it is an average. The change of $\hat{R}'$ between two parameter values is the [integral of the second derivative](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc) between them, so
>
> $$\mathopen{}\left(\hat{R}'({\theta^{*}}) - \hat{R}'(\hat{\theta})\right)\mathclose{} {\mathopen{}\left({\theta^{*}} - \hat{\theta}\right)\mathclose{}} \ge \kappa{\mathopen{}\left({\theta^{*}} - \hat{\theta}\right)\mathclose{}}^2.
> \tag{29}$$
>
> The empirical risk does not fall as we move from its [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) $\hat{\theta}$ toward ${\theta^{*}}$, so the number $\hat{R}'(\hat{\theta}) {\mathopen{}\left({\theta^{*}} - \hat{\theta}\right)\mathclose{}}$ is not negative. If we add this number to the left side of [Equation 29](#eq-m-estimator-curvature), the left side does not get smaller:
>
> $$\hat{R}'({\theta^{*}}) {\mathopen{}\left({\theta^{*}} - \hat{\theta}\right)\mathclose{}} \ge \kappa{\mathopen{}\left({\theta^{*}} - \hat{\theta}\right)\mathclose{}}^2.
> \tag{30}$$
>
> The left side is at most $\mathopen{}\left|\hat{R}'({\theta^{*}})\right|\mathclose{} \mathopen{}\left|\hat{\theta}- {\theta^{*}}\right|\mathclose{}$. If $\hat{\theta}\ne {\theta^{*}}$, we divide both sides by $\kappa\mathopen{}\left|\hat{\theta}- {\theta^{*}}\right|\mathclose{}$. If $\hat{\theta}= {\theta^{*}}$, the error is $0$. So the error of the [M-estimator](#def-m-estimator) is at most a multiple of the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of one [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean):
>
> $$\mathopen{}\left|\hat{\theta}- {\theta^{*}}\right|\mathclose{} \le \frac{\mathopen{}\left|\hat{R}'({\theta^{*}})\right|\mathclose{}}{\kappa}. \tag{31}$$
>
> By [Equation 31](#eq-m-estimator-error), the error is at least $t$ only if $\mathopen{}\left|\hat{R}'({\theta^{*}})\right|\mathclose{} \ge \kappa t$.
>
> The number $\hat{R}'({\theta^{*}})$ is a sample mean of [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) variables with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$. By [the theorem on bounded variables](concentration-inequalities.llms.md#thm-bounded-variance-proxy), each variable has the [variance proxy](concentration-inequalities.llms.md#def-variance-proxy) $w^2 / 4$. Then [the corollary for a sample mean](concentration-inequalities.llms.md#cor-sub-gaussian-mean) gives
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|\hat{\theta}- {\theta^{*}}\right|\mathclose{} \ge t\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|\hat{R}'({\theta^{*}})\right|\mathclose{} \ge \kappa t\right)\mathclose{}} \\
> &\le 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{n\mathopen{}\left(\kappa t\right)\mathclose{}^2}{2 w^2 / 4}\right\}\mathclose{}} \\
> &= 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 n\kappa^2 t^2}{w^2}\right\}\mathclose{}}.
> \end{aligned}
> \tag{32}$$

> **NOTE:**
>
> **Example 13 (An interval for the log-odds of a coin)**  
>
> In [Example 10](#exm-m-estimator), let the parameter values be the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) from $-1$ to $1$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is ${\operatorname{expit}\mathopen{}\left\{\theta\right\}\mathclose{}} - x$. Its two values differ by $1$, so we take $w= 1$. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $0$ at the true log-odds. The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is ${\operatorname{expit}\mathopen{}\left\{\theta\right\}\mathclose{}} {\mathopen{}\left(1 - {\operatorname{expit}\mathopen{}\left\{\theta\right\}\mathclose{}}\right)\mathclose{}}$. It is smallest at the two ends, where it is $\kappa\approx 0.197$.
>
> For $n= 1000$ flips, the right side of [Equation 28](#eq-m-estimator-rate) is $0.05$ for
>
> $$t= \frac{1}{\kappa} \sqrt{\frac{{\ln\mathopen{}\left(40\right)\mathclose{}}}{2000}} \approx 0.218.
> \tag{33}$$
>
> The usual large-sample [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) for a fair coin has [half-width](https://morrison-lab.github.io/sds/inference.html#def-margin-error) $1.96 / \sqrt{1000 \times 0.25} \approx 0.124$. The half-width $0.218$ is less than twice as large, and [Equation 28](#eq-m-estimator-rate) holds for every [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size.

# 5 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). Sections 5.1 and 5.3 of Duchi ([2026](#ref-duchi2026information)) contain most of these results. [Theorem 2](#thm-uniform-deviation-concentration) has the number 5.1.1 there. [Theorem 3](#thm-symmetrization) is its [corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) 5.1.3, [Theorem 4](#thm-few-patterns) is a version of its corollary 5.1.5, and [Theorem 5](#thm-covering-uniform-deviation) is a version of its example 5.1.9. [Theorem 7](#thm-m-estimator-rate) is a simple form of its [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 5.3.8 for one parameter.

> **NOTE:**
>
> **Exercise 1 (The best of ten models)** We fit ten models to a [training set](https://morrison-lab.github.io/sds/model-validation.html#def-training-set). Then we compute their average [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) on $2000$ new [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), and choose the model with the smallest average. The loss is always between $0$ and $1$.
>
> What [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) do [Theorem 1](#thm-finite-uniform-deviation) and [Theorem 6](#thm-excess-risk) give for the [excess risk](#def-excess-risk) of the chosen model with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$?

> **NOTE:**
>
> *Solution 1*. Ten models are ten parameter values, and the chosen model is an [M-estimate](#def-m-estimator). For ten [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with values between $0$ and $1$, the right side of [Equation 2](#eq-finite-uniform-deviation) is $20 \, {\operatorname{exp}\mathopen{}\left\{-4000 t^2\right\}\mathclose{}}$. It is $0.05$ for
>
> $$t= \sqrt{\frac{{\ln\mathopen{}\left(400\right)\mathclose{}}}{4000}} \approx 0.0387.
> \tag{34}$$
>
> By [Theorem 6](#thm-excess-risk), the [excess risk](#def-excess-risk) is at most $2 \times 0.0387 \approx 0.077$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$.

> **NOTE:**
>
> **Exercise 2 (The sample mean as an M-estimator)** Let $X$ have values between $0$ and $1$ and a [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) strictly between $0$ and $1$. Let the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) be ${\mathopen{}\left(x - \theta\right)\mathclose{}}^2$ for $\theta$ between $0$ and $1$. The [M-estimator](#def-m-estimator) is the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean).
>
> Show that [Theorem 7](#thm-m-estimator-rate) gives the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) as the [two-sided Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#cor-hoeffding-two-sided).

> **NOTE:**
>
> *Solution 2*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the [risk](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) is $2 {\mathopen{}\left(\theta - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}$. It is negative below the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $X$ and positive above it, so ${\theta^{*}}= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. This number is strictly between $0$ and $1$.
>
> The derivative of the [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) at ${\theta^{*}}$ is $2 {\mathopen{}\left({\theta^{*}} - x\right)\mathclose{}}$. Its mean is $2 {\mathopen{}\left({\theta^{*}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}} = 0$, and it is in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $w= 2$. The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is $\kappa= 2$. So the right side of [Equation 28](#eq-m-estimator-rate) is
>
> $$2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 n\times 2^2 \times t^2}{2^2}\right\}\mathclose{}} = 2 \, {\operatorname{exp}\mathopen{}\left\{-2 nt^2\right\}\mathclose{}}.
> \tag{35}$$
>
> It is the same as the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) in the two-sided Hoeffding’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 5.1 and 5.3](#ref-duchi2026information)): [Rademacher complexity](uniform-laws.llms.md#def-rademacher-complexity), [metric entropy](uniform-laws.llms.md#def-metric-entropy), and [M-estimators](uniform-laws.llms.md#def-m-estimator). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
