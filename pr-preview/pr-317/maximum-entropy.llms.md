# Maximum entropy and exponential families

Code

Published

Last modified: 2026-12-24 23:42:52 (PST)

Suppose that we know only the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic), and we want a [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) that assumes nothing else. One choice is the distribution with the largest [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) among all those with that mean. Unless the mean is the least or the greatest possible value, this distribution is a member of an [exponential family](https://morrison-lab.github.io/sds/exponential-families.html#def-exponential-family). When the mean is the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of some [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) in this [family](#def-statistic-family) picks the same distribution. Both facts follow from [one equation](#thm-divergence-decomposition) for the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are in [nats](entropy.llms.md#def-nat).

# 1 Many distributions with one mean

> **NOTE:**
>
> **Definition 1 (Mean constraint)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) that gives a number ${T\mathopen{}\left(x\right)\mathclose{}}$ to each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $x$ in ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $m$ be a number. A [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ satisfies the **mean constraint** $m$ for $T$ if the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under $p$ is $m$:
>
> $$\sum_{x=1}^{K} p(x) {T\mathopen{}\left(x\right)\mathclose{}} = m.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Many dice have mean 4.5)**  
>
> Jaynes asked for the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the six faces of a die when all we know is that its long-run average is $4.5$ ([Enk 2014, sec. 1](#ref-vanenk2014brandeis)). The [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) is the face value ${T\mathopen{}\left(x\right)\mathclose{}} = x$, on $K = 6$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Many dice satisfy the [mean constraint](#def-mean-constraint) $4.5$. Two of them are:
>
> - a die that shows only $3$ and $6$, each with probability $0.5$;
> - a die that shows $6$ with probability $0.5$ and each other face with probability $0.1$.
>
> The first die has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\ln\mathopen{}\left(2\right)\mathclose{}} \approx 0.693$ [nats](entropy.llms.md#def-nat). The second die has entropy about $1.498$ nats.

> **NOTE:**
>
> **Definition 2 (Maximum entropy distribution)**  
>
> A **maximum entropy distribution** for a [mean constraint](#def-mean-constraint) is a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) that satisfies the constraint and has the largest [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of all those that satisfy it ([Duchi 2026, sec. 14.4](#ref-duchi2026information); [Wikipedia contributors 2026](#ref-wikipedia_maximum_entropy_distribution)).

> **NOTE:**
>
> **Example 2 (With no information, the maximum entropy distribution is uniform)**  
>
> Let ${T\mathopen{}\left(x\right)\mathclose{}} = 0$ for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $x$, and let $m = 0$. Then every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) satisfies the [mean constraint](#def-mean-constraint). [A mass function that is positive for](mutual-information.llms.md#thm-entropy-at-most-log-values) $k$ outcomes has entropy at most ${\ln\mathopen{}\left(k\right)\mathclose{}}$, with equality only when those $k$ outcomes have equal [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). The largest of these numbers is ${\ln\mathopen{}\left(K\right)\mathclose{}}$, and only the [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on all $K$ outcomes attains it. So the [maximum entropy distribution](#def-maximum-entropy-distribution) is uniform.

# 2 The exponential family of a statistic

> **NOTE:**
>
> **Definition 3 (Log-partition function of a statistic)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **log-partition function** of $T$ gives each number $\eta$ the number
>
> $${A\mathopen{}\left(\eta\right)\mathclose{}} \stackrel{\text{def}}{=}{\ln\mathopen{}\left(\sum_{x=1}^{K} {\operatorname{exp}\mathopen{}\left\{\eta{T\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> **Example 3 (Two values of the log-partition function of a die)**  
>
> Let ${T\mathopen{}\left(x\right)\mathclose{}} = x$ for the faces of a die. Then
>
> $$\begin{aligned}
> {A\mathopen{}\left(0\right)\mathclose{}} &= {\ln\mathopen{}\left(1 + 1 + \cdots + 1\right)\mathclose{}} = {\ln\mathopen{}\left(6\right)\mathclose{}}, \\
> {A\mathopen{}\left({\ln\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{}} &= {\ln\mathopen{}\left(2 + 4 + \cdots + 64\right)\mathclose{}} = {\ln\mathopen{}\left(126\right)\mathclose{}}.
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Definition 4 (Exponential family of a statistic)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **exponential family of** $T$ has one [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for each number $\eta$:
>
> $$p_{\eta}(x) = {\operatorname{exp}\mathopen{}\left\{\eta{T\mathopen{}\left(x\right)\mathclose{}} - {A\mathopen{}\left(\eta\right)\mathclose{}}\right\}\mathclose{}}.
> \tag{4}$$
>
> The [log-partition function](#def-log-partition) $A$ makes the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) add up to $1$. These mass functions are an [exponential family](https://morrison-lab.github.io/sds/exponential-families.html#def-exponential-family) with [natural parameter](https://morrison-lab.github.io/sds/exponential-families.html#def-natural-parameter) $\eta$. The factor that does not depend on $\eta$ is $1$ for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome).

> **NOTE:**
>
> **Example 4 (A die whose faces double in probability)**  
>
> Let ${T\mathopen{}\left(x\right)\mathclose{}} = x$ for the faces of a die. At $\eta= 0$ every face has the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so $p_0$ is a fair die. At $\eta= {\ln\mathopen{}\left(2\right)\mathclose{}}$, each face is twice as probable as the face before it, so the probabilities are $\tfrac{1}{63}, \tfrac{2}{63}, \tfrac{4}{63}, \tfrac{8}{63}, \tfrac{16}{63}, \tfrac{32}{63}$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of this die is $\tfrac{321}{63} \approx 5.10$.

> **NOTE:**
>
> **Lemma 1 (Exactly one member of the family has a given mean)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is not [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant), and let $m$ be a number strictly between its least value and its greatest value. Then the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under the member $p_{\eta}$ of the [exponential family of](#def-statistic-family) $T$ is $m$ for exactly one number $\eta$:
>
> $$\sum_{x=1}^{K} p_{\eta}(x) {T\mathopen{}\left(x\right)\mathclose{}} = m.
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let ${\mu\mathopen{}\left(\eta\right)\mathclose{}}$ be the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under $p_{\eta}$. The [derivative of the log-partition function is the mean](https://morrison-lab.github.io/sds/exponential-families.html#thm-log-partition-mean), and [its second derivative is the variance](https://morrison-lab.github.io/sds/exponential-families.html#thm-log-partition-variance). So the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\mu$ is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $T$ under $p_{\eta}$. This variance is positive, because every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) has positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) and $T$ is not constant. So $\mu$ increases strictly, and it equals $m$ for at most one $\eta$.
>
> Let $x^{*}$ be an outcome with the greatest value of $T$. For an outcome $x$ with a smaller value,
>
> $$\frac{p_{\eta}(x)}{p_{\eta}(x^{*})} = {\operatorname{exp}\mathopen{}\left\{- \eta\mathopen{}\left({T\mathopen{}\left(x^{*}\right)\mathclose{}} - {T\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}\right\}\mathclose{}}.
> \tag{6}$$
>
> This [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) tends to zero as $\eta$ grows. So ${\mu\mathopen{}\left(\eta\right)\mathclose{}}$ tends to the greatest value of $T$. In the same way, ${\mu\mathopen{}\left(\eta\right)\mathclose{}}$ tends to the least value of $T$ as $\eta$ tends to $-\infty$. The function $\mu$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so it takes every value strictly between these two [limits](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit), including $m$.

> **NOTE:**
>
> **Example 5 (The member of the family with mean 4.5)**  
>
> For a die with ${T\mathopen{}\left(x\right)\mathclose{}} = x$, [Figure 1](#fig-family-mean) shows the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of each member of the [family](#def-statistic-family). At $\eta= 0$ the die is fair, and the mean is $3.5$. The mean is $4.5$ at $\eta\approx 0.371$.
>
> Show code
>
> ``` downlit
> # mean of each member of the exponential family of a die
> faces <- 1:6
> family_mean <- function(natural_parameter) {
>   weights <- exp(natural_parameter * faces)
>   sum(faces * weights) / sum(weights)
> }
> natural_parameters <- seq(-3, 3, length.out = 301)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = natural_parameters,
>   y = vapply(natural_parameters, family_mean, numeric(1)),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(1, 6),
>   xlab = "Natural parameter",
>   ylab = "Mean of the die"
> )
> abline(h = 4.5, lwd = 2, lty = 2, col = "#D55E00")
> par(old_par)
> ```
>
> [![](maximum-entropy_files/figure-html/family-mean-1.svg)](maximum-entropy_files/figure-html/family-mean-1.svg "Figure 1: Mean of a die in the exponential family of the face value, for each natural parameter. The dashed line is at 4.5.")
>
> Figure 1: [Mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a die in the [exponential family of the face value](#def-statistic-family), for each [natural parameter](https://morrison-lab.github.io/sds/exponential-families.html#def-natural-parameter). The dashed line is at $4.5$.

# 3 The largest entropy

> **NOTE:**
>
> **Theorem 1 (The divergence to a member of the family is a sum of two divergences)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, let $m$ be a number, and let $p_{\eta}$ be a member of the [exponential family of](#def-statistic-family) $T$ that satisfies the [mean constraint](#def-mean-constraint) $m$. Then for every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ that satisfies the same constraint, and for every member $p_{\eta'}$ of the [family](#def-statistic-family),
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta'}\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\eta} \,\Vert\, p_{\eta'}\right)\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. By [Definition 4](#def-statistic-family),
>
> $${\ln\mathopen{}\left(\frac{p_{\eta}(x)}{p_{\eta'}(x)}\right)\mathclose{}}
> = (\eta- \eta') {T\mathopen{}\left(x\right)\mathclose{}} - {A\mathopen{}\left(\eta\right)\mathclose{}} + {A\mathopen{}\left(\eta'\right)\mathclose{}}.
> \tag{8}$$
>
> The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the right side is the same under $p$ and under $p_{\eta}$, because $T$ has mean $m$ under both. So the left side also has the same mean under both:
>
> $$\sum_{x=1}^{K} p(x) {\ln\mathopen{}\left(\frac{p_{\eta}(x)}{p_{\eta'}(x)}\right)\mathclose{}}
> = \sum_{x=1}^{K} p_{\eta}(x) {\ln\mathopen{}\left(\frac{p_{\eta}(x)}{p_{\eta'}(x)}\right)\mathclose{}}
> = {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\eta} \,\Vert\, p_{\eta'}\right)\mathclose{}}.
> \tag{9}$$
>
> In the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below, the term of an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with $p(x) = 0$ is $0$. Then
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta'}\right)\mathclose{}}
> &= \sum_{x=1}^{K} p(x) {\ln\mathopen{}\left(\frac{p(x)}{p_{\eta'}(x)}\right)\mathclose{}} && \text{(definition)} \\
> &= \sum_{x=1}^{K} p(x) {\ln\mathopen{}\left(\frac{p(x)}{p_{\eta}(x)}\right)\mathclose{}} + \sum_{x=1}^{K} p(x) {\ln\mathopen{}\left(\frac{p_{\eta}(x)}{p_{\eta'}(x)}\right)\mathclose{}} && \text{(logarithm of a product)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\eta} \,\Vert\, p_{\eta'}\right)\mathclose{}}. && \text{(equal means)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 6 (The divergence from a die to a fair die is a sum)**  
>
> Let $p$ be the second die in [Example 1](#exm-mean-constraint), which shows $6$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ and has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $4.5$. Let $p_{\eta}$ be the member of the [family](#def-statistic-family) with mean $4.5$, and let $p_0$ be a fair die. In [nats](entropy.llms.md#def-nat), the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from $p$ to $p_{\eta}$ is about $0.116$, and the divergence from $p_{\eta}$ to $p_0$ is about $0.178$. By [Theorem 1](#thm-divergence-decomposition), the divergence from $p$ to the fair die is their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), about $0.294$.

> **NOTE:**
>
> **Corollary 1 (The maximum entropy distribution is in the exponential family)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is not [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant), let $m$ be a number strictly between its least value and its greatest value, and let $p_{\eta}$ be the member of the [exponential family of](#def-statistic-family) $T$ that satisfies the [mean constraint](#def-mean-constraint) $m$. Then every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ that satisfies the constraint has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)
>
> $${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}} - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta}\right)\mathclose{}}.
> \tag{11}$$
>
> The member $p_{\eta}$ is the only [maximum entropy distribution](#def-maximum-entropy-distribution) for the constraint.

> **NOTE:**
>
> *Proof*. By [Lemma 1](#lem-family-mean), there is exactly one such $p_{\eta}$. The member $p_0$ gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 / K$ to every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), so the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from any [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $q$ to $p_0$ is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p_0\right)\mathclose{}} = \sum_{x=1}^{K} q(x) {\ln\mathopen{}\left(K q(x)\right)\mathclose{}} = {\ln\mathopen{}\left(K\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(q\right)\mathclose{}}.
> \tag{12}$$
>
> The case $\eta' = 0$ of [Theorem 1](#thm-divergence-decomposition) has two divergences to $p_0$. Replacing both of them gives
>
> $${\ln\mathopen{}\left(K\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta}\right)\mathclose{}} + {\ln\mathopen{}\left(K\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}}.
> \tag{13}$$
>
> Solving for ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$ gives [Equation 11](#eq-maximum-entropy). The [divergence is never negative](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative), and it is zero only when $p = p_{\eta}$.

> **NOTE:**
>
> **Example 7 (The die with mean 4.5 and the largest entropy)**  
>
> By [Example 5](#exm-family-mean), the member of the [family](#def-statistic-family) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $4.5$ has $\eta\approx 0.371$. Its [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are about $0.054$, $0.079$, $0.114$, $0.165$, $0.240$, and $0.347$. By [Corollary 1](#cor-maximum-entropy), it has the largest [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of all dice with mean $4.5$, about $1.614$ [nats](entropy.llms.md#def-nat). A fair die has entropy ${\ln\mathopen{}\left(6\right)\mathclose{}} \approx 1.792$ nats.
>
> [Figure 2](#fig-maximum-entropy-die) compares it with the second die in [Example 1](#exm-mean-constraint), whose entropy is about $1.498$ nats. The difference, about $0.116$ nats, is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [Example 6](#exm-divergence-decomposition).
>
> Show code
>
> ``` downlit
> # two dice with mean 4.5
> faces <- 1:6
> mean_gap <- function(natural_parameter) {
>   weights <- exp(natural_parameter * faces)
>   sum(faces * weights) / sum(weights) - 4.5
> }
> fitted_parameter <- uniroot(mean_gap, c(0, 1), tol = 1e-10)$root
> weights <- exp(fitted_parameter * faces)
> face_probs <- rbind(weights / sum(weights), c(rep(0.1, 5), 0.5))
> bar_colors <- c("#0072B2", "#E69F00")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> barplot(
>   height = face_probs,
>   beside = TRUE,
>   names.arg = faces,
>   col = bar_colors,
>   border = NA,
>   ylim = c(0, 0.5),
>   xlab = "Face",
>   ylab = "Probability"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   border = NA,
>   fill = bar_colors,
>   legend = c("maximum entropy die", "other die")
> )
> par(old_par)
> ```
>
> [![](maximum-entropy_files/figure-html/maximum-entropy-die-1.svg)](maximum-entropy_files/figure-html/maximum-entropy-die-1.svg "Figure 2: Probabilities of the six faces for two dice with mean 4.5.")
>
> Figure 2: [Probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the six faces for two dice with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $4.5$.

# 4 Maximum likelihood

> **NOTE:**
>
> **Corollary 2 (Maximum likelihood in the family gives the maximum entropy distribution)**  
>
> Let $x_1, \ldots, x_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from an unknown member of the [exponential family of](#def-statistic-family) $T$. Suppose that the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of ${T\mathopen{}\left(x_1\right)\mathclose{}}, \ldots, {T\mathopen{}\left(x_{n}\right)\mathclose{}}$ is strictly between the least value and the greatest value of $T$. Then the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) $\hat{\eta}$ of the [natural parameter](https://morrison-lab.github.io/sds/exponential-families.html#def-natural-parameter) is the only number for which the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under the member $p_{\hat{\eta}}$ is the sample mean:
>
> $$\sum_{x=1}^{K} p_{\hat{\eta}}(x) {T\mathopen{}\left(x\right)\mathclose{}} = \frac{1}{n}\sum_{i=1}^{n} {T\mathopen{}\left(x_i\right)\mathclose{}}.
> \tag{14}$$
>
> The member $p_{\hat{\eta}}$ is the [maximum entropy distribution](#def-maximum-entropy-distribution) for the [mean constraint](#def-mean-constraint) given by the sample mean.

> **NOTE:**
>
> *Proof*. By [Lemma 1](#lem-family-mean), exactly one number $\hat{\eta}$ satisfies [Equation 14](#eq-moment-matching). We show that it has the greatest [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik).
>
> Let $\mathop{\hat{\mathbb{p}}}\nolimits$ be the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) of the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). By [the relation between maximum likelihood and divergence](kl-divergence.llms.md#thm-maximum-likelihood-kl-divergence), the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik) is largest at the number $\eta'$ with the least [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, p_{\eta'}\right)\mathclose{}}$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under $\mathop{\hat{\mathbb{p}}}\nolimits$ is the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean), so $\mathop{\hat{\mathbb{p}}}\nolimits$ and $p_{\hat{\eta}}$ satisfy the same [mean constraint](#def-mean-constraint). By [Theorem 1](#thm-divergence-decomposition),
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, p_{\eta'}\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, p_{\hat{\eta}}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\hat{\eta}} \,\Vert\, p_{\eta'}\right)\mathclose{}}.
> \tag{15}$$
>
> Only the last term depends on $\eta'$. This [divergence](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative) is zero when $\eta' = \hat{\eta}$. It is positive for every other $\eta'$, because by [Lemma 1](#lem-family-mean) the member $p_{\eta'}$ then has another [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) and so differs from $p_{\hat{\eta}}$. So the divergence from $\mathop{\hat{\mathbb{p}}}\nolimits$ is least only at $\hat{\eta}$. By [Corollary 1](#cor-maximum-entropy), $p_{\hat{\eta}}$ is the [maximum entropy distribution](#def-maximum-entropy-distribution).

> **NOTE:**
>
> **Example 8 (20,000 throws of a real die)**  
>
> In the 19th century, the astronomer Rudolf Wolf threw a die $20{,}000$ times. The faces $1$ to $6$ came up $3246$, $3449$, $2897$, $2841$, $3635$, and $3932$ times. We computed these counts from the fractions in table I of Rau ([2011](#ref-rau2011inferring)). Jaynes suggested two defects of the die ([Rau 2011, sec. V](#ref-rau2011inferring)). The faces $3$ and $4$ are opposite each other. They came up least, so the die may have been slightly too long in that direction. The spots were cut out of the faces, so the faces with more spots may have been lighter. We begin with the first defect.
>
> Let ${T\mathopen{}\left(x\right)\mathclose{}} = 1$ for the faces $3$ and $4$, and let ${T\mathopen{}\left(x\right)\mathclose{}} = 0$ for the other faces. The [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of $T$ is the fraction of throws that show $3$ or $4$. This fraction is $5738 / 20000 = 0.2869$. By [Corollary 2](#cor-maximum-likelihood-entropy), the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) in the [exponential family of](#def-statistic-family) $T$ is the [maximum entropy distribution](#def-maximum-entropy-distribution) with the same [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation). By [Equation 4](#eq-statistic-family), faces with the same value of $T$ have the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). So the faces $3$ and $4$ share the probability $0.2869$ equally, and each has about $0.143$. The other four faces share the remaining $0.7131$ equally, and each has about $0.178$.
>
> Let $\mathop{\hat{\mathbb{p}}}\nolimits$ be the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) of the throws. Among all [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), $\mathop{\hat{\mathbb{p}}}\nolimits$ has the greatest [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik), by [the relation between maximum likelihood and divergence](kl-divergence.llms.md#thm-maximum-likelihood-kl-divergence). The proof of this relation shows that $n$ times the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from $\mathop{\hat{\mathbb{p}}}\nolimits$ to a model is the difference between the [log-likelihoods](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) of $\mathop{\hat{\mathbb{p}}}\nolimits$ and of the model. So $2 n$ times the divergence is the [likelihood ratio statistic](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lrt-stat) that compares the model with all mass functions. For a fair die it is about $271$. [Theorem 1](#thm-divergence-decomposition) splits it into two parts:
>
> $$2 n{{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, p_0\right)\mathclose{}}
> = 2 n{{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, p_{\hat{\eta}}\right)\mathclose{}} + 2 n{{D_{\mathrm{KL}}}\mathopen{}\left(p_{\hat{\eta}} \,\Vert\, p_0\right)\mathclose{}}
> \approx 72 + 199 = 271.
> \tag{16}$$
>
> So one number, the fraction of throws that show $3$ or $4$, accounts for $199$ of the $271$. The second defect corresponds to the face value, ${T\mathopen{}\left(x\right)\mathclose{}} = x$. The same calculation with this $T$ accounts for only $66$ of the $271$. Together, the two [statistics](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) account for about $262$ ([Rau 2011](#ref-rau2011inferring), table II). [Figure 3](#fig-wolf-die) shows how far the observed fractions and the models are from a fair die.
>
> Show code
>
> ``` downlit
> # Wolf's die: observed fractions and two maximum entropy models
> faces <- 1:6
> throws <- c(3246, 3449, 2897, 2841, 3635, 3932)
> observed <- throws / sum(throws)
> fit_family <- function(statistic) {
>   mean_gap <- function(natural_parameter) {
>     weights <- exp(natural_parameter * statistic)
>     sum(statistic * weights) / sum(weights) - sum(statistic * observed)
>   }
>   fitted_parameter <- uniroot(mean_gap, c(-5, 5), tol = 1e-10)$root
>   weights <- exp(fitted_parameter * statistic)
>   weights / sum(weights)
> }
> models <- cbind(
>   observed,
>   fit_family(as.numeric(faces %in% c(3, 4))),
>   fit_family(faces)
> )
> point_colors <- c("black", "#0072B2", "#D55E00")
> point_shapes <- c(19, 0, 2)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = faces,
>   y = models - 1 / 6,
>   type = "p",
>   pch = point_shapes,
>   col = point_colors,
>   cex = 1.5,
>   lwd = 2,
>   ylim = c(-0.035, 0.035),
>   xlab = "Face",
>   ylab = "Probability minus 1/6"
> )
> abline(h = 0, lty = 3, lwd = 2)
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(point_shapes, NA),
>   lty = c(NA, NA, NA, 3),
>   col = c(point_colors, "black"),
>   legend = c("observed", "faces 3 and 4", "face value", "fair die")
> )
> par(old_par)
> ```
>
> [![](maximum-entropy_files/figure-html/wolf-die-1.svg)](maximum-entropy_files/figure-html/wolf-die-1.svg "Figure 3: Difference from a fair die, for the observed fractions of 20{,}000 throws of Wolf’s die and for the maximum entropy distributions of two choices of T.")
>
> Figure 3: Difference from a fair die, for the observed fractions of $20{,}000$ throws of Wolf’s die and for the [maximum entropy distributions](#def-maximum-entropy-distribution) of two choices of $T$.

# 5 The worst case

> **NOTE:**
>
> **Corollary 3 (The maximum entropy distribution has the smallest worst-case cross-entropy)**  
>
> Let $T$ be a [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is not [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant), let $m$ be a number strictly between its least value and its greatest value, and let $p_{\eta}$ be the member of the [exponential family of](#def-statistic-family) $T$ that satisfies the [mean constraint](#def-mean-constraint) $m$. Then every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ that satisfies the constraint has the same [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy):
>
> $${\mathbb{H}\mathopen{}\left(p, p_{\eta}\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}}.
> \tag{17}$$
>
> For every other mass function $q$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, the cross-entropy ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is greater than ${\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}}$ for at least one $p$ that satisfies the constraint.

> **NOTE:**
>
> *Proof*. [The cross-entropy is the entropy plus the divergence](source-coding.llms.md#thm-cross-entropy-decomposition). [Corollary 1](#cor-maximum-entropy) gives the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $p$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, p_{\eta}\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p_{\eta}\right)\mathclose{}} && \text{(decomposition)} \\
> &= {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}}. && \text{(entropy of } p \text{)}
> \end{aligned}
> \tag{18}$$
>
> For another [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $q$, take $p = p_{\eta}$. If $q$ is positive for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), then by the same decomposition
>
> $${\mathbb{H}\mathopen{}\left(p_{\eta}, q\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\eta} \,\Vert\, q\right)\mathclose{}}.
> \tag{19}$$
>
> The [divergence](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative) is positive because $q \ne p_{\eta}$. If $q$ is zero for some outcome, then the cross-entropy is infinite.

> **NOTE:**
>
> **Example 9 (The mean loss of three forecasts for a die with mean 4.5)**  
>
> We forecast the next throw of a die. We know only that its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $4.5$. The [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of a forecast $q$ is $-{\ln\mathopen{}\left(q(x)\right)\mathclose{}}$ when the face $x$ comes up. Let $p$ be the true [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of the die. Then the mean loss of $q$ is the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$.
>
> - The [maximum entropy distribution](#def-maximum-entropy-distribution) has mean loss about $1.614$ for every die with mean $4.5$.
> - The uniform forecast has mean loss ${\ln\mathopen{}\left(6\right)\mathclose{}} \approx 1.792$ for every die.
> - The third forecast gives $0.5$ to the face $6$ and $0.1$ to each other face. Its mean loss is about $1.498$ if it is the true mass function. Its mean loss is ${\ln\mathopen{}\left(10\right)\mathclose{}} \approx 2.303$ if the true die shows only $4$ and $5$, each with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$.

# 6 Densities

> **NOTE:**
>
> **Lemma 2 (The entropy of a density is at most its cross-entropy)**  
>
> Let $X$ be a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) with [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{f}$, and let $g$ be a density that is positive wherever $\mathbb{f}$ is positive. If the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ and the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) of $g$ relative to $\mathbb{f}$ are both finite, then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le - \int \mathbb{f}(x) {\ln\mathopen{}\left(g(x)\right)\mathclose{}} \, dx.
> \tag{20}$$
>
> The two sides are equal only when $\mathbb{f}$ and $g$ are [equal almost everywhere](https://morrison-lab.github.io/mds/measures-lp-spaces.html#def-equal-almost-everywhere).

> **NOTE:**
>
> *Proof*. By [a bound on the logarithm](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent), ${\ln\mathopen{}\left(t\right)\mathclose{}} \le t - 1$ for every $t > 0$, with equality only at $t = 1$. We take $t = g(x) / \mathbb{f}(x)$ and multiply by $\mathbb{f}(x)$. Every number $x$ below satisfies $\mathbb{f}(x) > 0$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \int \mathbb{f}(x) {\ln\mathopen{}\left(g(x)\right)\mathclose{}} \, dx
> &= \int \mathbb{f}(x) {\ln\mathopen{}\left(\frac{g(x)}{\mathbb{f}(x)}\right)\mathclose{}} \, dx && \text{(logarithm of a ratio)} \\
> &\le \int g(x) \, dx - \int \mathbb{f}(x) \, dx && \text{(bound on the logarithm)} \\
> &\le 1 - 1 = 0. && \text{(} g \text{ has total at most 1 there)}
> \end{aligned}
> \tag{21}$$
>
> If the two sides of [Equation 20](#eq-density-cross-entropy) are equal, then both steps are equalities. The first step then gives $g(x) = \mathbb{f}(x)$ for [almost every](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) $x$ with $\mathbb{f}(x) > 0$. The second step gives $g(x) = 0$ for almost every other $x$.

> **NOTE:**
>
> **Theorem 2 (The Gaussian distribution has the largest entropy for its mean and variance)**  
>
> Let $X$ be a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$, positive [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$, and finite [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le \tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{}}.
> \tag{22}$$
>
> The two sides are equal exactly when $X$ has a [Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal).

> **NOTE:**
>
> *Proof*. Let $\mathbb{f}$ be the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of $X$, and let $g$ be the density of the [Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. Then
>
> $$\begin{aligned}
> - \int \mathbb{f}(x) {\ln\mathopen{}\left(g(x)\right)\mathclose{}} \, dx
> &= \int \mathbb{f}(x) \mathopen{}\left(\tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}} + \frac{{\mathopen{}\left(x - \mu\right)\mathclose{}}^2}{2 \sigma^2}\right)\mathclose{} \, dx && \text{(Gaussian density)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}} + \frac{\sigma^2}{2 \sigma^2} && \text{(definition of the variance)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}} + \tfrac{1}{2} {\ln\mathopen{}\left(\text{e}\right)\mathclose{}} && \text{(} {\ln\mathopen{}\left(\text{e}\right)\mathclose{}} = 1 \text{)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{}}. && \text{(logarithm of a product)}
> \end{aligned}
> \tag{23}$$
>
> For $\mathbb{f}= g$, the left side is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $g$. So $g$ makes the two sides of [Equation 22](#eq-normal-maximum-entropy) equal.
>
> For any $X$, [Lemma 2](#lem-density-cross-entropy) gives [Equation 22](#eq-normal-maximum-entropy), with equality only when $\mathbb{f}$ and $g$ are [equal almost everywhere](https://morrison-lab.github.io/mds/measures-lp-spaces.html#def-equal-almost-everywhere). In that case $X$ has the same Gaussian distribution.

> **NOTE:**
>
> **Example 10 (Three densities with variance 1)**  
>
> [Figure 4](#fig-normal-maximum-entropy) shows three [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$. Their [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are:
>
> - ${\ln\mathopen{}\left(\sqrt{12}\right)\mathclose{}} \approx 1.242$ [nats](entropy.llms.md#def-nat) for the [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform) between $-\sqrt{3}$ and $\sqrt{3}$;
> - $1 + {\ln\mathopen{}\left(\sqrt{2}\right)\mathclose{}} \approx 1.347$ nats for the [Laplace distribution](https://morrison-lab.github.io/pds/distributions.html#def-laplace);
> - $\tfrac{1}{2} {\ln\mathopen{}\left(2 \pi\text{e}\right)\mathclose{}} \approx 1.419$ nats for the [Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal), the largest possible by [Theorem 2](#thm-normal-maximum-entropy).
>
> Show code
>
> ``` downlit
> # three densities with mean 0 and variance 1
> values <- seq(-4, 4, length.out = 2001)
> densities <- cbind(
>   dnorm(values),
>   exp(-sqrt(2) * abs(values)) / sqrt(2),
>   dunif(values, min = -sqrt(3), max = sqrt(3))
> )
> curve_colors <- c("#0072B2", "#D55E00", "#009E73")
> curve_types <- c(1, 2, 3)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = values,
>   y = densities,
>   type = "l",
>   lwd = 2,
>   lty = curve_types,
>   col = curve_colors,
>   ylim = c(0, 0.75),
>   xlab = "Value",
>   ylab = "Density"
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
>   legend = c("Gaussian", "Laplace", "uniform")
> )
> par(old_par)
> ```
>
> [![](maximum-entropy_files/figure-html/normal-maximum-entropy-1.svg)](maximum-entropy_files/figure-html/normal-maximum-entropy-1.svg "Figure 4: Densities of three distributions with mean 0 and variance 1.")
>
> Figure 4: [Densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of three [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$.

# 7 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and what the method does not say). Jaynes proposed [maximum entropy distributions](#def-maximum-entropy-distribution) as a general method of inference ([Jaynes 1957](#ref-jaynes1957information)). [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 14.4.7 of Duchi ([2026](#ref-duchi2026information)) is [Corollary 1](#cor-maximum-entropy) for a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of [statistics](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) and for [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf). In the same book, Proposition 14.4.11 is about [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle), and Proposition 19.1.2 covers [Corollary 3](#cor-worst-case-cross-entropy).
>
> The method does not say which statistic to use. The answer depends on this choice, as [Example 8](#exm-wolf-die) shows. Van Enk cites criticisms of Jaynes’s solution for the die with mean $4.5$, and gives two other solutions ([Enk 2014](#ref-vanenk2014brandeis)).

> **NOTE:**
>
> **Exercise 1 (A die with three faces)** A die has the faces $1$, $2$, and $3$, and its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $\tfrac{11}{7}$.
>
> Which [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) with mean $\tfrac{11}{7}$ has the largest [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)?

> **NOTE:**
>
> *Solution 1*.
>
> The faces $1$, $2$, and $3$ have the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{4}{7}$, $\tfrac{2}{7}$, and $\tfrac{1}{7}$. By [Corollary 1](#cor-maximum-entropy), the answer is the member of the [exponential family of](#def-statistic-family) ${T\mathopen{}\left(x\right)\mathclose{}} = x$ with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\tfrac{11}{7}$. In each member, the probability of a face is the probability of the face before it times $r = \text{e}^{\eta}$. So the probabilities are [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $1$, $r$, and $r^2$, and the mean is
>
> $$\frac{1 + 2r + 3r^2}{1 + r + r^2} = \frac{11}{7}.
> \tag{24}$$
>
> We multiply by both [denominators](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) and move every term to one side:
>
> $$10 r^2 + 3 r - 4 = (2r - 1)(5r + 4) = 0.
> \tag{25}$$
>
> The only positive solution is $r = \tfrac{1}{2}$. The probabilities are then proportional to $4$, $2$, and $1$, which add to $7$.

> **NOTE:**
>
> **Exercise 2 (Entropy from the log-partition function)**  
>
> Let $p_{\eta}$ be a member of the [exponential family of](#def-statistic-family) $T$, and let $m$ be the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ under it.
>
> Show that its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is ${A\mathopen{}\left(\eta\right)\mathclose{}} - \eta m$.

> **NOTE:**
>
> *Solution 2*.
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p_{\eta}\right)\mathclose{}}
> &= - \sum_{x=1}^{K} p_{\eta}(x) {\ln\mathopen{}\left(p_{\eta}(x)\right)\mathclose{}} && \text{(definition)} \\
> &= - \sum_{x=1}^{K} p_{\eta}(x) \mathopen{}\left(\eta{T\mathopen{}\left(x\right)\mathclose{}} - {A\mathopen{}\left(\eta\right)\mathclose{}}\right)\mathclose{} && \text{(definition of the family)} \\
> &= {A\mathopen{}\left(\eta\right)\mathclose{}} - \eta m. && \text{(the probabilities add up to 1)}
> \end{aligned}
> \tag{26}$$
>
> For the die with $m = 4.5$, the [natural parameter](https://morrison-lab.github.io/sds/exponential-families.html#def-natural-parameter) is about $0.3710$ and the [log-partition function](#def-log-partition) is about $3.2833$, so the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is about $3.2833 - 0.3710 \times 4.5 \approx 1.614$ [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> **Exercise 3 (A statistic with two values)**  
>
> A [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) $T$ is $1$ for $s$ of the $K$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) and $0$ for the others, where $s$ is at least $1$ and less than $K$. Let $m$ be a number strictly between $0$ and $1$.
>
> Show that the [maximum entropy distribution](#def-maximum-entropy-distribution) for the [mean constraint](#def-mean-constraint) $m$ is
>
> $$p(x) = \begin{cases}
> \dfrac{m}{s} & \text{if } {T\mathopen{}\left(x\right)\mathclose{}} = 1, \\
> \dfrac{1 - m}{K - s} & \text{if } {T\mathopen{}\left(x\right)\mathclose{}} = 0.
> \end{cases}
> \tag{27}$$

> **NOTE:**
>
> *Solution 3*.
>
> By [Corollary 1](#cor-maximum-entropy), the [maximum entropy distribution](#def-maximum-entropy-distribution) is a member $p_{\eta}$ of the [exponential family of](#def-statistic-family) $T$. By [Equation 4](#eq-statistic-family), $p_{\eta}(x)$ depends on $x$ only through ${T\mathopen{}\left(x\right)\mathclose{}}$. So the $s$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with ${T\mathopen{}\left(x\right)\mathclose{}} = 1$ have equal [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and the other $K - s$ outcomes have equal probabilities. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $T$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the probabilities of the $s$ outcomes, so this sum is $m$, and each of the $s$ outcomes has probability $m / s$. The other $K - s$ outcomes share the remaining probability, $1 - m$.

> **NOTE:**
>
> **Exercise 4 (The largest entropy for a positive variable with a given mean)**  
>
> Let $X$ be a positive [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $1 / {\lambda}$ and finite [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).
>
> Show that the entropy of $X$ is at most $1 - {\ln\mathopen{}\left({\lambda}\right)\mathclose{}}$, and that the [exponential distribution](https://morrison-lab.github.io/pds/random-variables.html#def-exponential) with [rate](https://morrison-lab.github.io/pds/distributions.html#def-event-rate) ${\lambda}$ is the only [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) that attains this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

> **NOTE:**
>
> *Solution 4*.
>
> Let $\mathbb{f}$ be the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of $X$, and let $g(x) = {\lambda}{\operatorname{exp}\mathopen{}\left\{- {\lambda}x\right\}\mathclose{}}$ be the density of the [exponential distribution](https://morrison-lab.github.io/pds/random-variables.html#def-exponential) for $x > 0$. Then
>
> $$\begin{aligned}
> - \int_0^{\infty} \mathbb{f}(x) {\ln\mathopen{}\left(g(x)\right)\mathclose{}} \, dx
> &= \int_0^{\infty} \mathbb{f}(x) \mathopen{}\left({\lambda}x - {\ln\mathopen{}\left({\lambda}\right)\mathclose{}}\right)\mathclose{} \, dx && \text{(definition of } g \text{)} \\
> &= {\lambda}\cdot\frac{1}{{\lambda}} - {\ln\mathopen{}\left({\lambda}\right)\mathclose{}} && \text{(the mean of } X \text{)} \\
> &= 1 - {\ln\mathopen{}\left({\lambda}\right)\mathclose{}}. && \text{(cancel)}
> \end{aligned}
> \tag{28}$$
>
> For $\mathbb{f}= g$, the left side is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $g$. So $g$ attains the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).
>
> For any $X$, [Lemma 2](#lem-density-cross-entropy) says that the entropy is at most $1 - {\ln\mathopen{}\left({\lambda}\right)\mathclose{}}$, with equality only when $\mathbb{f}$ and $g$ are [equal almost everywhere](https://morrison-lab.github.io/mds/measures-lp-spaces.html#def-equal-almost-everywhere). In that case $X$ has the exponential distribution.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 14.4](#ref-duchi2026information)): [exponential families](https://morrison-lab.github.io/sds/exponential-families.html#def-exponential-family) and [maximum entropy distributions](maximum-entropy.llms.md#def-maximum-entropy-distribution). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, secs. 12.1 and 12.2](#ref-cover2006elements)): [maximum entropy distributions](maximum-entropy.llms.md#def-maximum-entropy-distribution), with examples.
> - MacKay ([2003](#ref-mackay2003information), exercise 22.13): an exercise on [maximum entropy distributions](maximum-entropy.llms.md#def-maximum-entropy-distribution) and [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) in [exponential families](https://morrison-lab.github.io/sds/exponential-families.html#def-exponential-family), with warnings about some uses of the first.

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Enk, Steven J. van. 2014. “The Brandeis Dice Problem and Statistical Mechanics.” *Studies in History and Philosophy of Science Part B: Studies in History and Philosophy of Modern Physics* 48: 1–6. <https://doi.org/10.1016/j.shpsb.2014.08.007>.

Jaynes, E. T. 1957. “Information Theory and Statistical Mechanics.” *Physical Review* 106 (4): 620–30. <https://doi.org/10.1103/PhysRev.106.620>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Rau, Jochen. 2011. “Inferring the Gibbs State of a Small Quantum System.” *Physical Review A* 84 (1): 012101. <https://doi.org/10.1103/PhysRevA.84.012101>.

Wikipedia contributors. 2026. *Maximum Entropy Probability Distribution — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Maximum_entropy_probability_distribution>.

Back to top
