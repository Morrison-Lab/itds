# PAC-Bayes bounds and adaptive data analysis

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

An analyst often looks at a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) first, and then decides which [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) to [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate). The largest of several [sample means](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) tends to be larger than the mean that it estimates. Two results give [upper bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the error of a sample mean chosen after seeing the sample. The first uses the [information](mutual-information.llms.md#def-mutual-information) that the choice contains about the sample. The second is a PAC-Bayes [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), which uses the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) chosen before and after seeing the sample. Both follow from [one inequality](#thm-change-of-distribution). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are in [nats](entropy.llms.md#def-nat).

# 1 Changing the distribution of a mean

> **NOTE:**
>
> **Theorem 1 (A mean under one distribution has an upper bound that uses the divergence from another)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, where $q$ is positive for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Let $g$ be a function that gives a number to each outcome. Then the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g$ under $p$ has an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that uses the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from $p$:
>
> $$\sum_{k=1}^{K} p(k) g(k) \le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) {\operatorname{exp}\mathopen{}\left\{g(k)\right\}\mathclose{}}\right)\mathclose{}}.
> \tag{1}$$
>
> The two sides are equal exactly when $p(k)$ is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $q(k) {\operatorname{exp}\mathopen{}\left\{g(k)\right\}\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Let $Z = \sum_{k=1}^{K} q(k) {\operatorname{exp}\mathopen{}\left\{g(k)\right\}\mathclose{}}$, and let $r(k) = q(k) {\operatorname{exp}\mathopen{}\left\{g(k)\right\}\mathclose{}} / Z$. Then $r$ is a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). In the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below, the term of an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with $p(k) = 0$ is $0$. Then
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}}
> &= \sum_{k=1}^{K} p(k) {\ln\mathopen{}\left(\frac{p(k)}{r(k)}\right)\mathclose{}} && \text{(definition)} \\
> &= \sum_{k=1}^{K} p(k) \mathopen{}\left({\ln\mathopen{}\left(\frac{p(k)}{q(k)}\right)\mathclose{}} - g(k) + {\ln\mathopen{}\left(Z\right)\mathclose{}}\right)\mathclose{} && \text{(formula for } r \text{)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} - \sum_{k=1}^{K} p(k) g(k) + {\ln\mathopen{}\left(Z\right)\mathclose{}}. && \text{(definition)}
> \end{aligned}
> \tag{2}$$
>
> [The divergence is never negative](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative), and it is zero only when $p = r$.

