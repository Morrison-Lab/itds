# Fisher information and the Van Trees inequality

Code

Published

Last modified: 2026-12-24 20:15:00 (PST)

The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf), also called the [Fisher information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf), shows how fast a [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) changes with its parameter. It is a local form of the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence): for two nearby values of the parameter, the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is about half of the expected information times the squared difference. So it also shows how accurately the parameter can be [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate). The [Cramér–Rao lower bound](https://morrison-lab.github.io/sds/estimator-properties.html#thm-cramer-rao) uses it for [unbiased estimators](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) only. The [Van Trees inequality](#thm-van-trees) uses it for every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), on average over a [prior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior). For many coin flips, the Van Trees inequality gives a better [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) than the methods in [Minimax lower bounds](minimax-lower-bounds.llms.md).

# 1 Information in one observation

> **NOTE:**
>
> **Definition 1 (Smooth family of mass functions)**  
>
> For each value $\theta$ in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$, let $p_{\theta}$ be a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. These [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are a **smooth family** on $\mathopen{}\left[a, b\right]\mathclose{}$ if two conditions hold for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $x$:
>
> - as a function of $\theta$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_{\theta}(x)$ has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $p'_{\theta}(x)$ and a [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $p''_{\theta}(x)$, and both are [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $\mathopen{}\left[a, b\right]\mathclose{}$;
> - the probability $p_{\theta}(x)$ is positive whenever $\theta$ is strictly between $a$ and $b$.
>
> At the two ends of the interval, the derivatives are [one-sided](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-one-sided-derivative).

> **NOTE:**
>
> **Example 1 (Coins with every probability of heads are a smooth family)**  
>
> A coin shows heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta$. It shows tails, which is outcome $2$, with probability $1 - \theta$. The [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) are $p'_{\theta}(1) = 1$ and $p'_{\theta}(2) = -1$. The [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) are zero. Both probabilities are positive when $\theta$ is strictly between $0$ and $1$. So the coins are a [smooth family](#def-smooth-family) on $\mathopen{}\left[0, 1\right]\mathclose{}$.

> **NOTE:**
>
> **Lemma 1 (The expected information is the average squared score)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$, and let $\theta$ be a number strictly between $a$ and $b$. The [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score) of one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x$ from $p_{\theta}$ is $p'_{\theta}(x) / p_{\theta}(x)$. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is zero, and the mean of its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ in one observation:
>
> $${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}} = \sum_{x=1}^{K} \frac{p'_{\theta}(x)^2}{p_{\theta}(x)}.
> \tag{1}$$

> **NOTE:**
>
> *Proof*. The [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score) is the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of ${\ln\mathopen{}\left(p_{\theta}(x)\right)\mathclose{}}$, which is $p'_{\theta}(x) / p_{\theta}(x)$ by the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule).
>
> The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the $K$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) add up to $1$ for every $\theta$, so the derivative and the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of their sum are zero:
>
> $$\sum_{x=1}^{K} p'_{\theta}(x) = 0
> \quad \text{and} \quad
> \sum_{x=1}^{K} p''_{\theta}(x) = 0.
> \tag{2}$$
>
> The first sum is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the score, because $p_{\theta}(x) \cdot p'_{\theta}(x) / p_{\theta}(x) = p'_{\theta}(x)$.
>
> The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) is the mean of minus the second derivative of ${\ln\mathopen{}\left(p_{\theta}(x)\right)\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}
> &= - \sum_{x=1}^{K} p_{\theta}(x) \mathopen{}\left(\frac{p''_{\theta}(x)}{p_{\theta}(x)} - \frac{p'_{\theta}(x)^2}{p_{\theta}(x)^2}\right)\mathclose{} && \text{(derivative of the score)} \\
> &= - \sum_{x=1}^{K} p''_{\theta}(x) + \sum_{x=1}^{K} \frac{p'_{\theta}(x)^2}{p_{\theta}(x)} && \text{(multiply)} \\
> &= \sum_{x=1}^{K} \frac{p'_{\theta}(x)^2}{p_{\theta}(x)}. && \text{(second derivatives add up to zero)}
> \end{aligned}
> \tag{3}$$
>
> The mean of the squared score is the same sum, because one factor $p_{\theta}(x)$ cancels:
>
> $$\sum_{x=1}^{K} p_{\theta}(x) \mathopen{}\left(\frac{p'_{\theta}(x)}{p_{\theta}(x)}\right)\mathclose{}^2 = \sum_{x=1}^{K} \frac{p'_{\theta}(x)^2}{p_{\theta}(x)}.
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (One flip of a very biased coin has more information than one flip of a fair coin)**  
>
> For the coins in [Example 1](#exm-smooth-family), the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one flip is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of one flip:
>
> $$\begin{aligned}
> {\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}
> &= \frac{1^2}{\theta} + \frac{(-1)^2}{1 - \theta} && \text{(heads, then tails)} \\
> &= \frac{1}{\theta(1 - \theta)}. && \text{(common denominator)}
> \end{aligned}
> \tag{5}$$
>
> [Figure 1](#fig-coin-information) shows it. It is least for a fair coin, where it is $4$. For a coin with $\theta= 0.1$, it is $1 / 0.09 \approx 11.1$.
>
> Show code
>
> ``` downlit
> # expected information in one flip of a coin
> heads_prob <- seq(0.03, 0.97, length.out = 501)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = heads_prob,
>   y = 1 / (heads_prob * (1 - heads_prob)),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   xlim = c(0, 1),
>   ylim = c(0, 35),
>   xlab = "Probability of heads",
>   ylab = "Expected information in one flip"
> )
> par(old_par)
> ```
>
> [![](van-trees-inequality_files/figure-html/coin-information-1.svg)](van-trees-inequality_files/figure-html/coin-information-1.svg "Figure 1: Expected information in one flip of a coin.")
>
> Figure 1: [Expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one flip of a coin.

# 2 Nearby values are hard to tell apart

> **NOTE:**
>
> **Theorem 1 (Between nearby values, the divergence is about half the information times the squared difference)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$, and let $\theta$ be a number strictly between $a$ and $b$. As $\Delta$ tends to zero, the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat) between $p_{\theta}$ and $p_{\theta+ \Delta}$, divided by $\Delta^2$, tends to half of the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf):
>
> $$\lim_{\Delta\to 0} \frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta} \,\Vert\, p_{\theta+ \Delta}\right)\mathclose{}}}{\Delta^2} = \frac{{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}}{2}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. We keep $\theta$ fixed, and we let $g(\Delta)$ be the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) as a function of $\Delta$:
>
> $$g(\Delta) = \sum_{x=1}^{K} p_{\theta}(x) {\ln\mathopen{}\left(p_{\theta}(x)\right)\mathclose{}} - \sum_{x=1}^{K} p_{\theta}(x) {\ln\mathopen{}\left(p_{\theta+ \Delta}(x)\right)\mathclose{}}.
> \tag{7}$$
>
> Then $g(0) = 0$. The first sum does not depend on $\Delta$. We differentiate the second sum twice:
>
> $$\begin{aligned}
> g'(\Delta) &= - \sum_{x=1}^{K} p_{\theta}(x) \frac{p'_{\theta+ \Delta}(x)}{p_{\theta+ \Delta}(x)}, \\
> g''(\Delta) &= - \sum_{x=1}^{K} p_{\theta}(x) \mathopen{}\left(\frac{p''_{\theta+ \Delta}(x)}{p_{\theta+ \Delta}(x)} - \frac{p'_{\theta+ \Delta}(x)^2}{p_{\theta+ \Delta}(x)^2}\right)\mathclose{}.
> \end{aligned}
> \tag{8}$$
>
> At $\Delta= 0$, the first [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is minus the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score), which is zero. The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) at $\Delta= 0$ is the first line of [Equation 3](#eq-information-sum-proof), which is the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$. By [Taylor’s theorem](https://morrison-lab.github.io/vcods/optimization-optimality.html#thm-taylor-1d), there is a number $c$ between $0$ and $\Delta$ such that
>
> $$g(\Delta) = g(0) + g'(0) \Delta+ \tfrac{1}{2} g''(c) \Delta^2 = \tfrac{1}{2} g''(c) \Delta^2.
> \tag{9}$$
>
> As $\Delta$ tends to zero, so does $c$, and $g''(c)$ tends to $g''(0) = {\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ because $g''$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous).

> **NOTE:**
>
> **Example 3 (The divergence from a coin with probability 0.3 of heads)**  
>
> A coin with $\theta= 0.3$ has [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) $1 / 0.21 \approx 4.76$ per flip. [Theorem 1](#thm-local-kl-divergence) says that the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from it to a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.3 + \Delta$ of heads is about $\Delta^2 / 0.42$. For $\Delta= 0.1$, the divergence is about $0.0216$ [nats](entropy.llms.md#def-nat), and the approximation is $0.01 / 0.42 \approx 0.0238$. [Figure 2](#fig-local-kl-divergence) compares them for other coins.
>
> Show code
>
> ``` downlit
> # divergence between two coins, and its approximation by the information
> first_prob <- 0.3
> second_prob <- seq(0.05, 0.7, length.out = 501)
> divergence <- first_prob * log(first_prob / second_prob) +
>   (1 - first_prob) * log((1 - first_prob) / (1 - second_prob))
> information <- 1 / (first_prob * (1 - first_prob))
> approximation <- information * (second_prob - first_prob)^2 / 2
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = second_prob,
>   y = divergence,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 0.4),
>   xlab = "Probability of heads of the second coin",
>   ylab = "Nats"
> )
> lines(x = second_prob, y = approximation, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("divergence", "approximation")
> )
> par(old_par)
> ```
>
> [![](van-trees-inequality_files/figure-html/local-kl-divergence-1.svg)](van-trees-inequality_files/figure-html/local-kl-divergence-1.svg "Figure 2: Kullback–Leibler divergence from a coin with probability 0.3 of heads to a second coin, and its approximation from the expected information.")
>
> Figure 2: [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.3$ of heads to a second coin, and its approximation from the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf).

> **NOTE:**
>
> **Corollary 1 (Two values are hard to tell apart when their distance is about one over the square root of the total information)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$, let $\theta$ be a number strictly between $a$ and $b$, and suppose that the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ is positive. Let $c$ be a positive number, and for each number $n$ of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) let
>
> $$\Delta= \frac{c}{\sqrt{n{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}}}.
> \tag{10}$$
>
> Suppose that $n$ is large enough for $\theta+ \Delta$ to be less than $b$. As $n$ grows, the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [the theorem on small divergences and total error](testing-two-distributions.llms.md#thm-testing-sample-size) for a [test between](testing-two-distributions.llms.md#def-two-distribution-test) $\theta$ and $\theta+ \Delta$ tends to $1 - c / 2$:
>
> $$\lim_{n\to \infty} \mathopen{}\left(1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta} \,\Vert\, p_{\theta+ \Delta}\right)\mathclose{}}}\right)\mathclose{} = 1 - \frac{c}{2}.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Solving [Equation 10](#eq-local-separation) for $n$ gives
>
> $$n= \frac{c^2}{{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}} \Delta^2},
> \quad \text{so} \quad
> n{{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta} \,\Vert\, p_{\theta+ \Delta}\right)\mathclose{}}
> = \frac{c^2}{{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}} \cdot\frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta} \,\Vert\, p_{\theta+ \Delta}\right)\mathclose{}}}{\Delta^2}.
> \tag{12}$$
>
> As $n$ grows, $\Delta$ tends to zero. By [Theorem 1](#thm-local-kl-divergence), the right side tends to $\tfrac{c^2}{{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}} \cdot\tfrac{{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}}{2} = \tfrac{c^2}{2}$. Half of it tends to $c^2 / 4$, and the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) tends to $c / 2$.

> **NOTE:**
>
> **Example 4 (A fair coin and a slightly biased coin)**  
>
> A fair coin has [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) $4$ per flip. With $n= 100$ flips and $c = 1$, [Equation 10](#eq-local-separation) gives $\Delta= 1 / \sqrt{400} = 0.05$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the fair coin and a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.55$ of heads is about $0.00503$ [nats](entropy.llms.md#def-nat), so every [test between](testing-two-distributions.llms.md#def-two-distribution-test) them has [total error](testing-two-distributions.llms.md#def-total-testing-error) at least $1 - \sqrt{50 \times 0.00503} \approx 0.50$. This number is close to the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) in [Corollary 1](#cor-local-testing), which is $1 - \tfrac{1}{2}$.

# 3 An average over values of the parameter

> **NOTE:**
>
> **Example 5 (An estimator can beat the bound for unbiased estimators at one value)**  
>
> The [Cramér–Rao lower bound](https://morrison-lab.github.io/sds/estimator-properties.html#thm-cramer-rao) is about every [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) $\hat{\theta}$ of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $\theta$ from $n$ flips. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of such an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is at least one over the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in the flips:
>
> $${\operatorname{Var}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge \frac{1}{n{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}} = \frac{\theta(1 - \theta)}{n}.
> \tag{13}$$
>
> The [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) is [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased), and its variance is equal to this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).
>
> An estimator that is not unbiased can do better at some values. For $16$ flips of a fair coin, the bound is $\tfrac{1}{64} \approx 0.0156$. [The estimator with four imaginary flips](minimax-lower-bounds.llms.md#exm-worst-case-mse) has [mean squared error](minimax-lower-bounds.llms.md#def-mse-parameter-value) $0.01$. The estimator that is always $\tfrac{1}{2}$ has mean squared error zero for a fair coin. Both are less accurate than the fraction of heads for a very biased coin.
>
> In the same way, for any value $\theta_0$, the estimator that is always $\theta_0$ has mean squared error zero at $\theta_0$. So no positive [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) at a single value holds for every estimator. The [Van Trees inequality](#thm-van-trees) is instead about an average over values.

> **NOTE:**
>
> **Definition 2 (Average mean squared error)**  
>
> Let $\mathbb{f}$ be the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of a [prior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ of values of the parameter. The **average mean squared error** of an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ is the average of its [mean squared error at](minimax-lower-bounds.llms.md#def-mse-parameter-value) $\theta$, weighted by $\mathbb{f}$ ([Duchi 2026, sec. 11.2](#ref-duchi2026information)):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} = \int_a^b {\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \, \mathbb{f}(\theta) \, d\theta.
> \tag{14}$$
>
> On the left, the parameter is a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $T$ with density $\mathbb{f}$, and given $T = \theta$ the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) and come from $p_{\theta}$.

> **NOTE:**
>
> **Example 6 (Coins that are more often fair than biased)**  
>
> Suppose that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads has this [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) on $\mathopen{}\left[0, 1\right]\mathclose{}$:
>
> $$\mathbb{f}(\theta) = 30 \theta^2 (1 - \theta)^2.
> \tag{15}$$
>
> It is largest for a fair coin, and it is zero at $0$ and at $1$. Let $H$ be the number of heads in $n$ flips. The [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}= (H + 3) / (n+ 6)$ adds $6$ imaginary flips, of which half are heads. [Exercise 3](#exr-average-mse) shows that its [average mean squared error](#def-average-mse) is
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} = \frac{3}{14 (n+ 6)}.
> \tag{16}$$

> **NOTE:**
>
> **Definition 3 (Information of a prior density)**  
>
> Let $\mathbb{f}$ be a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) that is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ and zero at $a$ and at $b$. Suppose that $\mathbb{f}(\theta)$ is positive and has a [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{f}'(\theta)$ whenever $\theta$ is strictly between $a$ and $b$. The **information of the prior density** is the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) ([Duchi 2026, sec. 11.2.1](#ref-duchi2026information))
>
> $${\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}} \stackrel{\text{def}}{=}\int_a^b \frac{\mathbb{f}'(\theta)^2}{\mathbb{f}(\theta)} \, d\theta.
> \tag{17}$$
>
> At $a$ and $b$ the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) is not defined, so this integral is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the integrals over smaller [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) as their ends tend to $a$ and $b$. The information can be infinite. If $T$ has density $\mathbb{f}$, the information is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $\mathopen{}\left(\mathbb{f}'(T) / \mathbb{f}(T)\right)\mathclose{}^2$, as [Equation 1](#eq-information-sum) is the mean of a squared [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score).

> **NOTE:**
>
> **Example 7 (A narrow prior density has much information)**  
>
> The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) in [Example 6](#exm-average-mse) has the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{f}'(\theta) = 60 \theta(1 - \theta) (1 - 2 \theta)$. Its [information](#def-prior-information) is
>
> $$\begin{aligned}
> {\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}
> &= \int_0^1 \frac{3600 \theta^2 (1 - \theta)^2 (1 - 2 \theta)^2}{30 \theta^2 (1 - \theta)^2} \, d\theta&& \text{(definition)} \\
> &= 120 \int_0^1 (1 - 2 \theta)^2 \, d\theta&& \text{(cancel)} \\
> &= 120 \cdot\tfrac{1}{3} = 40. && \text{(integrate)}
> \end{aligned}
> \tag{18}$$
>
> [Figure 3](#fig-prior-information) shows this [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) and a density that is positive only between $0.3$ and $0.7$. [Exercise 2](#exr-cosine-prior) gives a formula for the second density, and shows that its information is $\pi^2 / 0.2^2 \approx 247$.
>
> Show code
>
> ``` downlit
> # a wide and a narrow prior density for the probability of heads
> heads_prob <- seq(0, 1, length.out = 1001)
> half_width <- 0.2
> wide_prior <- 30 * heads_prob^2 * (1 - heads_prob)^2
> narrow_prior <- ifelse(
>   abs(heads_prob - 0.5) < half_width,
>   cos(pi * (heads_prob - 0.5) / (2 * half_width))^2 / half_width,
>   0
> )
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = heads_prob,
>   y = wide_prior,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 5),
>   xlab = "Probability of heads",
>   ylab = "Prior density"
> )
> lines(x = heads_prob, y = narrow_prior, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("information 40", "information 247")
> )
> par(old_par)
> ```
>
> [![](van-trees-inequality_files/figure-html/prior-information-1.svg)](van-trees-inequality_files/figure-html/prior-information-1.svg "Figure 3: Two prior densities for the probability of heads, and their information.")
>
> Figure 3: Two [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) for the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, and their [information](#def-prior-information).

# 4 The Van Trees inequality

> **NOTE:**
>
> **Lemma 2 (The error of every estimator is correlated with the score)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$, and let $\mathbb{f}$ be a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) as in [Definition 3](#def-prior-information), with finite [information](#def-prior-information) ${\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}$. Let $T$ have density $\mathbb{f}$, and given $T = \theta$ let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from $p_{\theta}$. Suppose that the average information ${\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}}$ in one observation is finite. Let
>
> $$S = \frac{\mathbb{f}'(T)}{\mathbb{f}(T)} + \sum_{i=1}^{n} \frac{p'_T(X_i)}{p_T(X_i)}.
> \tag{19}$$
>
> Then every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ from the $n$ observations satisfies
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}} S\right]\mathclose{}} = 1,
> \quad \text{and} \quad
> {\mathbb{E}\mathopen{}\left[S^2\right]\mathclose{}} = n{\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}} + {\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. For a list $x = (x_1, \ldots, x_{n})$ of [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), let $g_x(\theta) = \mathbb{f}(\theta) \, p_{\theta}(x_1) \cdots p_{\theta}(x_{n})$. By the [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule), the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $g_x'(\theta) / g_x(\theta)$ is the value of $S$ for the parameter $\theta$ and the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x$. The function $g_x(\theta)$ is the [joint density](https://morrison-lab.github.io/pds/random-variables.html#def-joint-density-mass) of $T$ and the observations at $\theta$ and $x$, and its product with $S$ is $g_x'(\theta)$. Let $t_x$ be the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) from $x$. Then
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}} S\right]\mathclose{}} = \sum_x \int_a^b {\mathopen{}\left(t_x - \theta\right)\mathclose{}} g_x'(\theta) \, d\theta.
> \tag{21}$$
>
> The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of ${\mathopen{}\left(t_x - \theta\right)\mathclose{}} g_x(\theta)$ is ${\mathopen{}\left(t_x - \theta\right)\mathclose{}} g_x'(\theta) - g_x(\theta)$. By the [fundamental theorem of calculus](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2), its [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) from $a$ to $b$ is zero, because $g_x$ is zero at $a$ and at $b$. (The derivative of $\mathbb{f}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) only between the ends, so we apply the theorem to slightly smaller [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let their ends tend to $a$ and $b$.) So
>
> $$\begin{aligned}
> \sum_x \int_a^b {\mathopen{}\left(t_x - \theta\right)\mathclose{}} g_x'(\theta) \, d\theta
> &= \sum_x \int_a^b g_x(\theta) \, d\theta&& \text{(the integral is zero)} \\
> &= \int_a^b \mathbb{f}(\theta) \sum_x p_{\theta}(x_1) \cdots p_{\theta}(x_{n}) \, d\theta&& \text{(definition of } g_x \text{)} \\
> &= \int_a^b \mathbb{f}(\theta) \, d\theta= 1. && \text{(each total is 1)}
> \end{aligned}
> \tag{22}$$
>
> For the second equation, let $V$ be the sum of the $n$ [scores](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score) in $S$. Given $T = \theta$, they are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and by [Lemma 1](#lem-information-sum) each one has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) zero and its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has mean ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$. So ${{\mathbb{E}\mathopen{}\left[V \mid T = \theta\right]\mathclose{}}} = 0$ and ${{\mathbb{E}\mathopen{}\left[V^2 \mid T = \theta\right]\mathclose{}}} = n{\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S^2\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\frac{\mathbb{f}'(T)}{\mathbb{f}(T)}\right)\mathclose{}^2\right]\mathclose{}} + 2 {\mathbb{E}\mathopen{}\left[\frac{\mathbb{f}'(T)}{\mathbb{f}(T)} V\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[V^2\right]\mathclose{}} && \text{(expand the square)} \\
> &= {\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}} + 0 + n{\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}}. && \text{(average over } T \text{)}
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> **Theorem 2 (Van Trees inequality: the average mean squared error is at least one over the total information)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$, and let $\mathbb{f}$ be a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) whose [information](#def-prior-information) ${\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}$ is finite. Let $T$ have density $\mathbb{f}$, and suppose that the average information ${\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}}$ in one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is finite. Then every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ from $n$ observations has [average mean squared error](#def-average-mse) at least one over a sum. The sum is the average information in the $n$ observations plus the [information of the prior density](#def-prior-information):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} \ge \frac{1}{n{\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}} + {\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}}.
> \tag{24}$$

> **NOTE:**
>
> *Proof*. Let $S$ be as in [Lemma 2](#lem-error-score), and let $v = {\mathbb{E}\mathopen{}\left[S^2\right]\mathclose{}}$, which is the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) in [Equation 24](#eq-van-trees). It is positive, because otherwise $S$ would be zero with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) one, and ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}} S\right]\mathclose{}}$ would be $0$ instead of $1$. A [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is never negative, so
>
> $$\begin{aligned}
> 0
> &\le {\mathbb{E}\mathopen{}\left[\mathopen{}\left({\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}} - \frac{S}{v}\right)\mathclose{}^2\right]\mathclose{}} && \text{(mean of a square)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} - \frac{2}{v} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}} S\right]\mathclose{}} + \frac{1}{v^2} {\mathbb{E}\mathopen{}\left[S^2\right]\mathclose{}} && \text{(expand)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} - \frac{2}{v} + \frac{1}{v} && \text{(the error and the score)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}} - \frac{1}{v}. && \text{(add)}
> \end{aligned}
> \tag{25}$$
>
> The third step uses both parts of [Equation 20](#eq-error-score).

> **NOTE:**
>
> **Example 8 (An estimator that is close to the lower bound)**  
>
> We use the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) $\mathbb{f}(\theta) = 30 \theta^2 (1 - \theta)^2$ from [Example 6](#exm-average-mse). Its [information](#def-prior-information) is $40$. The average information in one flip is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}}
> &= \int_0^1 \frac{30 \theta^2 (1 - \theta)^2}{\theta(1 - \theta)} \, d\theta&& \text{(average over the prior)} \\
> &= 30 \int_0^1 \theta(1 - \theta) \, d\theta&& \text{(cancel)} \\
> &= 30 \cdot\tfrac{1}{6} = 5. && \text{(integrate)}
> \end{aligned}
> \tag{26}$$
>
> So by [Theorem 2](#thm-van-trees), every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has [average mean squared error](#def-average-mse) at least $1 / (5 n+ 40)$. For $n= 100$ flips this [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is about $0.00185$. The estimator with $6$ imaginary flips has $3 / (14 \times 106) \approx 0.00202$, which is only $9$ [percent](https://morrison-lab.github.io/mds/algebra-basics.html#def-percent) larger. The [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) has average mean squared error ${\mathbb{E}\mathopen{}\left[T (1 - T)\right]\mathclose{}} / n= 3 / (14 n)$. [Figure 4](#fig-van-trees) compares both estimators with the lower bound.
>
> Show code
>
> ``` downlit
> # average mean squared errors times the number of flips, and the lower bound
> n_flips <- 10^seq(0, 4, length.out = 301)
> scaled_fraction <- rep(3 / 14, length(n_flips))
> scaled_shrunken <- n_flips * 3 / (14 * (n_flips + 6))
> scaled_bound <- n_flips / (5 * n_flips + 40)
> curve_colors <- c("#009E73", "#0072B2", "#D55E00")
> curve_types <- c(3, 1, 2)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = n_flips,
>   y = cbind(scaled_fraction, scaled_shrunken, scaled_bound),
>   type = "l",
>   log = "x",
>   xaxt = "n",
>   lwd = 2,
>   lty = curve_types,
>   col = curve_colors,
>   ylim = c(0, 0.25),
>   xlab = "Number of flips",
>   ylab = "Error times number of flips"
> )
> ticks <- c(1, 10, 100, 1000, 10000)
> axis(
>   side = 1,
>   at = ticks,
>   labels = format(ticks, scientific = FALSE, trim = TRUE)
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = curve_types,
>   col = curve_colors,
>   legend = c("fraction of heads", "6 imaginary flips", "lower bound")
> )
> par(old_par)
> ```
>
> [![](van-trees-inequality_files/figure-html/van-trees-1.svg)](van-trees-inequality_files/figure-html/van-trees-1.svg "Figure 4: Average mean squared errors of two estimators of the probability of heads, and the lower bound for every estimator. All three are multiplied by the number of flips.")
>
> Figure 4: [Average mean squared errors](#def-average-mse) of two [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for every estimator. All three are multiplied by the number of flips.

# 5 The worst case near one value

> **NOTE:**
>
> **Corollary 2 (No estimator is accurate at every value near a given one)**  
>
> Let $p_{\theta}$ be a [smooth family](#def-smooth-family) on $\mathopen{}\left[a, b\right]\mathclose{}$. Let $w$ be a positive number, and let $\theta_0$ be a number strictly between $a + w$ and $b - w$. Let $M$ be the largest [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ for $\theta$ in $\mathopen{}\left[\theta_0 - w, \theta_0 + w\right]\mathclose{}$. For every number $n$ of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk) of this [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) satisfies
>
> $${{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[\theta_0 - w, \theta_0 + w\right]\mathclose{}\right)\mathclose{}} \ge \frac{1}{nM + \pi^2 / w^2}.
> \tag{27}$$

> **NOTE:**
>
> *Proof*. The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) of $\theta$ on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) by [Lemma 1](#lem-information-sum), so it has a largest value $M$ there. We apply [Theorem 2](#thm-van-trees) on this interval with the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) in [Exercise 2](#exr-cosine-prior), which has [information](#def-prior-information) $\pi^2 / w^2$. The average information ${\mathbb{E}\mathopen{}\left[{\mathcal{I}\mathopen{}\left(T\right)\mathclose{}}\right]\mathclose{}}$ is at most $M$, so every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has [average mean squared error](#def-average-mse) at least the right side of [Equation 27](#eq-van-trees-minimax). The [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) over the interval is at least the average. The right side does not depend on the estimator, so it is also a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) over estimators.

> **NOTE:**
>
> **Corollary 3 (For many flips, the fraction of heads has almost the smallest worst-case error)** A coin with any [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads is flipped $n$ times. As $n$ grows, $n$ times the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk) tends to $\tfrac{1}{4}$, which is $n$ times the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) of the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion):
>
> $$\lim_{n\to \infty} n\, {{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}} = \frac{1}{4}.
> \tag{28}$$

> **NOTE:**
>
> *Proof*.
>
> The [worst-case mean squared error of the fraction of heads](minimax-lower-bounds.llms.md#exm-worst-case-mse) is $\tfrac{1}{4 n}$, so $n$ times the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk) is at most $\tfrac{1}{4}$.
>
> For the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), let $n$ be more than $16$. We apply [Corollary 2](#cor-van-trees-minimax) with $\theta_0 = \tfrac{1}{2}$ and $w = n^{-1/4}$, which is less than $\tfrac{1}{2}$. The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) $1 / \mathopen{}\left(\theta(1 - \theta)\right)\mathclose{}$ is largest at the ends of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval):
>
> $$\begin{aligned}
> M
> &= \frac{1}{\mathopen{}\left(\tfrac{1}{2} - w\right)\mathclose{} \mathopen{}\left(\tfrac{1}{2} + w\right)\mathclose{}} && \text{(at either end)} \\
> &= \frac{1}{\tfrac{1}{4} - w^2} && \text{(multiply)} \\
> &= \frac{1}{\tfrac{1}{4} - 1 / \sqrt{n}}. && \text{(} w^2 = 1 / \sqrt{n} \text{)}
> \end{aligned}
> \tag{29}$$
>
> The minimax risk of $\mathopen{}\left[0, 1\right]\mathclose{}$ is at least that of the smaller interval, so
>
> $$\begin{aligned}
> n\, {{R^{*}_{n}}\mathopen{}\left(\mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}}
> &\ge \frac{n}{nM + \pi^2 / w^2} && \text{(the bound near a fair coin)} \\
> &= \frac{1}{M + \pi^2 / \mathopen{}\left(nw^2\right)\mathclose{}} && \text{(divide by } n\text{)} \\
> &= \frac{1}{M + \pi^2 / \sqrt{n}}. && \text{(} nw^2 = \sqrt{n} \text{)}
> \end{aligned}
> \tag{30}$$
>
> As $n$ grows, $M$ tends to $4$ and $\pi^2 / \sqrt{n}$ tends to zero, so the right side tends to $\tfrac{1}{4}$.

> **NOTE:**
>
> **Example 9 (For many flips, the Van Trees inequality gives a much better lower bound)**  
>
> [Le Cam’s method](minimax-lower-bounds.llms.md#cor-coin-minimax-risk) shows that $n$ times the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk) of a coin is at least $\tfrac{3}{256} \approx 0.012$ for every $n\ge 3$. With $n= 10000$ flips, the right side of [Equation 30](#eq-coin-minimax-limit-bound) is about $0.234$, which is close to the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) $0.25$ from the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion). [Figure 5](#fig-coin-minimax-limit) shows both [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). With $17$ flips, the one from Le Cam’s method is larger.
>
> Show code
>
> ``` downlit
> # bounds on the minimax risk of a coin, times the number of flips
> n_flips <- 10^seq(log10(17), 6, length.out = 301)
> upper_bound <- rep(1 / 4, length(n_flips))
> largest_information <- 1 / (1 / 4 - 1 / sqrt(n_flips))
> van_trees_bound <- 1 / (largest_information + pi^2 / sqrt(n_flips))
> le_cam_bound <- rep(3 / 256, length(n_flips))
> curve_colors <- c("#0072B2", "#D55E00", "#009E73")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = n_flips,
>   y = cbind(upper_bound, van_trees_bound, le_cam_bound),
>   type = "l",
>   log = "x",
>   xaxt = "n",
>   lwd = 2,
>   lty = 1:3,
>   col = curve_colors,
>   ylim = c(0, 0.28),
>   xlab = "Number of flips",
>   ylab = "Bound times number of flips"
> )
> ticks <- c(100, 10000, 1000000)
> axis(
>   side = 1,
>   at = ticks,
>   labels = c("100", "10,000", "1,000,000")
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = 1:3,
>   col = curve_colors,
>   legend = c("fraction of heads", "Van Trees", "Le Cam")
> )
> par(old_par)
> ```
>
> [![](van-trees-inequality_files/figure-html/coin-minimax-limit-1.svg)](van-trees-inequality_files/figure-html/coin-minimax-limit-1.svg "Figure 5: An upper bound on the minimax risk of a coin from the fraction of heads, and two lower bounds. All three are multiplied by the number of flips.")
>
> Figure 5: An [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk) of a coin from the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion), and two [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). All three are multiplied by the number of flips.

# 6 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and more general forms). [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 11.2.1 of Duchi ([2026](#ref-duchi2026information)) is [the Van Trees inequality](#thm-van-trees) for one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that can have a [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf). [Corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) 11.2.2 of the same book is about a narrow [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) near one value, as in [Corollary 2](#cor-van-trees-minimax), and Theorem 11.2.3 is about a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of parameters. Section 11.1 has more examples of [estimators](https://morrison-lab.github.io/sds/estimation.html#def-estimator) that are better than [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) ones. For observations with a density, the `sds` notes prove that [the expected information is the curvature of the divergence](https://morrison-lab.github.io/sds/intro-MLEs.html#thm-fisher-kl-curvature).

> **NOTE:**
>
> **Exercise 1 (A die with two equally probable sides)** A three-sided die shows side $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta$ and side $2$ with the same probability $\theta$. It shows side $3$ with probability $1 - 2 \theta$. These dice are a [smooth family](#def-smooth-family) on $\mathopen{}\left[0, \tfrac{1}{2}\right]\mathclose{}$.
>
> What is the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one roll of the fair die, where $\theta= \tfrac{1}{3}$?

> **NOTE:**
>
> *Solution 1*. The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one roll of the fair die is $18$. The [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the three [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are $1$, $1$, and $-2$. By [Lemma 1](#lem-information-sum),
>
> $$\begin{aligned}
> {\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}
> &= \frac{1^2}{\theta} + \frac{1^2}{\theta} + \frac{(-2)^2}{1 - 2 \theta} && \text{(one term for each side)} \\
> &= 3 + 3 + \frac{4}{1/3} && \text{(} \theta= \tfrac{1}{3} \text{)} \\
> &= 18. && \text{(add)}
> \end{aligned}
> \tag{31}$$

> **NOTE:**
>
> **Exercise 2 (The information of a prior density made from a cosine)**  
>
> Let $\theta_0$ be a number, and let $w$ be a positive number. For $\theta$ in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[\theta_0 - w, \theta_0 + w\right]\mathclose{}$, let
>
> $$\mathbb{f}(\theta) = \frac{1}{w} {\mathopen{}\left({\cos\mathopen{}\left(\frac{\pi{\mathopen{}\left(\theta - \theta_0\right)\mathclose{}}}{2 w}\right)\mathclose{}}\right)\mathclose{}}^{2}.
> \tag{32}$$
>
> This function is a [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf), because it is never negative and its [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) is $1$.
>
> Show that its [information](#def-prior-information) is $\pi^2 / w^2$.

> **NOTE:**
>
> *Solution 2*.
>
> Let $u = \pi{\mathopen{}\left(\theta - \theta_0\right)\mathclose{}} / (2 w)$, so $\mathbb{f}(\theta) = \tfrac{1}{w} {\mathopen{}\left({\cos\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2}$. The [cosine](https://morrison-lab.github.io/mds/algebra-trigonometry.html#def-cosine-sine) is zero when $u = \pm \pi/ 2$, so $\mathbb{f}$ is zero at both ends of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and it is positive between them. By the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule),
>
> $$\begin{aligned}
> \mathbb{f}'(\theta)
> &= \frac{1}{w} \cdot 2 {\cos\mathopen{}\left(u\right)\mathclose{}} \cdot\mathopen{}\left(- {\sin\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{} \cdot\frac{\pi}{2 w} && \text{(chain rule)} \\
> &= - \frac{\pi}{w^2} {\cos\mathopen{}\left(u\right)\mathclose{}} {\sin\mathopen{}\left(u\right)\mathclose{}}. && \text{(multiply)}
> \end{aligned}
> \tag{33}$$
>
> So
>
> $$\begin{aligned}
> \frac{\mathbb{f}'(\theta)^2}{\mathbb{f}(\theta)}
> &= \frac{\pi^2}{w^4} {\mathopen{}\left({\cos\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2} {\mathopen{}\left({\sin\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2} \cdot\frac{w}{{\mathopen{}\left({\cos\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2}} && \text{(substitute)} \\
> &= \frac{\pi^2}{w^3} {\mathopen{}\left({\sin\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2} && \text{(cancel)} \\
> &= \frac{\pi^2}{w^3} \mathopen{}\left(1 - {\mathopen{}\left({\cos\mathopen{}\left(u\right)\mathclose{}}\right)\mathclose{}}^{2}\right)\mathclose{} && \text{(sine and cosine)} \\
> &= \frac{\pi^2}{w^3} - \frac{\pi^2}{w^2} \mathbb{f}(\theta). && \text{(definition of } \mathbb{f}\text{)}
> \end{aligned}
> \tag{34}$$
>
> The [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) has length $2 w$, and the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of $\mathbb{f}$ is $1$:
>
> $${\mathcal{I}\mathopen{}\left(\mathbb{f}\right)\mathclose{}} = \frac{\pi^2}{w^3} \cdot 2 w - \frac{\pi^2}{w^2} = \frac{\pi^2}{w^2}.
> \tag{35}$$

> **NOTE:**
>
> **Exercise 3 (The average error with six imaginary flips)**  
>
> Let the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $T$ have the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{f}(\theta) = 30 \theta^2 (1 - \theta)^2$ on $\mathopen{}\left[0, 1\right]\mathclose{}$. Then ${\mathbb{E}\mathopen{}\left[T (1 - T)\right]\mathclose{}} = \tfrac{3}{14}$. Let $H$ be the number of heads in $n$ flips.
>
> Show that the [average mean squared error](#def-average-mse) of $\hat{\theta}= (H + 3) / (n+ 6)$ is $\tfrac{3}{14 (n+ 6)}$.

> **NOTE:**
>
> *Solution 3*.
>
> Given $T = \theta$, the number of heads $H$ is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial), with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $n\theta$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $n\theta(1 - \theta)$. The error is
>
> $$\hat{\theta}- \theta
> = \frac{H + 3 - (n+ 6) \theta}{n+ 6}
> = \frac{{\mathopen{}\left(H - n\theta\right)\mathclose{}} + 3 (1 - 2 \theta)}{n+ 6}.
> \tag{36}$$
>
> The first part of the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) has mean zero and the second part is a constant, so
>
> $$\begin{aligned}
> {\operatorname{MSE}_{\theta}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> &= \frac{n\theta(1 - \theta) + 9 (1 - 2 \theta)^2}{(n+ 6)^2} && \text{(square, and take the mean)} \\
> &= \frac{n\theta(1 - \theta) + 9 - 36 \theta(1 - \theta)}{(n+ 6)^2}. && \text{(} (1 - 2 \theta)^2 = 1 - 4 \theta(1 - \theta) \text{)}
> \end{aligned}
> \tag{37}$$
>
> Now we average over the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\hat{\theta} - T\right)\mathclose{}}^2\right]\mathclose{}}
> &= \frac{\tfrac{3}{14} n+ 9 - 36 \cdot\tfrac{3}{14}}{(n+ 6)^2} && \text{(} {\mathbb{E}\mathopen{}\left[T (1 - T)\right]\mathclose{}} = \tfrac{3}{14} \text{)} \\
> &= \frac{\tfrac{3}{14} n+ \tfrac{18}{14}}{(n+ 6)^2} && \text{(} 9 = \tfrac{126}{14} \text{)} \\
> &= \frac{\tfrac{3}{14} (n+ 6)}{(n+ 6)^2} && \text{(factor)} \\
> &= \frac{3}{14 (n+ 6)}. && \text{(cancel)}
> \end{aligned}
> \tag{38}$$

> **NOTE:**
>
> **Exercise 4 (The number of flips that every estimator needs)** Let the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads have the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) in [Example 8](#exm-van-trees). We want an [average mean squared error](#def-average-mse) of at most $0.0001$, which is the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $0.01$.
>
> Show that every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) needs at least $1992$ flips.

> **NOTE:**
>
> *Solution 4*.
>
> By [Example 8](#exm-van-trees), the [average mean squared error](#def-average-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) from $n$ flips is at least $1 / (5 n+ 40)$. If it is at most $0.0001$, then
>
> $$\begin{aligned}
> \frac{1}{5 n+ 40} &\le \frac{1}{10000} && \text{(the lower bound is at most the target)} \\
> 5 n+ 40 &\ge 10000 && \text{(take reciprocals)} \\
> n&\ge \frac{9960}{5} = 1992. && \text{(solve for } n\text{)}
> \end{aligned}
> \tag{39}$$

> **NOTE:**
>
> **Exercise 5 (Coins that are not far from fair)** A coin lands heads with a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) between $0.3$ and $0.7$, and we flip it $100$ times.
>
> What [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) does [Corollary 2](#cor-van-trees-minimax) give for the [minimax risk](minimax-lower-bounds.llms.md#def-minimax-risk)?

> **NOTE:**
>
> *Solution 5*. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is about $0.0014$. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) from $0.3$ to $0.7$ are those within $0.2$ of $0.5$. By [Example 2](#exm-coin-information) the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one flip is $1 / (\theta(1 - \theta))$, where $\theta$ is the probability of heads. For the coins in this exercise it is largest at the probabilities $0.3$ and $0.7$, where it is $1 / 0.21 \approx 4.76$. So [Corollary 2](#cor-van-trees-minimax) gives
>
> $$\frac{1}{100 \cdot 4.76 + \pi^2 / 0.2^2} \approx \frac{1}{476 + 247} \approx 0.0014.
> \tag{40}$$
>
> The [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) has [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) $0.25 / 100 = 0.0025$, so this error of an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) can be at most about $45\%$ smaller.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 11.1 and 11.2](#ref-duchi2026information)): the [Cramér–Rao lower bound](https://morrison-lab.github.io/sds/estimator-properties.html#thm-cramer-rao) and [the Van Trees inequality](van-trees-inequality.llms.md#thm-van-trees). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, sec. 11.10](#ref-cover2006elements)): [Fisher information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) and the [Cramér–Rao lower bound](https://morrison-lab.github.io/sds/estimator-properties.html#thm-cramer-rao).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
