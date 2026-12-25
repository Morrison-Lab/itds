# Concentration inequalities

Code

Published

Last modified: 2026-12-24 21:47:00 (PST)

The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a large [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is usually close to the mean of the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population). A concentration [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that it is not. The [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on this page hold for every sample size. They need a condition on the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), such as an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that contains all of its values. One section shows that the condition for the simplest of these bounds is a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) about [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are in [nats](entropy.llms.md#def-nat).

# 1 Sub-Gaussian variables

> **NOTE:**
>
> **Definition 1 (Variance proxy)**  
>
> Let $X$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$. A number ${\nu^2}> 0$ is a **variance proxy** of $X$ if for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\lambda$,
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (A Gaussian variable and a random sign)**  
>
> - Let $X$ be [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. The left side of [Equation 1](#eq-variance-proxy) equals ${\operatorname{exp}\mathopen{}\left\{\lambda^2 \sigma^2/ 2\right\}\mathclose{}}$. So the variance $\sigma^2$ is a [variance proxy](#def-variance-proxy) of $X$, and no smaller number is one.
> - Let $X$ equal $1$ or $-1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2}$ each. Its mean is $0$. For every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k\ge 0$, ${{(2k)}!} \ge 2^k{{k}!}$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda X\right\}\mathclose{}}\right]\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(\text{e}^{\lambda} + \text{e}^{-\lambda}\right)\mathclose{} && \text{(two values)} \\
> &= \sum_{k=0}^{\infty} \frac{\lambda^{2k}}{{{(2k)}!}} && \text{(the odd powers cancel)} \\
> &\le \sum_{k=0}^{\infty} \frac{(\lambda^2 / 2)^k}{{{k}!}} && \text{(larger terms)} \\
> &= {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2}{2}\right\}\mathclose{}}. && \text{(power series of the exponential)}
> \end{aligned}
> \tag{2}$$
>
> So $1$ is a variance proxy of a [random](https://morrison-lab.github.io/pds/notation.html#def-random) sign.

> **NOTE:**
>
> **Definition 2 (Sub-Gaussian random variable)**  
>
> A [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $X$ with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ is **sub-Gaussian** if it has a [variance proxy](#def-variance-proxy):
>
> $$\text{some } {\nu^2}> 0 \text{ satisfies } {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}} \text{ for every } \lambda.
> \tag{3}$$

> **NOTE:**
>
> **Theorem 1 (A variable with bounded values is sub-Gaussian)** Let every value of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $X$ be in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$. Let $\mu$ be the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $X$. Then $w^2 / 4$ is a [variance proxy](#def-variance-proxy) of $X$:
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 w^2}{8}\right\}\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $Y$ be $X$ minus the left end of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), divided by $w$. Then $Y$ is between $0$ and $1$, and $X- \mu= w{\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}$. We apply [Hoeffding’s lemma](https://morrison-lab.github.io/pds/limit-theorems.html#lem-hoeffding) to $Y$ with the number $\lambda w$:
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda w{\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}
> \le {\operatorname{exp}\mathopen{}\left\{\frac{(\lambda w)^2}{8}\right\}\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> **Example 2 (A biased coin)** A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$. Let $X$ be the number of heads in one flip. The values are in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $1$, so $\tfrac{1}{4}$ is a [variance proxy](#def-variance-proxy) of $X$.
>
> The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $X$ is $0.1 \times 0.9 = 0.09$. [Figure 1](#fig-bounded-variance-proxy) shows the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the left side of [Equation 1](#eq-variance-proxy). The curve is below $\lambda^2 / 8$ except at $\lambda= 0$, where both are $0$. At $\lambda= 6$ the curve is at about $3.1$, which is more than $0.09 \, \lambda^2 / 2 = 1.62$. So the variance is not a variance proxy of this variable.
>
> Show code
>
> ``` downlit
> # logarithm of the mean exponential of a centered biased coin
> heads_prob <- 0.1
> mgf_arg <- seq(-6, 6, length.out = 601)
> log_mgf <- log(1 - heads_prob + heads_prob * exp(mgf_arg)) -
>   heads_prob * mgf_arg
> proxy_bound <- mgf_arg^2 / 8
> variance_curve <- heads_prob * (1 - heads_prob) * mgf_arg^2 / 2
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = mgf_arg,
>   y = cbind(log_mgf, proxy_bound, variance_curve),
>   type = "l",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("black", "#0072B2", "#D55E00"),
>   xlab = expression(lambda),
>   ylab = "Logarithm of the mean exponential"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("black", "#0072B2", "#D55E00"),
>   legend = c("coin", "with variance proxy 1/4", "with variance 0.09")
> )
> par(old_par)
> ```
>
> [![](concentration-inequalities_files/figure-html/bounded-variance-proxy-1.svg)](concentration-inequalities_files/figure-html/bounded-variance-proxy-1.svg "Figure 1: The logarithm of the mean of {\operatorname{exp}\mathopen{}\left\{\lambda(X- 0.1)\right\}\mathclose{}} for a coin with probability 0.1 of heads. The curve \lambda^2 / 8 is never below it. The curve 0.09 \, \lambda^2 / 2, which uses the variance, is not.")
>
> Figure 1: The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${\operatorname{exp}\mathopen{}\left\{\lambda(X- 0.1)\right\}\mathclose{}}$ for a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$ of heads. The curve $\lambda^2 / 8$ is never below it. The curve $0.09 \, \lambda^2 / 2$, which uses the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), is not.

> **NOTE:**
>
> **Theorem 2 (Large deviations of a sub-Gaussian variable have small probability)** Let $X$ have [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and [variance proxy](#def-variance-proxy) ${\nu^2}$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $X$ is at least $t$ above its mean is at most an [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) in $-t^2$:
>
> $${\Pr\mathopen{}\left(X- \mu\ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{t^2}{2 {\nu^2}}\right\}\mathclose{}}.
> \tag{6}$$
>
> The probability of a [deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-deviation) of at least $t$ in either direction is at most twice that number:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|X- \mu\right|\mathclose{} \ge t\right)\mathclose{}} \le 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{t^2}{2 {\nu^2}}\right\}\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Let $\lambda> 0$. The [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) is increasing, so
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X- \mu\ge t\right)\mathclose{}}
> &= {\Pr\mathopen{}\left({\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}} \ge {\operatorname{exp}\mathopen{}\left\{\lambda t\right\}\mathclose{}}\right)\mathclose{}} && \text{(increasing function)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{-\lambda t\right\}\mathclose{}} {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} && \text{(Markov's inequality)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{-\lambda t+ \frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}. && \text{(variance proxy)}
> \end{aligned}
> \tag{8}$$
>
> The second step is [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov). The last [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) equals $\frac{{\nu^2}}{2} \mathopen{}\left(\lambda- \frac{t}{{\nu^2}}\right)\mathclose{}^2 - \frac{t^2}{2 {\nu^2}}$. It is smallest at $\lambda= t/ {\nu^2}$, where it is $-t^2 / (2 {\nu^2})$.
>
> The variable $-X$ has the same [variance proxy](#def-variance-proxy), because [Equation 1](#eq-variance-proxy) holds for $-\lambda$ too. So ${\Pr\mathopen{}\left(X- \mu\le -t\right)\mathclose{}}$ has the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound). We add the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

> **NOTE:**
>
> **Example 3 (The upper tail of a Gaussian variable)**  
>
> Let $Z$ be [standard Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-std-normal). The number $1$ is a [variance proxy](#def-variance-proxy) of $Z$, so ${\Pr\mathopen{}\left(Z\ge 2\right)\mathclose{}} \le \text{e}^{-2} \approx 0.135$. The actual [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is about $0.0228$. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is about six times too large, but it holds for every variable with variance proxy $1$ and [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$.

> **NOTE:**
>
> **Theorem 3 (Variance proxies of independent variables add)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and let ${\nu_{i}^2}$ be a [variance proxy](#def-variance-proxy) of $X_{i}$. Then the sum of the numbers ${\nu_{i}^2}$ is a variance proxy of the sum of the variables. For every $\lambda$,
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda\sum_{i=1}^n{\mathopen{}\left(X_{i} - {\mathbb{E}\mathopen{}\left[X_{i}\right]\mathclose{}}\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2}{2} \sum_{i=1}^n{\nu_{i}^2}\right\}\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Let $\mu_{i} = {\mathbb{E}\mathopen{}\left[X_{i}\right]\mathclose{}}$. [Functions of independent variables are independent](https://morrison-lab.github.io/pds/independence.html#thm-indpt-functions), and the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a product of independent variables is the product of their [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation). So for every $\lambda$,
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda\sum_{i=1}^n{\mathopen{}\left(X_{i} - \mu_{i}\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}
> &= \prod_{i=1}^n{\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X_{i} - \mu_{i}\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} && \text{(independence)} \\
> &\le \prod_{i=1}^n{\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu_{i}^2}}{2}\right\}\mathclose{}} && \text{(variance proxies)} \\
> &= {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2}{2} \sum_{i=1}^n{\nu_{i}^2}\right\}\mathclose{}}. && \text{(product)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Corollary 1 (A sample mean of sub-Gaussian observations is close to the true mean)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) with the same [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and the same [variance proxy](#def-variance-proxy) ${\nu^2}$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) differs from $\mu$ by at least $t$ is exponentially small in $n$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge t\right)\mathclose{}} \le 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{nt^2}{2 {\nu^2}}\right\}\mathclose{}}.
> \tag{11}$$
>
> Let $\delta$ be a number between $0$ and $1$. With probability at least $1 - \delta$, the sample mean is close to $\mu$:
>
> $$\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} < \sqrt{\frac{2 {\nu^2}}{n} {\ln\mathopen{}\left(\frac{2}{\delta}\right)\mathclose{}}}. \tag{12}$$

> **NOTE:**
>
> *Proof*. By [Theorem 3](#thm-variance-proxy-sum), the sum $n{{\bar{X}}_{n}}$ has [variance proxy](#def-variance-proxy) $n{\nu^2}$. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $n\mu$. We apply [Equation 7](#eq-sub-gaussian-tail-two-sided) to the sum with $nt$ in place of $t$. The [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is $-(nt)^2 / (2 n{\nu^2}) = -nt^2 / (2 {\nu^2})$.
>
> The right side of [Equation 11](#eq-sub-gaussian-mean) equals $\delta$ when $t$ is the right side of [Equation 12](#eq-sub-gaussian-mean-width).

> **NOTE:**
>
> **Example 4 (A poll of 1000 voters)**  
>
> We ask $n= 1000$ voters whether they support a law. Each voter is [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from the whole [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population), [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. Each reply is $1$ or $0$, so $\tfrac{1}{4}$ is a [variance proxy](#def-variance-proxy) of each reply by [Theorem 1](#thm-bounded-variance-proxy). By [Equation 12](#eq-sub-gaussian-mean-width) with $\delta= 0.05$, the fraction of supporters in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is within
>
> $$\sqrt{\frac{2 \times 0.25}{1000} {\ln\mathopen{}\left(40\right)\mathclose{}}} \approx 0.043
> \tag{13}$$
>
> of the fraction in the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$.
>
> The [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) approximation gives at most $1.96 \sqrt{0.25 / 1000} \approx 0.031$. That number is smaller, but it is only approximately correct for a finite sample. [Equation 12](#eq-sub-gaussian-mean-width) is correct for every sample size and every population fraction.

# 2 Variance proxies and divergence

> **NOTE:**
>
> **Theorem 4 (A variance proxy limits how far a mean can move for a given divergence)**  
>
> Let $q$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is positive for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and let $g$ be a function that gives a number to each outcome. Let $\mu= \sum_{k=1}^{K} q(k) {g\mathopen{}\left(k\right)\mathclose{}}$, the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g$ under $q$. Let ${\nu^2}$ be a positive number. The following two [statements](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) are equivalent.
>
> 1.  The number ${\nu^2}$ is a [variance proxy](#def-variance-proxy) of $g$ under $q$.
> 2.  For every mass function $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$,
>
> $$\mathopen{}\left|\sum_{k=1}^{K} p(k) {g\mathopen{}\left(k\right)\mathclose{}} - \mu\right|\mathclose{} \le \sqrt{2 {\nu^2}\, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}. \tag{14}$$

> **NOTE:**
>
> *Proof*. Subtracting a constant from $g$ changes neither [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition), so we can take $\mu= 0$. Let $\mu_p = \sum_{k=1}^{K} p(k) {g\mathopen{}\left(k\right)\mathclose{}}$.
>
> **From statement 1 to statement 2.** Let $\lambda> 0$. We apply the [theorem on changing the distribution of a mean](pac-bayes-bounds.llms.md#thm-change-of-distribution) to the function $\lambda g$:
>
> $$\begin{aligned}
> \lambda\mu_p
> &\le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) \, {\operatorname{exp}\mathopen{}\left\{\lambda{g\mathopen{}\left(k\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}} && \text{(theorem)} \\
> &\le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + \frac{\lambda^2 {\nu^2}}{2}. && \text{(statement 1)}
> \end{aligned}
> \tag{15}$$
>
> If the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is zero, then the two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are equal and both sides of [Equation 14](#eq-variance-proxy-divergence) are zero. Otherwise let $\lambda= \sqrt{2 {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} / {\nu^2}}$. We multiply both sides by $1 / \lambda$. Then $\mu_p \le \sqrt{2 {\nu^2}\, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$. The same steps for the function $-g$ give the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on $-\mu_p$.
>
> **From statement 2 to statement 1.** Let $\lambda$ be any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Let $p(k)$ be [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $q(k) \, {\operatorname{exp}\mathopen{}\left\{\lambda{g\mathopen{}\left(k\right)\mathclose{}}\right\}\mathclose{}}$. For this $p$, the first step of [Equation 15](#eq-variance-proxy-divergence-forward) is an equality. We use it, then statement 2, then the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) $\mathopen{}\left(\mathopen{}\left|\lambda\right|\mathclose{} \sqrt{{\nu^2}} - \sqrt{2 {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}\right)\mathclose{}^2 \ge 0$:
>
> $$\begin{aligned}
> {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) \, {\operatorname{exp}\mathopen{}\left\{\lambda{g\mathopen{}\left(k\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}}
> &= \lambda\mu_p - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \\
> &\le \mathopen{}\left|\lambda\right|\mathclose{} \sqrt{2 {\nu^2}\, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}} - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \\
> &\le \frac{\lambda^2 {\nu^2}}{2}.
> \end{aligned}
> \tag{16}$$
>
> The last step holds because the right side minus the left side is half of this square.

> **NOTE:**
>
> **Example 5 (The mean of a die that is close to fair)**  
>
> The faces of a die are in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $5$, so $\tfrac{25}{4}$ is a [variance proxy](#def-variance-proxy) of a throw of a fair die by [Theorem 1](#thm-bounded-variance-proxy). The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a fair die is $3.5$.
>
> Suppose that the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) from those of a fair die is $0.01$ [nats](entropy.llms.md#def-nat). By [Theorem 4](#thm-variance-proxy-divergence), the true mean is within $\sqrt{2 \times 6.25 \times 0.01} \approx 0.354$ of $3.5$. The largest possible change is about $0.241$. That number comes from the probabilities [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to ${\operatorname{exp}\mathopen{}\left\{\lambda x\right\}\mathclose{}}$ for the face $x$, with $\lambda$ chosen so that the divergence is $0.01$.

> **NOTE:**
>
> **Corollary 2 (Pinsker’s inequality gives Hoeffding’s lemma)**  
>
> In the setting of [Theorem 4](#thm-variance-proxy-divergence), let every value of $g$ be in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$. Then [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) that $w^2 / 4$ is a [variance proxy](#def-variance-proxy) of $g$ under $q$. For every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$,
>
> $$\mathopen{}\left|\sum_{k=1}^{K} {\mathopen{}\left(p(k) - q(k)\right)\mathclose{}} {g\mathopen{}\left(k\right)\mathclose{}}\right|\mathclose{} \le \sqrt{2 \times\frac{w^2}{4} \times{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}. \tag{17}$$

> **NOTE:**
>
> *Proof*. Let $p$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $x_0$ be the left end of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). The numbers $p(k) - q(k)$ add to $0$, so we can subtract $x_0$ from $g$ without a change to the left side of [Equation 17](#eq-pinsker-hoeffding-statement). No value of $g- x_0$ is negative or more than $w$, so
>
> $$\begin{aligned}
> \sum_{k=1}^{K} {\mathopen{}\left(p(k) - q(k)\right)\mathclose{}} {g\mathopen{}\left(k\right)\mathclose{}}
> &= \sum_{k=1}^{K} {\mathopen{}\left(p(k) - q(k)\right)\mathclose{}} \mathopen{}\left({g\mathopen{}\left(k\right)\mathclose{}} - x_0\right)\mathclose{} && \text{(sum is } 0 \text{)} \\
> &\le w\sum_{k : \, p(k) > q(k)} {\mathopen{}\left(p(k) - q(k)\right)\mathclose{}} && \text{(width)} \\
> &= w\, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} && \text{(distance)} \\
> &\le w\sqrt{\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}. && \text{(Pinsker)}
> \end{aligned}
> \tag{18}$$
>
> The last number equals $\sqrt{2 \times\frac{w^2}{4} \times{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$. The same steps with $q(k) - p(k)$ in place of $p(k) - q(k)$ give the other sign. So [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) 2 of [Theorem 4](#thm-variance-proxy-divergence) holds with ${\nu^2}= w^2 / 4$, and statement 1 follows.

# 3 Sub-exponential variables

> **NOTE:**
>
> **Definition 3 (Sub-exponential random variable)**  
>
> Let ${\nu^2}> 0$ and $b> 0$. A [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $X$ with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ is **sub-exponential** with parameters ${\nu^2}$ and $b$ if for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\lambda$ with $\mathopen{}\left|\lambda\right|\mathclose{} \le 1 / b$,
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}.
> \tag{19}$$

> **NOTE:**
>
> **Example 6 (The square of a standard Gaussian variable)**  
>
> Let $Z$ be [standard Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-std-normal). The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $Z^2$ is $1$. For $\lambda< \tfrac{1}{2}$, the mean of ${\operatorname{exp}\mathopen{}\left\{\lambda Z^2\right\}\mathclose{}}$ is $(1 - 2 \lambda)^{-1/2}$. For $\lambda\ge \tfrac{1}{2}$ it is infinite, so $Z^2$ is not [sub-Gaussian](#def-sub-gaussian).
>
> It is [sub-exponential](#def-sub-exponential) with parameters ${\nu^2}= 4$ and $b= 4$. Let $\mathopen{}\left|\lambda\right|\mathclose{} \le \tfrac{1}{4}$. Then
>
> $$\begin{aligned}
> {\ln\mathopen{}\left({\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(Z^2 - 1\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}\right)\mathclose{}}
> &= -\lambda- \tfrac{1}{2} {\ln\mathopen{}\left(1 - 2 \lambda\right)\mathclose{}} && \text{(formula above)} \\
> &= \sum_{k=2}^{\infty} \frac{(2 \lambda)^k}{2k} && \text{(power series)} \\
> &\le \frac{1}{4} \sum_{k=2}^{\infty} \mathopen{}\left|2 \lambda\right|\mathclose{}^k&& \text{(} 2k\ge 4 \text{)} \\
> &= \frac{\lambda^2}{1 - 2 \mathopen{}\left|\lambda\right|\mathclose{}} && \text{(geometric series)} \\
> &\le 2 \lambda^2. && \text{(} 2 \mathopen{}\left|\lambda\right|\mathclose{} \le \tfrac{1}{2} \text{)}
> \end{aligned}
> \tag{20}$$
>
> The last number is $\lambda^2 {\nu^2}/ 2$ with ${\nu^2}= 4$.

> **NOTE:**
>
> **Theorem 5 (Large deviations of a sub-exponential variable have small probability)**  
>
> Let $X$ be [sub-exponential](#def-sub-exponential) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and parameters ${\nu^2}$ and $b$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $X$ is at least $t$ above its mean is at most an [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) in $-t^2$ or in $-t$, whichever is larger:
>
> $${\Pr\mathopen{}\left(X- \mu\ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{1}{2} \, {\min\mathopen{}\left(\frac{t^2}{{\nu^2}}, \frac{t}{b}\right)\mathclose{}}\right\}\mathclose{}}.
> \tag{21}$$
>
> The probability that $X- \mu\le -t$ has the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).

> **NOTE:**
>
> *Proof*. Let $\lambda$ be a positive number that is at most $1 / b$. As in [Equation 8](#eq-sub-gaussian-tail-proof),
>
> $${\Pr\mathopen{}\left(X- \mu\ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\lambda t+ \frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}.
> \tag{22}$$
>
> - If $t\le {\nu^2}/ b$, then $\lambda= t/ {\nu^2}$ is allowed. The [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is $-t^2 / (2 {\nu^2})$.
> - If $t> {\nu^2}/ b$, we take $\lambda= 1 / b$. Since ${\nu^2}< tb$, the exponent is $-\frac{t}{b} + \frac{{\nu^2}}{2 b^2} < -\frac{t}{b} + \frac{t}{2 b} = -\frac{t}{2 b}$.
>
> For each value of $t$, the exponent is at most $-\frac{1}{2} \, {\min\mathopen{}\left(t^2 / {\nu^2}, t/ b\right)\mathclose{}}$. The variable $-X$ is [sub-exponential](#def-sub-exponential) with the same parameters, which gives the second [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition).

> **NOTE:**
>
> **Corollary 3 (A sample mean of sub-exponential observations is close to the true mean)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) with the same [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$, and let each be [sub-exponential](#def-sub-exponential) with parameters ${\nu^2}$ and $b$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) is at least $t$ above $\mu$ is exponentially small in $n$:
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge t\right)\mathclose{}}
> \le {\operatorname{exp}\mathopen{}\left\{-\frac{n}{2} \, {\min\mathopen{}\left(\frac{t^2}{{\nu^2}}, \frac{t}{b}\right)\mathclose{}}\right\}\mathclose{}}.
> \tag{23}$$
>
> The probability that ${{\bar{X}}_{n}} - \mu\le -t$ has the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).

> **NOTE:**
>
> *Proof*. The calculation in [Equation 10](#eq-variance-proxy-sum-proof) uses the [variance proxies](#def-variance-proxy) at the number $\lambda$ only. The same calculation holds here for every $\lambda$ with $\mathopen{}\left|\lambda\right|\mathclose{} \le 1 / b$. So the sum $n{{\bar{X}}_{n}}$ is [sub-exponential](#def-sub-exponential) with parameters $n{\nu^2}$ and $b$. We apply [Theorem 5](#thm-sub-exponential-tail) to the sum with $nt$ in place of $t$. The two numbers in the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) are $(nt)^2 / (n{\nu^2}) = nt^2 / {\nu^2}$ and $nt/ b$.

> **NOTE:**
>
> **Example 7 (Estimating a variance from 400 observations)**  
>
> Let $X_1, \ldots, X_{400}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) with known [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and unknown [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. We [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) $\sigma^2$ by the mean of the [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), $\frac{1}{400}\sum_{i=1}^{400} X_{i}^2$. This estimate divided by $\sigma^2$ is the mean of $400$ independent squares of [standard Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-std-normal) variables.
>
> By [Example 6](#exm-sub-exponential) and [Corollary 3](#cor-sub-exponential-mean), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a relative error of at least $0.3$ is at most the number
>
> $$2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{400}{2} \, {\min\mathopen{}\left(\frac{0.3^2}{4}, \frac{0.3}{4}\right)\mathclose{}}\right\}\mathclose{}} = 2 \text{e}^{-4.5} \approx 0.022.
> \tag{24}$$
>
> The actual probability, from the chi-squared [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) with $400$ [degrees of freedom](https://morrison-lab.github.io/sds/inference.html#def-chi-square-dist), is about $0.00005$.

> **NOTE:**
>
> **Theorem 6 (A bounded variable is sub-exponential with a parameter that uses its variance)**  
>
> Let every value of $X$ be in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$, and let $\sigma^2$ be its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), which we assume is positive. Then $X$ is [sub-exponential](#def-sub-exponential) with parameters $\frac{6}{5} \sigma^2$ and $2 w$. Let $\lambda$ be a number between $-1 / (2 w)$ and $1 / (2 w)$. Then
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{\tfrac{3}{5} \lambda^2 \sigma^2\right\}\mathclose{}}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. Let $\mathopen{}\left|x\right|\mathclose{} \le \tfrac{1}{2}$. The [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) [series](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) gives
>
> $$\begin{aligned}
> \text{e}^{x} - 1 - x
> &= x^2 \sum_{k=2}^{\infty} \frac{x^{k-2}}{{{k}!}} && \text{(power series)} \\
> &\le x^2 \sum_{k=2}^{\infty} \frac{(1/2)^{k-2}}{{{k}!}} && \text{(} \mathopen{}\left|x\right|\mathclose{} \le \tfrac{1}{2} \text{)} \\
> &= 4 x^2 \mathopen{}\left(\text{e}^{1/2} - \tfrac{3}{2}\right)\mathclose{} && \text{(power series at } \tfrac{1}{2} \text{)} \\
> &\le \tfrac{3}{5} x^2. && \text{(} 4 \mathopen{}\left(\text{e}^{1/2} - \tfrac{3}{2}\right)\mathclose{} \approx 0.595 \text{)}
> \end{aligned}
> \tag{26}$$
>
> Now let $\mathopen{}\left|\lambda\right|\mathclose{} \le 1 / (2 w)$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ is in the same [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) as the values. So $X$ and $\mu$ differ by at most $w$, and $\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}$ is between $-\tfrac{1}{2}$ and $\tfrac{1}{2}$. We put $\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}$ in place of $x$ in [Equation 26](#eq-exponential-second-order). Then we take the mean:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}
> &\le 1 + \lambda{\mathbb{E}\mathopen{}\left[X- \mu\right]\mathclose{}} + \tfrac{3}{5} \lambda^2 {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X - \mu\right)\mathclose{}}^2\right]\mathclose{}} && \text{(inequality)} \\
> &= 1 + \tfrac{3}{5} \lambda^2 \sigma^2&& \text{(moments)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{\tfrac{3}{5} \lambda^2 \sigma^2\right\}\mathclose{}}. && \text{(} 1 + x\le \text{e}^{x} \text{)}
> \end{aligned}
> \tag{27}$$
>
> The last [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is $\lambda^2 {\nu^2}/ 2$ with ${\nu^2}= \frac{6}{5} \sigma^2$.

> **NOTE:**
>
> **Corollary 4 (Bernstein’s inequality: a small variance gives a smaller upper bound)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) with the same [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and the same positive [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. Let every value be in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) is at least $t$ above $\mu$ has an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that uses the variance:
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge t\right)\mathclose{}}
> \le {\operatorname{exp}\mathopen{}\left\{-n\, {\min\mathopen{}\left(\frac{5 t^2}{12 \sigma^2}, \frac{t}{4 w}\right)\mathclose{}}\right\}\mathclose{}}.
> \tag{28}$$

> **NOTE:**
>
> *Proof*. By [Theorem 6](#thm-small-variance-sub-exponential), each $X_{i}$ is [sub-exponential](#def-sub-exponential) with parameters $\frac{6}{5} \sigma^2$ and $2 w$. We put these parameters into [Corollary 3](#cor-sub-exponential-mean).

> **NOTE:**
>
> **Example 8 (A rare side effect)** A side effect of a drug affects $1\%$ of patients. In a trial with $n= 2000$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) patients, what is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that at least $2\%$ of them have the side effect?
>
> Each [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is $1$ or $0$, so $w= 1$. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is $\sigma^2= 0.01 \times 0.99 = 0.0099$, and $t= 0.01$.
>
> - [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-hoeffding) does not use the variance. It gives ${\operatorname{exp}\mathopen{}\left\{-2 \times 2000 \times 0.01^2\right\}\mathclose{}} = \text{e}^{-0.4} \approx 0.67$.
> - [Corollary 4](#cor-bernstein) gives ${\operatorname{exp}\mathopen{}\left\{-2000 \times 0.0025\right\}\mathclose{}} = \text{e}^{-5} \approx 0.0067$.
> - The actual probability, from the [binomial distribution](https://morrison-lab.github.io/pds/distributions.html#def-binomial), is about $0.00005$.
>
> [Figure 2](#fig-bernstein) shows the three numbers for other values of $t$.
>
> Show code
>
> ``` downlit
> # actual upper tail of a rare event, and two upper bounds on it
> n_patients <- 2000
> effect_prob <- 0.01
> effect_var <- effect_prob * (1 - effect_prob)
> excess_count <- 0:30
> excess <- excess_count / n_patients
> actual_tail <- pbinom(
>   q = n_patients * effect_prob + excess_count - 1,
>   size = n_patients,
>   prob = effect_prob,
>   lower.tail = FALSE
> )
> hoeffding <- exp(-2 * n_patients * excess^2)
> bernstein <- exp(
>   -n_patients * pmin(5 * excess^2 / (12 * effect_var), excess / 4)
> )
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = excess,
>   y = cbind(actual_tail, bernstein, hoeffding),
>   type = "l",
>   log = "y",
>   ylim = c(1e-6, 1),
>   yaxt = "n",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("black", "#0072B2", "#D55E00"),
>   xlab = "Excess of the sample fraction over 0.01",
>   ylab = ""
> )
> axis(
>   side = 2,
>   at = 10^(-6:0),
>   labels = parse(text = paste0("10^", -6:0))
> )
> title(ylab = "Probability", line = 4)
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("black", "#0072B2", "#D55E00"),
>   legend = c("actual", "Bernstein", "Hoeffding")
> )
> par(old_par)
> ```
>
> [![](concentration-inequalities_files/figure-html/bernstein-1.svg)](concentration-inequalities_files/figure-html/bernstein-1.svg "Figure 2: The probability that the fraction with a side effect among 2000 patients is too large by at least the number on the horizontal axis, when the true probability is 0.01. Bernstein’s inequality uses the small variance, so it is much closer to the actual probability than Hoeffding’s inequality.")
>
> Figure 2: The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the fraction with a side effect among $2000$ patients is too large by at least the number on the horizontal axis, when the true probability is $0.01$. Bernstein’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) uses the small [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance), so it is much closer to the actual probability than Hoeffding’s inequality.

# 4 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). Section 4.1 of Duchi ([2026](#ref-duchi2026information)) contains most of these results. There a [variance proxy](#def-variance-proxy) is called a [sub-Gaussian](#def-sub-gaussian) parameter, [Theorem 2](#thm-sub-gaussian-tail) is [proposition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) 4.1.8, [Theorem 3](#thm-variance-proxy-sum) is proposition 4.1.9, and [Theorem 5](#thm-sub-exponential-tail) is proposition 4.1.17. [Theorem 6](#thm-small-variance-sub-exponential) is a version of example 4.1.15 for an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $w$, with a different proof. Boucheron et al. ([2013](#ref-boucheron2013concentration)) is a textbook on concentration [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality). Bobkov and Götze ([1999](#ref-bobkov1999exponential)) prove an equivalence like [Theorem 4](#thm-variance-proxy-divergence) for more general [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution).

> **NOTE:**
>
> **Exercise 1 (The variance is at most every variance proxy)** Let $X$ have [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$, [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$, and [variance proxy](#def-variance-proxy) ${\nu^2}$. For every number $x$, $\tfrac{1}{2} \mathopen{}\left(\text{e}^{x} + \text{e}^{-x}\right)\mathclose{} \ge 1 + \tfrac{1}{2} x^2$.
>
> Show that $\sigma^2\le {\nu^2}$ by adding [Equation 1](#eq-variance-proxy) for $\lambda$ and for $-\lambda$.

> **NOTE:**
>
> *Solution 1*. Let $\lambda> 0$. We put $x= \lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}$ in the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in the exercise and take the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation):
>
> $$\begin{aligned}
> 1 + \frac{\lambda^2 \sigma^2}{2}
> &= {\mathbb{E}\mathopen{}\left[1 + \tfrac{1}{2} \lambda^2 {\mathopen{}\left(X - \mu\right)\mathclose{}}^2\right]\mathclose{}} && \text{(variance)} \\
> &\le \tfrac{1}{2} {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} + \tfrac{1}{2} {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{-\lambda{\mathopen{}\left(X - \mu\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}} && \text{(inequality)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 {\nu^2}}{2}\right\}\mathclose{}}. && \text{(proxy)}
> \end{aligned}
> \tag{29}$$
>
> We subtract $1$ and multiply by $2 / \lambda^2$:
>
> $$\sigma^2\le \frac{{\operatorname{exp}\mathopen{}\left\{\lambda^2 {\nu^2}/ 2\right\}\mathclose{}} - 1}{\lambda^2 / 2}.
> \tag{30}$$
>
> The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\text{e}^{x{\nu^2}}$ at $x= 0$ is ${\nu^2}$. The right side is the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) of this function with step $\lambda^2 / 2$, so it tends to ${\nu^2}$ as $\lambda$ tends to $0$. The inequality holds for every $\lambda> 0$. Therefore $\sigma^2\le {\nu^2}$.

> **NOTE:**
>
> **Exercise 2 (The number of voters for a given error)** A poll records $1$ for a supporter of a law and $0$ for each other voter. Each voter is [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from the whole [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population), [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others.
>
> How many voters are enough for [Equation 12](#eq-sub-gaussian-mean-width) to guarantee that the fraction of supporters in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is within $0.02$ of the fraction in the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$?

> **NOTE:**
>
> *Solution 2*. By [Theorem 1](#thm-bounded-variance-proxy), $\tfrac{1}{4}$ is a [variance proxy](#def-variance-proxy) of each reply. With $\delta= 0.05$, the right side of [Equation 12](#eq-sub-gaussian-mean-width) is $\sqrt{{\ln\mathopen{}\left(40\right)\mathclose{}} / (2 n)}$. It is at most $0.02$ when
>
> $$n\ge \frac{{\ln\mathopen{}\left(40\right)\mathclose{}}}{2 \times 0.02^2} \approx 4611.1.
> \tag{31}$$
>
> So $4612$ voters are enough.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 4.1](#ref-duchi2026information)): [sub-Gaussian](concentration-inequalities.llms.md#def-sub-gaussian) and [sub-exponential](concentration-inequalities.llms.md#def-sub-exponential) variables. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Boucheron et al. ([2013](#ref-boucheron2013concentration)): a textbook on concentration [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).

# References

Bobkov, Sergey G., and Friedrich Götze. 1999. “Exponential Integrability and Transportation Cost Related to Logarithmic Sobolev Inequalities.” *Journal of Functional Analysis* 163 (1): 1–28. <https://doi.org/10.1006/jfan.1998.3326>.

Boucheron, Stéphane, Gábor Lugosi, and Pascal Massart. 2013. *Concentration Inequalities: A Nonasymptotic Theory of Independence*. Oxford University Press. <https://doi.org/10.1093/acprof:oso/9780199535255.001.0001>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