> **NOTE:**
>
> **Example 1 (A bound on the mean of a die)**  
>
> Let $q$ be a fair die. Let $p$ be a die that shows $6$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ and each other face with probability $0.1$. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $4.5$. Let $g(k) = 0.4 k$.
>
> - The left side of [Equation 1](#eq-change-of-distribution) is $0.4 \times 4.5 = 1.8$.
> - The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is about $0.294$ [nats](entropy.llms.md#def-nat), and the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on the right side is about $1.623$.
>
> The right side is about $1.917$, so the [bound](#thm-change-of-distribution) holds.

# 2 A mean chosen after seeing the data

> **NOTE:**
>
> **Definition 1 (Selection gap)**  
>
> Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) with one [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). Let $f_1, \ldots, f_K$ be [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with values between $0$ and $1$, which are fixed before the observations are made. For each $k$, let $A_k$ be the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of $f_k(X_1), \ldots, f_k(X_{n})$, and let $m_k$ be the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $f_k(X_1)$. Let $J$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with values in ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, which can depend on the observations. The **selection gap** of $J$ is
>
> $${\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (The most frequent face in a sample from Wolf’s die)**  
>
> Rudolf Wolf threw a die $20{,}000$ times ([Rau 2011](#ref-rau2011inferring), table I). We treat these throws as a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population), in which the face $6$ is the most frequent, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1966$. We draw $n$ throws from it [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt), with replacement. Let $f_k(x) = 1$ if $x = k$ and $0$ otherwise. Then $A_k$ is the fraction of the drawn throws that show $k$. Let $J$ be the most frequent face in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). If several faces tie, let $J$ be the smallest of them.
>
> For $n= 100$, $20{,}000$ simulated samples give an average of about $0.227$ for $A_J$ and about $0.178$ for $m_J$. So the [selection gap](#def-selection-gap) is about $0.049$. [Figure 1](#fig-selection-gap) shows that the gap shrinks as the sample grows.
>
> Show code
>
> ``` downlit
> # the most frequent face in samples from Wolf's 20,000 throws
> set.seed(1)
> wolf <- c(3246, 3449, 2897, 2841, 3635, 3932) / 20000
> sizes <- c(25, 50, 100, 200, 400, 800, 1600)
> simulate_choice <- function(size, draws = 20000) {
>   fractions <- t(rmultinom(draws, size, wolf)) / size
>   chosen <- max.col(fractions, ties.method = "first")
>   c(
>     sample = mean(fractions[cbind(seq_len(draws), chosen)]),
>     population = mean(wolf[chosen])
>   )
> }
> averages <- t(vapply(sizes, simulate_choice, numeric(2)))
> line_colors <- c("#0072B2", "#D55E00")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = sizes,
>   y = averages,
>   type = "b",
>   log = "x",
>   pch = c(19, 17),
>   lty = c(1, 2),
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 0.3),
>   xaxt = "n",
>   xlab = "Sample size",
>   ylab = "Average for the chosen face"
> )
> axis(1, at = sizes)
> legend(
>   "top",
>   legend = c("fraction in the sample", "probability in the population"),
>   col = line_colors,
>   pch = c(19, 17),
>   lty = c(1, 2),
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.13),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](pac-bayes-bounds_files/figure-html/selection-gap-1.svg)](pac-bayes-bounds_files/figure-html/selection-gap-1.svg "Figure 1: Average fraction of throws that show the most frequent face of the sample, and the average probability of that face in the population.")
>
> Figure 1: Average fraction of throws that show the most frequent face of the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), and the average [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of that face in the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population).

> **NOTE:**
>
> **Theorem 2 (A choice with little information about the sample has a small selection gap)**  
>
> In the setting of [Definition 1](#def-selection-gap), let the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $S = (X_1, \ldots, X_{n})$. If $J$ contains little [information](mutual-information.llms.md#def-mutual-information) about the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $S$, then the [selection gap](#def-selection-gap) is small:
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{} \le \sqrt{\frac{{\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}}}{2 n}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. We can leave out each $k$ that $J$ never takes. Let $q$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $J$. Let $s$ be a possible value of $S$. Let $p_s$ be the [conditional mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) of $J$ for the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $s$, and let $A_k(s)$ be the value of $A_k$ for this sample.
>
> Let $\lambda > 0$. We apply [Theorem 1](#thm-change-of-distribution) to $p_s$ and $q$ with $g(k) = \lambda \mathopen{}\left(A_k(s) - m_k\right)\mathclose{}$:
>
> $$\lambda \sum_{k=1}^{K} p_s(k) \mathopen{}\left(A_k(s) - m_k\right)\mathclose{}
> \le {{D_{\mathrm{KL}}}\mathopen{}\left(p_s \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) {\operatorname{exp}\mathopen{}\left\{\lambda \mathopen{}\left(A_k(s) - m_k\right)\mathclose{}\right\}\mathclose{}}\right)\mathclose{}}.
> \tag{5}$$
>
> We take the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of both sides over $S$. The mean of ${{D_{\mathrm{KL}}}\mathopen{}\left(p_S \,\Vert\, q\right)\mathclose{}}$ is ${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}}$, by the [formula for mutual information as a divergence](mutual-information.llms.md#thm-mutual-information-kl). The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) on the positive numbers, so by [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#cor-jensen-expectation-concave) the mean of the last term is at most the logarithm of the mean:
>
> $$\lambda {\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}
> \le {\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} + {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda \mathopen{}\left(A_k - m_k\right)\mathclose{}\right\}\mathclose{}}\right]\mathclose{}}\right)\mathclose{}}.
> \tag{6}$$
>
> The number $\lambda \mathopen{}\left(A_k - m_k\right)\mathclose{}$ is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) terms, $\frac{\lambda}{n} \mathopen{}\left(f_k(X_i) - m_k\right)\mathclose{}$. By [Hoeffding’s lemma](https://morrison-lab.github.io/pds/limit-theorems.html#lem-hoeffding), the mean of the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of each term is at most ${\operatorname{exp}\mathopen{}\left\{\lambda^2 / (8 n^2)\right\}\mathclose{}}$. Independent terms multiply, so the mean of ${\operatorname{exp}\mathopen{}\left\{\lambda \mathopen{}\left(A_k - m_k\right)\mathclose{}\right\}\mathclose{}}$ is at most ${\operatorname{exp}\mathopen{}\left\{\lambda^2 / (8 n)\right\}\mathclose{}}$. Then
>
> $${\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}} \le \frac{{\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}}}{\lambda} + \frac{\lambda}{8 n}.
> \tag{7}$$
>
> If ${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} > 0$, we take $\lambda = \sqrt{8 n{\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}}}$. Then the two terms are equal, and their sum is the right side of [Equation 4](#eq-selection-gap-information). If ${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} = 0$, we let $\lambda$ tend to zero.
>
> The [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $1 - f_k$ also have values between $0$ and $1$. The same proof for them gives the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on ${\mathbb{E}\mathopen{}\left[m_J - A_J\right]\mathclose{}}$.

> **NOTE:**
>
> **Corollary 1 (The selection gap has an upper bound that uses only the numbers of candidates and observations)**  
>
> In the setting of [Theorem 2](#thm-selection-gap-information), the [selection gap](#def-selection-gap) has an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that uses only the numbers of candidates and [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation):
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{} \le \sqrt{\frac{{\ln\mathopen{}\left(K\right)\mathclose{}}}{2 n}}.
> \tag{8}$$
>
> The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $J$ gives an upper bound that is at most as large:
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{} \le \sqrt{\frac{{\mathbb{H}\mathopen{}\left(J\right)\mathclose{}}}{2 n}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. The [mutual information](mutual-information.llms.md#def-mutual-information) is the [reduction in entropy](mutual-information.llms.md#thm-mutual-information-reduction), and the [conditional entropy](entropy.llms.md#def-conditional-entropy) is not negative. So
>
> $${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(J\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(J \mid S\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(J\right)\mathclose{}}.
> \tag{10}$$
>
> This [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) and [Theorem 2](#thm-selection-gap-information) give [Equation 9](#eq-selection-gap-entropy). The entropy of $J$ is [at most](mutual-information.llms.md#thm-entropy-at-most-log-values) ${\ln\mathopen{}\left(K\right)\mathclose{}}$ [nats](entropy.llms.md#def-nat), which proves [Equation 8](#eq-selection-gap-count).

> **NOTE:**
>
> **Example 3 (Bounds for the most frequent face)**  
>
> In [Example 2](#exm-selection-gap), the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) determines $J$. So ${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(J\right)\mathclose{}}$. For $n= 100$ the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $J$ is about $1.59$ [nats](entropy.llms.md#def-nat).
>
> - The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) with the entropy is $\sqrt{1.59 / 200} \approx 0.089$.
> - The upper bound with the number of faces is $\sqrt{{\ln\mathopen{}\left(6\right)\mathclose{}} / 200} \approx 0.095$.
>
> The [selection gap](#def-selection-gap) is about $0.049$. For larger samples, $J$ is the face $6$ more often, and its entropy falls. [Figure 2](#fig-selection-gap-count) shows both upper bounds.
>
> Show code
>
> ``` downlit
> # selection gap of the most frequent face, and its two bounds
> set.seed(1)
> wolf <- c(3246, 3449, 2897, 2841, 3635, 3932) / 20000
> sizes <- c(25, 50, 100, 200, 400, 800, 1600)
> gap_and_bounds <- function(size, draws = 20000) {
>   fractions <- t(rmultinom(draws, size, wolf)) / size
>   chosen <- max.col(fractions, ties.method = "first")
>   share <- as.vector(table(chosen)) / draws
>   c(
>     gap = mean(fractions[cbind(seq_len(draws), chosen)] - wolf[chosen]),
>     entropy = sqrt(-sum(share * log(share)) / (2 * size)),
>     count = sqrt(log(6) / (2 * size))
>   )
> }
> curves <- t(vapply(sizes, gap_and_bounds, numeric(3)))
> line_colors <- c("black", "#0072B2", "#D55E00")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = sizes,
>   y = curves,
>   type = "b",
>   log = "x",
>   pch = c(19, 0, 2),
>   lty = 1:3,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 0.2),
>   xaxt = "n",
>   xlab = "Sample size",
>   ylab = "Selection gap"
> )
> axis(1, at = sizes)
> legend(
>   "top",
>   legend = c("simulated gap", "entropy bound", "six-face bound"),
>   col = line_colors,
>   pch = c(19, 0, 2),
>   lty = 1:3,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.13),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](pac-bayes-bounds_files/figure-html/selection-gap-count-1.svg)](pac-bayes-bounds_files/figure-html/selection-gap-count-1.svg "Figure 2: Selection gap of the most frequent face, and the two upper bounds of Corollary 1.")
>
> Figure 2: [Selection gap](#def-selection-gap) of the most frequent face, and the two [upper bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) of [Corollary 1](#cor-selection-gap-count).

# 3 Weights chosen after seeing the data

> **NOTE:**
>
> **Lemma 1 (The squared error of one sample mean has a bounded exponential mean)**  
>
> In the setting of [Definition 1](#def-selection-gap), the [squared error](https://morrison-lab.github.io/vcods/vector-calculus-derivative-rules.html#def-squared-error) of each [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) has a [bounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) mean. For each $k$,
>
> $${\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{n\mathopen{}\left(A_k - m_k\right)\mathclose{}^2\right\}\mathclose{}}\right]\mathclose{}} \le 3.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Let $D = \mathopen{}\left|A_k - m_k\right|\mathclose{}$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of ${\operatorname{exp}\mathopen{}\left\{nt^2\right\}\mathclose{}}$ is $2 nt {\operatorname{exp}\mathopen{}\left\{nt^2\right\}\mathclose{}}$, so
>
> $${\operatorname{exp}\mathopen{}\left\{nD^2\right\}\mathclose{}} = 1 + \int_0^{\infty} 2 nt {\operatorname{exp}\mathopen{}\left\{nt^2\right\}\mathclose{}} {\mathbb{1}\mathopen{}\left(D \ge t\right)\mathclose{}} \, dt.
> \tag{12}$$
>
> We take the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of both sides. The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is not negative, so by [Tonelli’s theorem](https://morrison-lab.github.io/pds/expectation.html#thm-fubini-tonelli-measure), the mean of the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) is the integral of the mean. The mean of the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) is ${\Pr\mathopen{}\left(D \ge t\right)\mathclose{}}$, which is at most $2 {\operatorname{exp}\mathopen{}\left\{-2 nt^2\right\}\mathclose{}}$ by [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#cor-hoeffding-two-sided). So
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{nD^2\right\}\mathclose{}}\right]\mathclose{}}
> &= 1 + \int_0^{\infty} 2 nt {\operatorname{exp}\mathopen{}\left\{nt^2\right\}\mathclose{}} {\Pr\mathopen{}\left(D \ge t\right)\mathclose{}} \, dt && \text{(Tonelli)} \\
> &\le 1 + \int_0^{\infty} 4 nt {\operatorname{exp}\mathopen{}\left\{- nt^2\right\}\mathclose{}} \, dt && \text{(Hoeffding)} \\
> &= 1 + 2 = 3. && \text{(integral)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Theorem 3 (One bound holds for every weighting of the candidates at once)**  
>
> In the setting of [Definition 1](#def-selection-gap), let $q$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is positive for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and that is fixed before the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are made. Let $\alpha$ be strictly between $0$ and $1$. Then with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \alpha$, every mass function $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ satisfies
>
> $$\sum_{k=1}^{K} p(k) \mathopen{}\left(A_k - m_k\right)\mathclose{}^2 \le \frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(3 / \alpha\right)\mathclose{}}}{n}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Let $W = \sum_{k=1}^{K} q(k) {\operatorname{exp}\mathopen{}\left\{n\mathopen{}\left(A_k - m_k\right)\mathclose{}^2\right\}\mathclose{}}$. By [Lemma 1](#lem-squared-deviation), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $W$ is at most $3$. So by [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov),
>
> $${\Pr\mathopen{}\left(W \ge \frac{3}{\alpha}\right)\mathclose{}} \le \alpha.
> \tag{15}$$
>
> Suppose that $W < 3 / \alpha$. By [Theorem 1](#thm-change-of-distribution) with $g(k) = n\mathopen{}\left(A_k - m_k\right)\mathclose{}^2$, every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ satisfies
>
> $$n\sum_{k=1}^{K} p(k) \mathopen{}\left(A_k - m_k\right)\mathclose{}^2 \le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(W\right)\mathclose{}}.
> \tag{16}$$
>
> We replace $W$ by the larger number $3 / \alpha$ and divide by $n$. The [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $W < 3 / \alpha$ has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \alpha$. This event does not depend on $p$, so on this event the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) holds for every $p$ at once.

> **NOTE:**
>
> **Corollary 2 (The error of a weighted average of sample means is bounded for every weighting)**  
>
> In the setting of [Theorem 3](#thm-pac-bayes), with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \alpha$, the error of the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of [sample means](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) is [bounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$:
>
> $$\mathopen{}\left|\sum_{k=1}^{K} p(k) A_k - \sum_{k=1}^{K} p(k) m_k\right|\mathclose{} \le \sqrt{\frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {\ln\mathopen{}\left(3 / \alpha\right)\mathclose{}}}{n}}. \tag{17}$$

> **NOTE:**
>
> *Proof*. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), so by [Jensen’s inequality](https://morrison-lab.github.io/mds/algebra-convexity.html#thm-jensen),
>
> $$\mathopen{}\left(\sum_{k=1}^{K} p(k) \mathopen{}\left(A_k - m_k\right)\mathclose{}\right)\mathclose{}^2 \le \sum_{k=1}^{K} p(k) \mathopen{}\left(A_k - m_k\right)\mathclose{}^2.
> \tag{18}$$
>
> [Theorem 3](#thm-pac-bayes) gives an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) for the right side.

> **NOTE:**
>
> **Example 4 (Two faces of Wolf’s die, chosen after seeing the data)**  
>
> In [Example 2](#exm-selection-gap), Wolf’s throws were the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population). Here they are a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of $20{,}000$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) throws of one die, whose face [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are unknown. We see that the faces $5$ and $6$ came up most often, $3635$ and $3932$ times ([Rau 2011](#ref-rau2011inferring), table I). Let $q$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on the six faces, which does not depend on the throws. Let $p$ give [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ to each of the faces $5$ and $6$.
>
> - The average of the two observed fractions is $7567 / 40000 \approx 0.189$.
> - The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = {\ln\mathopen{}\left(3\right)\mathclose{}} \approx 1.099$.
> - For $\alpha= 0.05$, the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the error is $\sqrt{(1.099 + 4.094) / 20000} \approx 0.016$.
>
> So with [confidence](https://morrison-lab.github.io/sds/inference.html#def-confidence-coefficient) $0.95$, the average probability of the two faces is at least $0.173$. A fair die would have $1 / 6 \approx 0.167$. The conclusion is valid although we chose the two faces after seeing the throws.

> **NOTE:**
>
> **Corollary 3 (The error bound is smaller for a candidate with more weight in** $q$)  
>
> In the setting of [Theorem 3](#thm-pac-bayes), with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \alpha$, the error [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for each $k$ is smaller when $q(k)$ is larger:
>
> $$\mathopen{}\left|A_k - m_k\right|\mathclose{} \le \sqrt{\frac{{\ln\mathopen{}\left(1 / q(k)\right)\mathclose{}} + {\ln\mathopen{}\left(3 / \alpha\right)\mathclose{}}}{n}}. \tag{19}$$

> **NOTE:**
>
> *Proof*. We apply [Corollary 2](#cor-pac-bayes-mean) to the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ that gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$ to $k$. Its [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from $q$ is ${\ln\mathopen{}\left(1 / q(k)\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 5 (The most frequent face of Wolf’s die)**  
>
> Wolf’s die showed the face $6$ in the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) $0.1966$ of the $20{,}000$ throws. Let $\alpha= 0.05$.
>
> - If $q$ is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set), then the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the error for the face $6$ is $\sqrt{(1.792 + 4.094) / 20000} \approx 0.0172$. So the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the face $6$ is at least $0.179$.
> - If $q$ gives $0.5$ to the face $6$ and $0.1$ to each other face, then the upper bound is $\sqrt{(0.693 + 4.094) / 20000} \approx 0.0155$. This choice of $q$ is allowed only if we make it before we see the throws.
> - [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#cor-hoeffding-two-sided) with level $\alpha/ 6$ for each face, as in the [Bonferroni correction](https://morrison-lab.github.io/sds/multiple-testing.html#def-bonferroni), gives $\sqrt{{\ln\mathopen{}\left(240\right)\mathclose{}} / 40000} \approx 0.0117$.
>
> For one face chosen after seeing the throws, the Bonferroni correction gives the smallest of the three numbers. For every [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the faces at once, [Corollary 2](#cor-pac-bayes-mean) also gives an upper bound. [Figure 3](#fig-pac-bayes-one) shows the [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) with the uniform $q$ for the six faces. With [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$, these bounds hold for every face at once. The [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of the face $6$ is above $1 / 6$, and the intervals of the faces $3$ and $4$ are below it.
>
> Show code
>
> ``` downlit
> # Wolf's 20,000 throws: fraction of each face, and the bound with a uniform q
> throws <- c(3246, 3449, 2897, 2841, 3635, 3932)
> face_fraction <- throws / sum(throws)
> error_bound <- sqrt((log(6) + log(3 / 0.05)) / sum(throws))
> old_par <- par(mar = c(4, 4.5, 1, 1), las = 1)
> plot(
>   x = 1:6,
>   y = face_fraction,
>   pch = 19,
>   col = "#0072B2",
>   ylim = c(0, 0.25),
>   xlab = "Face",
>   ylab = "Fraction of throws"
> )
> segments(
>   x0 = 1:6,
>   y0 = face_fraction - error_bound,
>   y1 = face_fraction + error_bound,
>   lwd = 2,
>   col = "#0072B2"
> )
> abline(h = 1 / 6, lty = 2, lwd = 2)
> par(old_par)
> ```
>
> [![](pac-bayes-bounds_files/figure-html/pac-bayes-one-1.svg)](pac-bayes-bounds_files/figure-html/pac-bayes-one-1.svg "Figure 3: Fraction of Wolf’s throws that show each face. The bars show the error bounds of Corollary 3 for a uniform q and the level of the example. The dashed line is at 1 / 6, the probability of each face of a fair die.")
>
> Figure 3: [Fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of Wolf’s throws that show each face. The bars show the error [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Corollary 3](#cor-pac-bayes-one) for a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) $q$ and the level of the example. The dashed line is at $1 / 6$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of each face of a fair die.

# 4 Choices that depend on earlier replies

> **NOTE:**
>
> **Definition 2 (Adaptive data analysis)**  
>
> Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) with one [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), and let $f_1, \ldots, f_K$ be [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with values between $0$ and $1$. In an **adaptive data analysis** with $R$ rounds, an analyst chooses one of these functions in each round and receives a reply computed from the observations. The choice in each round can depend on the earlier replies, and on nothing else about the observations ([Duchi 2026, sec. 6.3.1](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 6 (One reply without rounding can reveal every value in the sample)**  
>
> Ten numbers are drawn [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) from the [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, \ldots, 1000\right\}\mathclose{}}$. Let $f(x) = 11^{-x}$. An analyst asks for the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and receives it without rounding. Let $c_x$ be the number of draws equal to $x$. Then ten times the reply is
>
> $$\sum_{x=1}^{1000} c_x \, 11^{-x}.
> \tag{20}$$
>
> Each $c_x$ is at most $10$, so $c_1, c_2, \ldots$ are the digits of this number in base $11$. The analyst now knows which values were drawn.
>
> After this round, the analyst chooses the function that is $1$ for the drawn values and $0$ for the other values. Its sample mean is $1$. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) in the [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) is at most $10 / 1000 = 0.01$. So the [selection gap](#def-selection-gap) is at least $0.99$ ([Duchi 2026](#ref-duchi2026information), example 6.3.4).

> **NOTE:**
>
> **Theorem 4 (The selection gap has an upper bound that depends on the number of rounds and of possible replies)**  
>
> In an [adaptive data analysis](#def-adaptive-analysis) with $R$ rounds, let each reply be one of $b$ values, and let the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values. After the last round, the analyst chooses one of the [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f_1, \ldots, f_K$. Let $J$ be the index of this function, and let the $R$ replies determine $J$. Then the [selection gap](#def-selection-gap) of $J$ has an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that depends on the number of rounds and of possible replies:
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{} \le \sqrt{\frac{R {\ln\mathopen{}\left(b\right)\mathclose{}}}{2 n}}.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. There are at most $b^R$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of replies, and each sequence leads to one final function. So $J$ has at most $b^R$ possible values, and its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) [is at most](mutual-information.llms.md#thm-entropy-at-most-log-values) ${\ln\mathopen{}\left(b^R\right)\mathclose{}} = R {\ln\mathopen{}\left(b\right)\mathclose{}}$. Then [Equation 9](#eq-selection-gap-entropy) gives the result.

> **NOTE:**
>
> **Example 7 (Replies with two decimals)**  
>
> Each reply is rounded to two decimals, so it is one of the $101$ values $0, 0.01, \ldots, 1$.
>
> - With the ten numbers of [Example 6](#exm-exact-answers) and one rounded reply, the [selection gap](#def-selection-gap) is at most $\sqrt{{\ln\mathopen{}\left(101\right)\mathclose{}} / 20} \approx 0.48$. Without rounding it can be $0.99$.
> - With $10{,}000$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) and five rounds, the selection gap is at most $\sqrt{5 {\ln\mathopen{}\left(101\right)\mathclose{}} / 20000} \approx 0.034$.
>
> The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) does not depend on the number of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from which the analyst can choose. [Figure 4](#fig-rounded-answers) shows it for one, five, and twenty rounds.
>
> Show code
>
> ``` downlit
> # upper bound on the selection gap when each reply has 101 possible values
> sample_sizes <- 10^seq(2, 5, length.out = 201)
> rounds <- c(1, 5, 20)
> gap_bounds <- sapply(rounds, function(n_rounds) {
>   sqrt(n_rounds * log(101) / (2 * sample_sizes))
> })
> round_colors <- c("#0072B2", "#D55E00", "#009E73")
> old_par <- par(mar = c(6.5, 4.5, 1, 1), las = 1)
> matplot(
>   x = sample_sizes,
>   y = gap_bounds,
>   type = "l",
>   log = "x",
>   xaxt = "n",
>   lty = 1:3,
>   lwd = 2,
>   col = round_colors,
>   ylim = c(0, 1),
>   xlab = "Number of observations",
>   ylab = "Upper bound on the selection gap"
> )
> size_ticks <- 10^(2:5)
> axis(
>   side = 1,
>   at = size_ticks,
>   labels = format(size_ticks, big.mark = ",", scientific = FALSE, trim = TRUE)
> )
> legend(
>   "bottom",
>   legend = c("1 round", "5 rounds", "20 rounds"),
>   col = round_colors,
>   lty = 1:3,
>   lwd = 2,
>   horiz = TRUE,
>   text.width = NA,
>   bty = "n",
>   inset = c(0, -0.4),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](pac-bayes-bounds_files/figure-html/rounded-answers-1.svg)](pac-bayes-bounds_files/figure-html/rounded-answers-1.svg "Figure 4: Upper bound of Theorem 4 on the selection gap, when each reply is rounded to two decimals.")
>
> Figure 4: [Upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) of [Theorem 4](#thm-rounded-answers) on the [selection gap](#def-selection-gap), when each reply is rounded to two decimals.

# 5 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and other ways to limit information). [Theorem 1](#thm-change-of-distribution) is the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in the Donsker–Varadhan [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) for [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) ([Duchi 2026](#ref-duchi2026information), theorem 6.1.1). [Bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) such as [Theorem 3](#thm-pac-bayes) are called PAC-Bayes bounds, where PAC stands for “probably approximately correct” ([Duchi 2026, chap. 6](#ref-duchi2026information)). An early source is McAllester ([2003](#ref-mcallester2003pac)). Theorem 6.2.1 of Duchi ([2026](#ref-duchi2026information)) has smaller constants, from a longer proof. The [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $q$ and $p$ are often called the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) and the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior). These names do not have their Bayesian meaning here, because $p$ can be any mass function.
>
> [Theorem 2](#thm-selection-gap-information) is a case of theorem 6.3.2 of Duchi ([2026](#ref-duchi2026information)). Russo and Zou ([2020](#ref-russo2020data)) prove a more general form. Dwork et al. ([2015](#ref-dwork2015reusable)) study [adaptive data analysis](#def-adaptive-analysis) and the reuse of a holdout set. A reply also contains less [information](mutual-information.llms.md#def-mutual-information) about the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) if we add a [random](https://morrison-lab.github.io/pds/notation.html#def-random) number to it ([Duchi 2026, sec. 6.3.3](#ref-duchi2026information)).

> **NOTE:**
>
> **Exercise 1 (A choice made without the data)**  
>
> In the setting of [Theorem 2](#thm-selection-gap-information), let $J$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $S$.
>
> Show that the [selection gap](#def-selection-gap) of $J$ is zero.

> **NOTE:**
>
> *Solution 1*.
>
> [Independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) variables have [mutual information](mutual-information.llms.md#thm-mutual-information-nonnegative) zero, so ${\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}} = 0$. By [Theorem 2](#thm-selection-gap-information), the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the [selection gap](#def-selection-gap) is at most zero.

> **NOTE:**
>
> **Exercise 2 (The best of fifty web pages)**  
>
> A company makes $50$ versions of a web page. It shows all of them to the same $2000$ visitors, who are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws from one [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population), and records which versions each visitor likes. It then reports the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of visitors who like the most popular version.
>
> Give an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) amount by which this proportion exceeds the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a new visitor likes the reported version.

> **NOTE:**
>
> *Solution 2*.
>
> [On average](https://morrison-lab.github.io/pds/expectation.html#def-expectation), the reported [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) is too high by at most about $0.031$. The excess is the [selection gap](#def-selection-gap) of the chosen version, with $K = 50$ candidates and $n= 2000$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). So [Equation 8](#eq-selection-gap-count) gives the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound)
>
> $$\sqrt{\frac{{\ln\mathopen{}\left(50\right)\mathclose{}}}{2 \times 2000}} \approx \sqrt{\frac{3.912}{4000}} \approx 0.031.
> \tag{22}$$
>
> The company can also choose the version from these visitors and then report its proportion among new visitors. The choice is then [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the visitors in the report, so the selection gap is zero by [Exercise 1](#exr-independent-choice).

> **NOTE:**
>
> **Exercise 3 (Twenty rounds with one decimal)** In the setting of [Theorem 4](#thm-rounded-answers), an analyst has $20$ rounds. Every reply is the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of the chosen function, rounded to one decimal.
>
> How many [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) make the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) in [Theorem 4](#thm-rounded-answers) at most $0.05$?

> **NOTE:**
>
> *Solution 3*. At least $9592$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are necessary. The [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) have values between $0$ and $1$, so a reply is one of the $11$ values $0, 0.1, \ldots, 1$. The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) in [Equation 21](#eq-rounded-answers) is at most $0.05$ exactly when
>
> $$n\ge \frac{20 {\ln\mathopen{}\left(11\right)\mathclose{}}}{2 \times 0.05^2} \approx 9591.6.
> \tag{23}$$

> **NOTE:**
>
> **Exercise 4 (The weights with the smallest penalized loss)**  
>
> Let $a_1, \ldots, a_K$ be the [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of $K$ candidates, let $q$ be a positive [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $\lambda > 0$.
>
> Find the mass function $p$ that minimizes
>
> $$\sum_{k=1}^{K} p(k) a_k + \frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}{\lambda}.
> \tag{24}$$

> **NOTE:**
>
> *Solution 4*.
>
> We apply [Theorem 1](#thm-change-of-distribution) with $g(k) = -\lambda a_k$ and divide by $\lambda$:
>
> $$\sum_{k=1}^{K} p(k) a_k + \frac{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}{\lambda}
> \ge -\frac{1}{\lambda} {\ln\mathopen{}\left(\sum_{k=1}^{K} q(k) {\operatorname{exp}\mathopen{}\left\{-\lambda a_k\right\}\mathclose{}}\right)\mathclose{}}.
> \tag{25}$$
>
> The right side does not depend on $p$. The two sides are equal exactly when $p(k)$ is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $q(k) {\operatorname{exp}\mathopen{}\left\{-\lambda a_k\right\}\mathclose{}}$. So the best $p$ is
>
> $$p(k) = \frac{q(k) {\operatorname{exp}\mathopen{}\left\{-\lambda a_k\right\}\mathclose{}}}{\sum_{j=1}^{K} q(j) {\operatorname{exp}\mathopen{}\left\{-\lambda a_j\right\}\mathclose{}}}.
> \tag{26}$$

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 6.1–6.3](#ref-duchi2026information)): PAC-Bayes [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) and [adaptive data analysis](pac-bayes-bounds.llms.md#def-adaptive-analysis). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Dwork, Cynthia, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth. 2015. “The Reusable Holdout: Preserving Validity in Adaptive Data Analysis.” *Science* 349 (6248): 636–38. <https://doi.org/10.1126/science.aaa9375>.

McAllester, David A. 2003. “PAC-Bayesian Stochastic Model Selection.” *Machine Learning* 51 (1): 5–21. <https://doi.org/10.1023/A:1021840411064>.

Rau, Jochen. 2011. “Inferring the Gibbs State of a Small Quantum System.” *Physical Review A* 84 (1): 012101. <https://doi.org/10.1103/PhysRevA.84.012101>.

Russo, Daniel, and James Zou. 2020. “How Much Does Your Data Exploration Overfit? Controlling Bias via Information Usage.” *IEEE Transactions on Information Theory* 66 (1): 302–23. <https://doi.org/10.1109/TIT.2019.2945779>.

Back to top
