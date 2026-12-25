# Loss functions and generalized entropy

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 11:09:45 (PST)

The [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is the smallest [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score) that a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) can have. Every other [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) has a smallest [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) too, or an [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of it. This page calls that number the [entropy of the loss](#def-loss-entropy). The drop in this [entropy](#def-loss-entropy) says how much a [predictor](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) tells us about an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Every [proper scoring rule](proper-scoring-rules.llms.md#def-proper-scoring-rule) is built from a [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on), which is minus its entropy. The excess [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of a wrong forecast is then a [Bregman divergence](#def-bregman-divergence). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).

# 1 The entropy of a loss

> **NOTE:**
>
> **Definition 1 (Zero-one score)**  
>
> Let ${c\mathopen{}\left(q\right)\mathclose{}}$ be the most probable [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) under a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$, or the smallest such value if there are several. The **zero-one score** of $q$ for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$ is
>
> $${L\mathopen{}\left(q, y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{1}\mathopen{}\left(y\ne {c\mathopen{}\left(q\right)\mathclose{}}\right)\mathclose{}}
> \tag{1}$$
>
> ([Duchi 2026](#ref-duchi2026information), example 14.1.3). It is $1$ for a wrong [guess](fano-inequality.llms.md#def-guess) and $0$ for a correct one.

> **NOTE:**
>
> **Example 1 (Guessing who survived the Titanic)**  
>
> Of the $2201$ people on the Titanic, $711$ survived ([Dawson 1995](#ref-dawson1995unusual)), as [an earlier example](proper-scoring-rules.llms.md#exm-titanic-forecasts) says. The [forecast](proper-scoring-rules.llms.md#def-probability-forecast) that gives everyone the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of surviving $711 / 2201 \approx 0.323$ [guesses](fano-inequality.llms.md#def-guess) that nobody survived. Its [zero-one score](#def-zero-one-score) is $1$ for each of the $711$ survivors, so its average score is $0.323$.

> **NOTE:**
>
> **Definition 2 (Entropy of a loss, generalized entropy)**  
>
> Let $L$ be a [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) that takes a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) and an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). On this page, its [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) may also be negative or $+\infty$. An outcome with the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0$ adds $0$ to the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk), even when its [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is infinite. Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **entropy of the loss** $L$, or **generalized entropy**, is the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) over all forecasts:
>
> $${{\mathbb{H}_{L}}\mathopen{}\left(p\right)\mathclose{}} \stackrel{\text{def}}{=}\inf_{q} {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> \tag{2}$$
>
> ([Duchi 2026, sec. 14.1.2](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 2 (The entropy of a loss that is not proper)**  
>
> [An earlier example](proper-scoring-rules.llms.md#exm-linear-score) shows that the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) ${L\mathopen{}\left(q, y\right)\mathclose{}} = 1 - {q\mathopen{}\left(y\right)\mathclose{}}$ is not [proper](proper-scoring-rules.llms.md#def-proper-scoring-rule). Let ${p\mathopen{}\left(1\right)\mathclose{}} = 0.7$ and ${p\mathopen{}\left(2\right)\mathclose{}} = 0.3$. Then the true [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) has the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) $0.42$. A [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$ has the expected loss
>
> $$1 - 0.7 {q\mathopen{}\left(1\right)\mathclose{}} - 0.3 {q\mathopen{}\left(2\right)\mathclose{}}.
> \tag{3}$$
>
> It is smallest at ${q\mathopen{}\left(1\right)\mathclose{}} = 1$. The [entropy of the loss](#def-loss-entropy) is therefore $0.3$, not $0.42$.

> **NOTE:**
>
> **Theorem 1 (Three scores have simple entropies)**  
>
> Let $p$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$.
>
> - The [entropy](#def-loss-entropy) of the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score) is the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat).
> - The entropy of the [Brier score](proper-scoring-rules.llms.md#def-brier-score) is $1 - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2$.
> - The entropy of the [zero-one score](#def-zero-one-score) is $1 - \max_{k} {p\mathopen{}\left(k\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. The [logarithmic score](proper-scoring-rules.llms.md#thm-logarithmic-excess) and the [Brier score](proper-scoring-rules.llms.md#thm-brier-excess) are [strictly proper](proper-scoring-rules.llms.md#def-strictly-proper), so for both of them the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) is the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score of $p$. For the logarithmic score, the expected score of $p$ is ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$ by the [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).
>
> For the [Brier score](proper-scoring-rules.llms.md#def-brier-score), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}$ is ${p\mathopen{}\left(k\right)\mathclose{}}$, so each term of the expected score is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}}
> &= \sum_{k=1}^{K} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} && \text{(definition of the score)} \\
> &= \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left(1 - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{} && \text{(variance of an indicator)} \\
> &= 1 - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2. && \text{(the probabilities add to } 1 \text{)}
> \end{aligned}
> \tag{4}$$
>
> For the [zero-one score](#def-zero-one-score), the expected score of a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$ is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong [guess](fano-inequality.llms.md#def-guess):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> &= 1 - {p\mathopen{}\left({c\mathopen{}\left(q\right)\mathclose{}}\right)\mathclose{}} \\
> &\ge 1 - \max_{k} {p\mathopen{}\left(k\right)\mathclose{}}.
> \end{aligned}
> \tag{5}$$
>
> The last two lines are equal for the forecast $q= p$.

> **NOTE:**
>
> **Example 3 (Three entropies of a coin)** Let $Y$ have two [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let ${p\mathopen{}\left(1\right)\mathclose{}} = \pi$. The [entropy](#def-loss-entropy) of the [Brier score](proper-scoring-rules.llms.md#def-brier-score) is $2 \pi\mathopen{}\left(1 - \pi\right)\mathclose{}$, and the entropy of the [zero-one score](#def-zero-one-score) is the smaller of $\pi$ and $1 - \pi$. [Figure 1](#fig-loss-entropies) draws them with the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). All three are $0$ for a certain [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and all three are largest at $\pi= 0.5$.
>
> Show code
>
> ``` downlit
> # least expected score of a two-valued outcome, for three scores
> prob_one <- seq(0, 1, length.out = 501)
> surprisal_part <- function(prob) ifelse(prob == 0, 0, -prob * log(prob))
> least_scores <- cbind(
>   surprisal_part(prob_one) + surprisal_part(1 - prob_one),
>   2 * prob_one * (1 - prob_one),
>   pmin(prob_one, 1 - prob_one)
> )
> line_colors <- c("#D55E00", "#0072B2", "#009E73")
> line_types <- c(1, 2, 4)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = prob_one,
>   y = least_scores,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 0.75),
>   xlab = "Probability of the first value",
>   ylab = "Least expected score"
> )
> legend(
>   "top",
>   legend = c("logarithmic score", "Brier score", "zero-one score"),
>   col = line_colors,
>   lty = line_types,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.14),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](loss-functions-and-entropy_files/figure-html/loss-entropies-1.svg)](loss-functions-and-entropy_files/figure-html/loss-entropies-1.svg "Figure 1: The curves are the entropies of the logarithmic score, the Brier score, and the zero-one score for an outcome with two values.")
>
> Figure 1: The curves are the [entropies](#def-loss-entropy) of the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), the [Brier score](proper-scoring-rules.llms.md#def-brier-score), and the [zero-one score](#def-zero-one-score) for an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with two [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization).

> **NOTE:**
>
> **Theorem 2 (The entropy of a loss is concave)** Let the [entropy](#def-loss-entropy) ${\mathbb{H}_{L}}$ be finite for every [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Let $p_1$ and $p_2$ be two of these mass functions, and let $\alpha\in \mathopen{}\left[0, 1\right]\mathclose{}$. The entropy of a [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) is at least the same weighted average of the entropies:
>
> $${{\mathbb{H}_{L}}\mathopen{}\left(\alpha p_1 + \mathopen{}\left(1 - \alpha\right)\mathclose{} p_2\right)\mathclose{}} \ge \alpha{{\mathbb{H}_{L}}\mathopen{}\left(p_1\right)\mathclose{}} + \mathopen{}\left(1 - \alpha\right)\mathclose{} {{\mathbb{H}_{L}}\mathopen{}\left(p_2\right)\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Fix a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$. Its [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) under $\alpha p_1 + \mathopen{}\left(1 - \alpha\right)\mathclose{} p_2$ is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of its expected losses under $p_1$ and $p_2$:
>
> $$\begin{aligned}
> &\sum_{k=1}^{K} \mathopen{}\left(\alpha p_1\mathopen{}\left(k\right)\mathclose{} + \mathopen{}\left(1 - \alpha\right)\mathclose{} p_2\mathopen{}\left(k\right)\mathclose{}\right)\mathclose{} {L\mathopen{}\left(q, k\right)\mathclose{}} \\
> &\quad = \alpha\sum_{k=1}^{K} p_1\mathopen{}\left(k\right)\mathclose{} {L\mathopen{}\left(q, k\right)\mathclose{}} + \mathopen{}\left(1 - \alpha\right)\mathclose{} \sum_{k=1}^{K} p_2\mathopen{}\left(k\right)\mathclose{} {L\mathopen{}\left(q, k\right)\mathclose{}} \\
> &\quad \ge \alpha{{\mathbb{H}_{L}}\mathopen{}\left(p_1\right)\mathclose{}} + \mathopen{}\left(1 - \alpha\right)\mathclose{} {{\mathbb{H}_{L}}\mathopen{}\left(p_2\right)\mathclose{}}.
> \end{aligned}
> \tag{7}$$
>
> The last line does not depend on $q$, so it is also a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) over $q$.

> **NOTE:**
>
> **Example 4 (Mixing two groups of passengers)**  
>
> Of the $470$ women and girls on the Titanic, $344$ survived. Of the $1731$ men and boys, $367$ survived ([Dawson 1995](#ref-dawson1995unusual)). The [entropy](#def-loss-entropy) of the [zero-one score](#def-zero-one-score) is $126 / 470$ for the first group and $367 / 1731$ for the second. The first group is the fraction $\alpha= 470 / 2201$ of all the people, so the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the two entropies is $\mathopen{}\left(126 + 367\right)\mathclose{} / 2201 \approx 0.224$. The entropy for the two groups together is $711 / 2201 \approx 0.323$, which is larger, as [Theorem 2](#thm-loss-entropy-concave) says.

# 2 The information in a predictor

> **NOTE:**
>
> **Definition 3 (Information measured by a loss)**  
>
> Let $X$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $Y$ have values in ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Let $p$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$, and let $p_{x}$ be its [conditional mass function](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-pmf) given $X= x$. The **information about** $Y$ in $X$, measured by the loss $L$, is
>
> $${{\mathbb{I}_{L}}\mathopen{}\left(X ; Y\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{H}_{L}}\mathopen{}\left(p\right)\mathclose{}} - {\mathbb{E}\mathopen{}\left[{{\mathbb{H}_{L}}\mathopen{}\left(p_{X}\right)\mathclose{}}\right]\mathclose{}}
> \tag{8}$$
>
> ([Duchi 2026, sec. 14.1.3](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 5 (A passenger’s sex tells us who survived)**  
>
> Choose a person on the Titanic [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). Let $X$ be the person’s sex, and let $Y$ say whether the person survived. Measure [information](#def-loss-information) by the [zero-one score](#def-zero-one-score). [Example 4](#exm-loss-entropy-concave) gives both terms of the [definition](#def-loss-information):
>
> $$\begin{aligned}
> {{\mathbb{I}_{L}}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= \frac{711}{2201} - \frac{493}{2201} \\
> &= \frac{218}{2201} \\
> &\approx 0.099.
> \end{aligned}
> \tag{9}$$
>
> Knowing the sex of each person prevents $218$ wrong [guesses](fano-inequality.llms.md#def-guess) out of $2201$.

> **NOTE:**
>
> **Theorem 3 (A predictor never has negative information)** Let the [entropy](#def-loss-entropy) ${\mathbb{H}_{L}}$ be finite. Then the [information about](#def-loss-information) $Y$ in $X$ is not negative:
>
> $${{\mathbb{I}_{L}}\mathopen{}\left(X ; Y\right)\mathclose{}} \ge 0.
> \tag{10}$$
>
> For the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), it is the [mutual information](mutual-information.llms.md#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> *Proof*. Fix a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$ that ignores $X$. Given $X= x$, its [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) is at least ${{\mathbb{H}_{L}}\mathopen{}\left(p_{x}\right)\mathclose{}}$. The [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over $X$ gives
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}} \ge {\mathbb{E}\mathopen{}\left[{{\mathbb{H}_{L}}\mathopen{}\left(p_{X}\right)\mathclose{}}\right]\mathclose{}}.
> \tag{11}$$
>
> The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the left side over $q$ is ${{\mathbb{H}_{L}}\mathopen{}\left(p\right)\mathclose{}}$.
>
> For the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), the two terms of [Equation 8](#eq-loss-information) are the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$ and the [conditional entropy](entropy.llms.md#thm-conditional-entropy-average) ${\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}}$ by [Theorem 1](#thm-loss-entropies). [Their difference is the mutual information](mutual-information.llms.md#thm-mutual-information-reduction). An earlier page shows the same fact for forecasts: $X$ makes the least [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) logarithmic score smaller by [the mutual information](proper-scoring-rules.llms.md#thm-forecast-information). It makes the least expected [Brier score](proper-scoring-rules.llms.md#def-brier-score) smaller by [a sum of variances](proper-scoring-rules.llms.md#thm-forecast-variance).

> **NOTE:**
>
> **Example 6 (Information that the zero-one score misses)**  
>
> Consider only the $1731$ men and boys on the Titanic. The chunk finds the [information about](#def-loss-information) who survived in two [predictors](https://morrison-lab.github.io/sds/model-validation.html#def-covariate), with the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), the [Brier score](proper-scoring-rules.llms.md#def-brier-score), and the [zero-one score](#def-zero-one-score). The first predictor is the kind of ticket: first, second, or third, or none for the crew. The second is whether the person was a child or an adult.
>
> Show code
>
> ``` downlit
> least_expected_scores <- function(survival) {
>   death <- 1 - survival
>   c(
>     logarithmic = -survival * log(survival) - death * log(death),
>     brier = 1 - survival^2 - death^2,
>     zero_one = min(survival, death)
>   )
> }
> information <- function(predictor) {
>   counts <- apply(Titanic[, "Male", , ], c(predictor, "Survived"), sum)
>   weight <- rowSums(counts) / sum(counts)
>   within <- vapply(
>     counts[, "Yes"] / rowSums(counts),
>     least_expected_scores,
>     numeric(3)
>   )
>   overall <- least_expected_scores(sum(counts[, "Yes"]) / sum(counts))
>   overall - drop(within %*% weight)
> }
> male_information <- rbind(
>   class = information("Class"),
>   age = information("Age")
> )
> round(male_information, 4)
> ```
>
>     #>       logarithmic  brier zero_one
>     #> class      0.0082 0.0058        0
>     #> age        0.0056 0.0045        0
>
> The [zero-one score](#def-zero-one-score) finds no [information](#def-loss-information) in either predictor. In each of the six groups, most of the people died, so the best [guess](fano-inequality.llms.md#def-guess) is always the same. The other two [scores](proper-scoring-rules.llms.md#def-proper-scoring-rule) find information in both, because the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of surviving differs between the groups.

# 3 Proper scoring rules from convex functions

> **NOTE:**
>
> **Definition 4 (Subgradient of a function of a mass function)**  
>
> Let $\Omega$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) values of the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that are positive everywhere. Let $q$ be one of these mass functions. A **subgradient** of $\Omega$ at $q$ consists of numbers ${{g_{q}}\mathopen{}\left(1\right)\mathclose{}}, \ldots, {{g_{q}}\mathopen{}\left(K\right)\mathclose{}}$ such that
>
> $${\Omega\mathopen{}\left(p\right)\mathclose{}} \ge {\Omega\mathopen{}\left(q\right)\mathclose{}} + \sum_{k=1}^{K} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}
> \tag{12}$$
>
> for every mass function $p$ that is positive everywhere ([Duchi 2026, sec. 14.1.1](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 7 (A subgradient of the sum of squared probabilities)**  
>
> Let ${\Omega\mathopen{}\left(q\right)\mathclose{}} = \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}}^2$. The numbers ${{g_{q}}\mathopen{}\left(k\right)\mathclose{}} = 2 {q\mathopen{}\left(k\right)\mathclose{}}$ are a [subgradient](#def-subgradient) of $\Omega$ at $q$, because the left side of [Equation 12](#eq-subgradient) minus the right side is not negative:
>
> $$\sum_{k=1}^{K} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}}^2 - {q\mathopen{}\left(k\right)\mathclose{}}^2 - 2 {q\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}\right)\mathclose{}
> = \sum_{k=1}^{K} {\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}
> \ge 0.
> \tag{13}$$

> **NOTE:**
>
> **Theorem 4 (Every proper loss is built from a convex function)** Consider only [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that are positive everywhere, and only [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) with finite values, which may be negative. The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) in [Definition 2](#def-loss-entropy) is then over these [forecasts](proper-scoring-rules.llms.md#def-probability-forecast) only.
>
> 1.  Let $\Omega$ be a [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) with a [subgradient](#def-subgradient) ${g_{q}}$ at every $q$. Then the loss
>
>     $${L\mathopen{}\left(q, y\right)\mathclose{}} = \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} - {\Omega\mathopen{}\left(q\right)\mathclose{}} - {{g_{q}}\mathopen{}\left(y\right)\mathclose{}}
>     \tag{14}$$
>
>     is a [proper scoring rule](proper-scoring-rules.llms.md#def-proper-scoring-rule), and its [entropy](#def-loss-entropy) is $-\Omega$.
>
> 2.  Let $L$ be a proper scoring rule. Then $L$ has the form of [Equation 14](#eq-proper-loss-convex), with $\Omega= -{\mathbb{H}_{L}}$ and ${{g_{q}}\mathopen{}\left(k\right)\mathclose{}} = -{L\mathopen{}\left(q, k\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. *Part 1.* Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. The [expected value](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${{g_{q}}\mathopen{}\left(Y\right)\mathclose{}}$ is $\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}}$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> &= \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} - {\Omega\mathopen{}\left(q\right)\mathclose{}} - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} && \text{(expected value)} \\
> &= -{\Omega\mathopen{}\left(q\right)\mathclose{}} - \sum_{k=1}^{K} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{} && \text{(combine the sums)} \\
> &\ge -{\Omega\mathopen{}\left(p\right)\mathclose{}}. && \text{(subgradient)}
> \end{aligned}
> \tag{15}$$
>
> The two sides are equal when the [forecast](proper-scoring-rules.llms.md#def-probability-forecast) is $p$ itself. So $p$ has the smallest [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk), which is $-{\Omega\mathopen{}\left(p\right)\mathclose{}}$.
>
> *Part 2.* Let $\Omega= -{\mathbb{H}_{L}}$ and ${{g_{q}}\mathopen{}\left(k\right)\mathclose{}} = -{L\mathopen{}\left(q, k\right)\mathclose{}}$. The [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is [proper](proper-scoring-rules.llms.md#def-proper-scoring-rule), so its [entropy](#def-loss-entropy) at $q$ is the expected loss of $q$ when the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) has the mass function $q$:
>
> $${\Omega\mathopen{}\left(q\right)\mathclose{}} = \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}}.
> \tag{16}$$
>
> This sum is finite. The proof of [Theorem 2](#thm-loss-entropy-concave) also works when all the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are positive everywhere, so $\Omega$ is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on).
>
> By [Equation 16](#eq-proper-loss-convex-entropy), the right side of [Equation 14](#eq-proper-loss-convex) is $-{{g_{q}}\mathopen{}\left(y\right)\mathclose{}}$, which is ${L\mathopen{}\left(q, y\right)\mathclose{}}$. It remains to check that ${g_{q}}$ is a [subgradient](#def-subgradient). The entropy at $p$ is at most the expected loss of $q$ under $p$, so
>
> $$\begin{aligned}
> {\Omega\mathopen{}\left(p\right)\mathclose{}}
> &\ge \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \\
> &= {\Omega\mathopen{}\left(q\right)\mathclose{}} + \sum_{k=1}^{K} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}. && \text{(value at } q\text{)}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 8 (The logarithmic score comes from minus the Shannon entropy)**  
>
> Let ${\Omega\mathopen{}\left(q\right)\mathclose{}} = \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}$, which is minus the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Its [partial derivatives](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-partial-derivative) ${{g_{q}}\mathopen{}\left(k\right)\mathclose{}} = 1 + {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}$ are a [subgradient](#def-subgradient) of $\Omega$ at $q$, because the left side of [Equation 12](#eq-subgradient) minus the right side is the [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, which [is never negative](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative). With these numbers, the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) in [Equation 14](#eq-proper-loss-convex) is
>
> $$\begin{aligned}
> {L\mathopen{}\left(q, y\right)\mathclose{}}
> &= \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left(1 + {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{} - \sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - 1 - {\ln\mathopen{}\left({q\mathopen{}\left(y\right)\mathclose{}}\right)\mathclose{}} \\
> &= -{\ln\mathopen{}\left({q\mathopen{}\left(y\right)\mathclose{}}\right)\mathclose{}},
> \end{aligned}
> \tag{18}$$
>
> which is the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score).

> **NOTE:**
>
> **Definition 5 (Bregman divergence)**  
>
> Let $\Omega$ be a [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) of the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that are positive everywhere, and fix one [subgradient](#def-subgradient) ${g_{q}}$ at every $q$. The **Bregman divergence** of $q$ from $p$ that $\Omega$ generates is
>
> $${D_{\Omega}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\Omega\mathopen{}\left(p\right)\mathclose{}} - {\Omega\mathopen{}\left(q\right)\mathclose{}} - \sum_{k=1}^{K} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}
> \tag{19}$$
>
> ([Duchi 2026, sec. 14.2.1](#ref-duchi2026information)). Where $\Omega$ has more than one subgradient, the Bregman divergence depends on the one that is fixed.

> **NOTE:**
>
> **Example 9 (The gap between a convex function and its tangent line)** Let the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) have two [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let $\Omega$ be minus the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Then ${\Omega\mathopen{}\left(q\right)\mathclose{}}$ depends only on ${q\mathopen{}\left(1\right)\mathclose{}}$. [Figure 2](#fig-bregman-divergence) draws it with its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at ${q\mathopen{}\left(1\right)\mathclose{}} = 0.8$. Let ${p\mathopen{}\left(1\right)\mathclose{}} = 711 / 2201 \approx 0.323$, the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of the people on the Titanic who survived. The [Bregman divergence](#def-bregman-divergence) of $q$ from $p$ is the height of the curve above this line at ${p\mathopen{}\left(1\right)\mathclose{}}$. It is not negative, because the curve is never below the line.
>
> Show code
>
> ``` downlit
> # minus the entropy of a two-valued outcome, and its tangent line at 0.8
> prob_grid <- seq(0.001, 0.999, length.out = 999)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> plot(
>   x = prob_grid,
>   y = neg_entropy(prob_grid),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   xlim = c(0, 1),
>   ylim = c(-1.7, 0),
>   xlab = "Probability of the first value",
>   ylab = "Minus the entropy (nats)"
> )
> lines(prob_grid, tangent_line(prob_grid), lwd = 2, lty = 2, col = "#D55E00")
> points(forecast_one, neg_entropy(forecast_one), pch = 19)
> arrows(
>   x0 = truth_one,
>   y0 = tangent_line(truth_one),
>   y1 = neg_entropy(truth_one),
>   code = 3,
>   length = 0.08,
>   lwd = 2
> )
> text(truth_one, -0.95, "Bregman divergence", pos = 2)
> legend(
>   "top",
>   legend = c("minus the entropy", "tangent line at 0.8"),
>   col = c("#0072B2", "#D55E00"),
>   lty = c(1, 2),
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.14),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](loss-functions-and-entropy_files/figure-html/bregman-divergence-1.svg)](loss-functions-and-entropy_files/figure-html/bregman-divergence-1.svg "Figure 2: The Bregman divergence of the forecast 0.8 from the true probability 0.323 is 0.532, the length of the arrow.")
>
> Figure 2: The [Bregman divergence](#def-bregman-divergence) of the [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $0.8$ from the true [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.323$ is 0.532, the length of the arrow.

> **NOTE:**
>
> **Corollary 1 (The excess loss of a wrong forecast is a Bregman divergence)** Consider only [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) that are positive everywhere. Let $L$ be a [proper scoring rule](proper-scoring-rules.llms.md#def-proper-scoring-rule) with the form of [Equation 14](#eq-proper-loss-convex), and let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. Then the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) $q$ minus that of $p$ is their [Bregman divergence](#def-bregman-divergence), with the same [subgradients](#def-subgradient):
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} = {D_{\Omega}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. By the second line of [Equation 15](#eq-proper-loss-convex-proof), the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of $q$ is
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}} = -{\Omega\mathopen{}\left(q\right)\mathclose{}} - \sum_{k=1}^{K} {{g_{q}}\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}.
> \tag{21}$$
>
> The expected loss of $p$ is $-{\Omega\mathopen{}\left(p\right)\mathclose{}}$. The difference is the [Bregman divergence](#def-bregman-divergence).

> **NOTE:**
>
> **Example 10 (Two divergences that we have already met)**  
>
> Let $\Omega$ be minus the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), with the [subgradient](#def-subgradient) of [Example 8](#exm-proper-loss-convex). The second line of this calculation expands the product and cancels the terms ${q\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}$. The third line uses that the differences ${p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}$ add to $0$:
>
> $$\begin{aligned}
> {D_{\Omega}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \sum_{k=1}^{K} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - \mathopen{}\left(1 + {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}\right)\mathclose{} \\
> &= \sum_{k=1}^{K} \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}} {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - \mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}\right)\mathclose{} \\
> &= \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left({\ln\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} - {\ln\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \end{aligned}
> \tag{22}$$
>
> This [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is the [excess logarithmic score](proper-scoring-rules.llms.md#thm-logarithmic-excess). For the [sum of squared probabilities](#exm-subgradient), the [Bregman divergence](#def-bregman-divergence) is the sum in [Equation 13](#eq-exm-subgradient), which is the [excess Brier score](proper-scoring-rules.llms.md#thm-brier-excess).

# 4 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). The [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) form of a [proper scoring rule](proper-scoring-rules.llms.md#def-proper-scoring-rule) goes back to McCarthy and to Savage, as Duchi ([2026, sec. 14.6](#ref-duchi2026information)) explains. Gneiting and Raftery ([2007](#ref-gneiting2007strictly)) give a version for general [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). [Corollary 1](#cor-excess-loss-bregman) is one direction of [corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) 14.2.5 of Duchi ([2026](#ref-duchi2026information)), and [Example 8](#exm-proper-loss-convex) is example 14.2.2 there. [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 14.2.1 of Duchi ([2026](#ref-duchi2026information)) also covers [forecasts](proper-scoring-rules.llms.md#def-probability-forecast) with zero [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) and infinite [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), which [Theorem 4](#thm-proper-loss-convex) leaves out.

> **NOTE:**
>
> *Remark 2* (Entropies in decision trees). Decision trees use the three [entropies](#def-loss-entropy) of [Theorem 1](#thm-loss-entropies) to choose a split. There, the entropy of the [Brier score](proper-scoring-rules.llms.md#def-brier-score) is called the Gini index, and the entropy of the [zero-one score](#def-zero-one-score) is called the misclassification error ([Hastie et al. 2009, sec. 9.2.3](#ref-hastie2009elements)). The [information gain](mutual-information.llms.md#def-information-gain) of a split is its [information measured by](#def-loss-information) the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score).

> **NOTE:**
>
> **Exercise 1 (Choosing between two splits)** A node of a decision tree holds $400$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) with the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $1$ and $400$ with the label $2$. Two splits are possible ([Hastie et al. 2009, sec. 9.2.3](#ref-hastie2009elements)):
>
> - Split A makes one branch with $300$ and $100$ observations, and another with $100$ and $300$.
> - Split B makes one branch with $200$ and $400$ observations, and another with $200$ and $0$.
>
> Find the [information about](#def-loss-information) the label in each split, measured by the [zero-one score](#def-zero-one-score) and by the [Brier score](proper-scoring-rules.llms.md#def-brier-score).

> **NOTE:**
>
> *Solution 1*. At the node, both [entropies](#def-loss-entropy) are $0.5$ by [Theorem 1](#thm-loss-entropies).
>
> For the [zero-one score](#def-zero-one-score), split A leaves $100 + 100$ wrong [guesses](fano-inequality.llms.md#def-guess), and split B leaves $200 + 0$. Both splits have the [information](#def-loss-information) $0.5 - 200 / 800 = 0.25$.
>
> For the [Brier score](proper-scoring-rules.llms.md#def-brier-score), a branch with the [label](https://morrison-lab.github.io/sds/classification.html#def-class) [fractions](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) $\pi$ and $1 - \pi$ has the entropy $2 \pi\mathopen{}\left(1 - \pi\right)\mathclose{}$:
>
> - In split A, both branches have the entropy $2 \cdot 0.25 \cdot 0.75 = 0.375$, so the information is $0.5 - 0.375 = 0.125$.
> - In split B, the first branch has the entropy $2 \cdot \frac{1}{3} \cdot \frac{2}{3} = \frac{4}{9}$. Three quarters of the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are in this branch. The second branch has the entropy $0$. The information is $\frac{1}{2} - \frac{3}{4} \cdot \frac{4}{9} = \frac{1}{6} \approx 0.167$.
>
> The Brier score prefers split B, which makes a branch with one label only. The zero-one score does not tell the two splits apart.

> **NOTE:**
>
> **Exercise 2 (The order of the three entropies)** Let $p$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$.
>
> Show that the three [entropies](#def-loss-entropy) in [Theorem 1](#thm-loss-entropies) are in this order:
>
> $$\begin{aligned}
> 1 - \max_{k} {p\mathopen{}\left(k\right)\mathclose{}} &\le 1 - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2, \\
> 1 - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2 &\le {\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}.
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> *Solution 2*.
>
> For the first [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality), replace one factor of each [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) by the largest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\begin{aligned}
> \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2
> &\le \max_{k} {p\mathopen{}\left(k\right)\mathclose{}} \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} \\
> &= \max_{k} {p\mathopen{}\left(k\right)\mathclose{}}. && \text{(the probabilities add to } 1 \text{)}
> \end{aligned}
> \tag{24}$$
>
> For the second, [the natural logarithm is never above its tangent line at](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent) $1$, so $1 - {p\mathopen{}\left(k\right)\mathclose{}} \le -{\ln\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}$ for each positive ${p\mathopen{}\left(k\right)\mathclose{}}$. Multiply by ${p\mathopen{}\left(k\right)\mathclose{}}$, and add over $k$:
>
> $$1 - \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2
> = \sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} \mathopen{}\left(1 - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}
> \le {\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}.
> \tag{25}$$

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 14.1 and 14.2](#ref-duchi2026information)): [the entropy of a loss](loss-functions-and-entropy.llms.md#def-loss-entropy), and [proper scoring rules](proper-scoring-rules.llms.md#def-proper-scoring-rule) from [convex functions](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Dawson, Robert J. MacG. 1995. “The ‘Unusual Episode’ Data Revisited.” *Journal of Statistics Education* 3 (3). <https://doi.org/10.1080/10691898.1995.11910499>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Gneiting, Tilmann, and Adrian E. Raftery. 2007. “Strictly Proper Scoring Rules, Prediction, and Estimation.” *Journal of the American Statistical Association* 102 (477): 359–78. <https://doi.org/10.1198/016214506000001437>.

Hastie, Trevor, Robert Tibshirani, and Jerome Friedman. 2009. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2nd ed. Springer. <https://doi.org/10.1007/978-0-387-84858-7>.

Back to top
