# Proper scoring rules and calibration

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 06:56:12 (PST)

A weather forecaster says that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of rain is $0.7$, and it rains. A score says how good such a [forecast](#def-probability-forecast) was. A [proper scoring rule](#def-proper-scoring-rule) gives the best average score to a forecaster who reports the true probabilities. For the [logarithmic score](#def-logarithmic-score), the average score of a wrong forecast is larger than the best average score by a [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). With extra knowledge, the best average score is smaller by a [mutual information](mutual-information.llms.md#def-mutual-information). The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score is a sum of parts, and one part is zero exactly when the forecast is [calibrated](#def-calibrated-forecast). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are in [nats](entropy.llms.md#def-nat).

# 1 Scoring a forecast

> **NOTE:**
>
> **Definition 1 (Probability forecast)**  
>
> Let $Y$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with values in ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **probability forecast** of $Y$ is a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $q$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that is chosen before $Y$ is observed ([Lai et al. 2011, sec. 2](#ref-lai2011evaluating); [Duchi 2026, chap. 14](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 1 (Two forecasts of who survived the Titanic)**  
>
> Of the $2201$ people on the Titanic, $711$ survived ([Dawson 1995](#ref-dawson1995unusual)). We choose one of them [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). Let $Y= 1$ if the person survived, and let $Y= 2$ if not.
>
> - A forecaster who knows only these two numbers can use the [forecast](#def-probability-forecast) with ${q\mathopen{}\left(1\right)\mathclose{}} = 711 / 2201 \approx 0.323$ and ${q\mathopen{}\left(2\right)\mathclose{}} \approx 0.677$ for everyone.
> - Of the $470$ women and girls, $344$ survived. Of the $1731$ men and boys, $367$ survived. A forecaster who learns the person’s sex can use ${q\mathopen{}\left(1\right)\mathclose{}} = 344 / 470 \approx 0.732$ for a woman or girl and ${q\mathopen{}\left(1\right)\mathclose{}} = 367 / 1731 \approx 0.212$ for a man or boy.

> **NOTE:**
>
> **Definition 2 (Brier score)**  
>
> The **Brier score** of a [probability forecast](#def-probability-forecast) $q$ for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$ is
>
> $${B\mathopen{}\left(q, y\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{k=1}^{K} {\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(k= y\right)\mathclose{}}\right)\mathclose{}}^{2}
> \tag{1}$$
>
> ([Brier 1950](#ref-brier1950verification)). A smaller score is better.

> **NOTE:**
>
> **Example 2 (Brier scores of one Titanic forecast)**  
>
> Let $q$ be the first [forecast](#def-probability-forecast) of [Example 1](#exm-titanic-forecasts), with ${q\mathopen{}\left(1\right)\mathclose{}} \approx 0.323$. Its [Brier score](#def-brier-score) is
>
> - ${B\mathopen{}\left(q, 1\right)\mathclose{}} \approx (0.323 - 1)^2 + 0.677^2 \approx 0.917$ for a person who survived
> - ${B\mathopen{}\left(q, 2\right)\mathclose{}} \approx 0.323^2 + (0.677 - 1)^2 \approx 0.209$ for a person who did not
>
> The score is smaller for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with the larger forecast [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).

> **NOTE:**
>
> **Definition 3 (Logarithmic score)**  
>
> The **logarithmic score** of a [probability forecast](#def-probability-forecast) $q$ for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$ is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $y$ under $q$:
>
> $${\mathbb{S}_{q}\mathopen{}\left(y\right)\mathclose{}} \stackrel{\text{def}}{=}-{\ln\mathopen{}\left({q\mathopen{}\left(y\right)\mathclose{}}\right)\mathclose{}}
> \tag{2}$$
>
> ([Duchi 2026, sec. 14.1](#ref-duchi2026information)). It is infinite if ${q\mathopen{}\left(y\right)\mathclose{}} = 0$.

> **NOTE:**
>
> **Example 3 (Logarithmic scores of one Titanic forecast)**  
>
> The [forecast](#def-probability-forecast) $q$ of [Example 2](#exm-brier-score) has [logarithmic score](#def-logarithmic-score)
>
> - $-{\ln\mathopen{}\left(0.323\right)\mathclose{}} \approx 1.130$ for a person who survived
> - $-{\ln\mathopen{}\left(0.677\right)\mathclose{}} \approx 0.390$ for a person who did not
>
> A forecaster who says that survival is impossible has an infinite score if the person survives.

# 2 Scores that reward the true probabilities

> **NOTE:**
>
> **Definition 4 (Proper scoring rule)**  
>
> Let $L$ be a [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) that takes a [probability forecast](#def-probability-forecast) $q$ and an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$. Its values may be infinite. It is a **proper scoring rule** if the true [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) has the smallest [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk): for every two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ and $q$,
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} \le {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> \tag{3}$$
>
> when $Y$ has the mass function $p$ ([Duchi 2026](#ref-duchi2026information), definition 14.1).

> **NOTE:**
>
> **Example 4 (A loss that rewards an exaggerated forecast)**  
>
> Consider the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) ${L\mathopen{}\left(q, y\right)\mathclose{}} = 1 - {q\mathopen{}\left(y\right)\mathclose{}}$. Suppose that $Y$ has the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$, with ${p\mathopen{}\left(1\right)\mathclose{}} = 0.7$ and ${p\mathopen{}\left(2\right)\mathclose{}} = 0.3$.
>
> - The true [forecast](#def-probability-forecast) $p$ has [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) $0.7 \times 0.3 + 0.3 \times 0.7 = 0.42$.
> - The forecast with ${q\mathopen{}\left(1\right)\mathclose{}} = 1$ has expected loss $0.7 \times 0 + 0.3 \times 1 = 0.3$.
>
> The exaggerated forecast has the smaller expected loss, so $L$ is not a [proper scoring rule](#def-proper-scoring-rule) ([Lai et al. 2011, sec. 2](#ref-lai2011evaluating)).

> **NOTE:**
>
> **Definition 5 (Strictly proper scoring rule)**  
>
> A [proper scoring rule](#def-proper-scoring-rule) $L$ is **strictly proper** if only the true [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) has the smallest [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk): for every two different [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ and $q$,
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} < {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> \tag{4}$$
>
> when $Y$ has the mass function $p$ ([Duchi 2026](#ref-duchi2026information), definition 14.1).

> **NOTE:**
>
> **Example 5 (A proper scoring rule that is not strictly proper)**  
>
> Let ${L\mathopen{}\left(q, y\right)\mathclose{}} = 0$ for every [forecast](#def-probability-forecast) $q$ and every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$. Every forecast has the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) $0$, so $L$ is a [proper scoring rule](#def-proper-scoring-rule). A false forecast has the same expected loss as the true one, so $L$ is not [strictly proper](#def-strictly-proper).

> **NOTE:**
>
> **Theorem 1 (The Brier score is strictly proper)** Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Then a [forecast](#def-probability-forecast) $q$ has a larger [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score) than $p$ by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) differences:
>
> $${\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} = \sum_{k=1}^{K} {\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}.
> \tag{5}$$
>
> The Brier score is [strictly proper](#def-strictly-proper).

> **NOTE:**
>
> *Proof*. Fix $k$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}$ is ${p\mathopen{}\left(k\right)\mathclose{}}$. We factor the difference of two [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}\right)\mathclose{}}^{2} - {\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{} \mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} + {p\mathopen{}\left(k\right)\mathclose{}} - 2 {\mathbb{1}\mathopen{}\left(Y= k\right)\mathclose{}}\right)\mathclose{}\right]\mathclose{}} \\
> &= \mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{} \mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} + {p\mathopen{}\left(k\right)\mathclose{}} - 2{p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{} \\
> &= {\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}.
> \end{aligned}
> \tag{6}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over $k$ gives the result. This sum is positive if $q\ne p$.

> **NOTE:**
>
> **Example 6 (Saying 50 percent when rain is 70 percent likely)**  
>
> Rain comes with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.7$. A forecaster who says $0.7$ has [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score)
>
> $$0.7 \, (0.3^2 + 0.3^2) + 0.3 \, (0.7^2 + 0.7^2) = 0.42. \tag{7}$$
>
> A forecaster who says $0.5$ has the score $0.5^2 + 0.5^2 = 0.5$ on every day. The difference is $0.08$, which is $(0.5 - 0.7)^2 + (0.5 - 0.3)^2$, as [Theorem 1](#thm-brier-excess) says.

> **NOTE:**
>
> **Theorem 2 (The logarithmic score is strictly proper)** Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Then a [forecast](#def-probability-forecast) $q$ has a larger [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) than $p$ by the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from $p$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{S}_{q}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{p}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{8}$$
>
> The logarithmic score is [strictly proper](#def-strictly-proper).

> **NOTE:**
>
> *Proof*. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score of $q$ is the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$, and the expected score of $p$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$. If ${q\mathopen{}\left(k\right)\mathclose{}} = 0$ for some $k$ with ${p\mathopen{}\left(k\right)\mathclose{}} > 0$, then both sides are infinite. Otherwise [their difference is the divergence](source-coding.llms.md#thm-cross-entropy-decomposition). The proof of that result uses base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), and it is the same with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log). [The divergence is positive](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative) if $q\ne p$.

> **NOTE:**
>
> **Example 7 (The best forecast for a person on the Titanic)** A person [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) in [Example 1](#exm-titanic-forecasts) survived with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.323$. [Figure 1](#fig-expected-scores) shows the [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of every [forecast](#def-probability-forecast) for this person. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score) and the expected [logarithmic score](#def-logarithmic-score) are smallest at the forecast $0.323$. The expected loss of [Example 4](#exm-linear-score) is smallest at the forecast $0$.
>
> Show code
>
> ``` downlit
> # expected loss of each forecast, for a person who survives with chance 711/2201
> survival <- 711 / 2201
> forecast <- seq(0.005, 0.995, by = 0.005)
> expected_loss <- cbind(
>   -survival * log(forecast) - (1 - survival) * log(1 - forecast),
>   2 * survival * (1 - forecast)^2 + 2 * (1 - survival) * forecast^2,
>   survival * (1 - forecast) + (1 - survival) * forecast
> )
> line_colors <- c("#D55E00", "#0072B2", "#009E73")
> line_types <- c(1, 2, 4)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = forecast,
>   y = expected_loss,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   xlim = c(0, 1),
>   ylim = c(0, 2),
>   xlab = "Forecast probability of survival",
>   ylab = "Expected loss"
> )
> abline(v = survival, lty = 3, lwd = 2)
> legend(
>   "top",
>   legend = c("logarithmic score", "Brier score", "linear loss"),
>   col = line_colors,
>   lty = line_types,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.13),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](proper-scoring-rules_files/figure-html/expected-scores-1.svg)](proper-scoring-rules_files/figure-html/expected-scores-1.svg "Figure 1: Expected loss of each forecast for a person who survives with probability 0.323, which the dotted line marks. The linear loss is 1 - {q\mathopen{}\left(y\right)\mathclose{}} for the forecast q and the outcome y. The solid curve continues above the plot.")
>
> Figure 1: [Expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of each [forecast](#def-probability-forecast) for a person who survives with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.323$, which the dotted line marks. The linear [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is $1 - {q\mathopen{}\left(y\right)\mathclose{}}$ for the forecast $q$ and the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$. The solid curve continues above the plot.

> **NOTE:**
>
> **Corollary 1 (The excess Brier score is at most the excess logarithmic score)** Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $q$ be a [forecast](#def-probability-forecast). The excess [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score) of $q$ is at most its excess expected [logarithmic score](#def-logarithmic-score):
>
> $$\sum_{k=1}^{K} {\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2} \le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Each difference $\mathopen{}\left|{q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right|\mathclose{}$ is at most the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$, and [the differences add to](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) $2{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. So
>
> $$\sum_{k=1}^{K} {\mathopen{}\left({q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}
> \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \sum_{k=1}^{K} \mathopen{}\left|{q\mathopen{}\left(k\right)\mathclose{}} - {p\mathopen{}\left(k\right)\mathclose{}}\right|\mathclose{}
> = 2 {\mathopen{}\left({{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{}}^{2}.
> \tag{10}$$
>
> [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) then gives
>
> $$2 {\mathopen{}\left({{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{}}^{2} \le {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{11}$$

> **NOTE:**
>
> **Example 8 (An exaggerated forecast of a coin toss)** Suppose that $Y$ is $1$ or $2$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ each, and that a [forecast](#def-probability-forecast) has ${q\mathopen{}\left(1\right)\mathclose{}} = 0.9$ and ${q\mathopen{}\left(2\right)\mathclose{}} = 0.1$.
>
> - Its excess [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score) is $0.4^2 + 0.4^2 = 0.32$.
> - Its excess expected [logarithmic score](#def-logarithmic-score) is $0.5 {\ln\mathopen{}\left(0.5 / 0.9\right)\mathclose{}} + 0.5 {\ln\mathopen{}\left(0.5 / 0.1\right)\mathclose{}} \approx 0.511$.
>
> The first number is at most the second, as [Corollary 1](#cor-brier-logarithmic) says. [Figure 2](#fig-brier-logarithmic) compares these two numbers for every [forecast](#def-probability-forecast) of this coin, where the value $1$ is heads.
>
> Show code
>
> ``` downlit
> # excess expected scores of each forecast of a fair coin
> excess_scores <- function(forecast) {
>   cbind(
>     logarithmic = -0.5 * log(4 * forecast * (1 - forecast)),
>     brier = 2 * (forecast - 0.5)^2
>   )
> }
> coin_forecast <- seq(0.001, 0.999, by = 0.001)
> excess_colors <- c("#D55E00", "#0072B2")
> old_par <- par(mar = c(6.5, 4, 1, 1), las = 1)
> matplot(
>   x = coin_forecast,
>   y = excess_scores(coin_forecast),
>   type = "l",
>   lty = 1:2,
>   lwd = 2,
>   col = excess_colors,
>   xlim = c(0, 1),
>   ylim = c(0, 1),
>   xlab = "Forecast probability of heads",
>   ylab = "Excess expected score"
> )
> # the forecast 0.9 of the example
> points(
>   x = c(0.9, 0.9),
>   y = excess_scores(0.9),
>   pch = 19,
>   col = excess_colors
> )
> legend(
>   "bottom",
>   legend = c("logarithmic score", "Brier score"),
>   col = excess_colors,
>   lty = 1:2,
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
> [![](proper-scoring-rules_files/figure-html/brier-logarithmic-1.svg)](proper-scoring-rules_files/figure-html/brier-logarithmic-1.svg "Figure 2: Excess expected logarithmic score and Brier score of each forecast of a fair coin. The dots show the forecast that gives heads the probability 0.9. The solid curve continues above the plot.")
>
> Figure 2: Excess [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) and [Brier score](#def-brier-score) of each [forecast](#def-probability-forecast) of a fair coin. The dots show the forecast that gives heads the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. The solid curve continues above the plot.

# 3 The effect of extra information

> **NOTE:**
>
> **Theorem 3 (Extra information lowers the best expected logarithmic score by the mutual information)** Let $X$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $Y$ have values in ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Let $p$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$, and let $p_{x}(k) = {{\Pr\mathopen{}\left(Y= k \mid X= x\right)\mathclose{}}}$ for each value $x$ of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Compare the [forecast](#def-probability-forecast) $p$ with the forecast $p_{X}$, which uses $X$. Their [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic scores](#def-logarithmic-score) differ by the [mutual information](mutual-information.llms.md#def-mutual-information):
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{S}_{p}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{p_{X}}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The first [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$. Given $X= x$, the expected score of $p_{x}$ is the entropy of $p_{x}$. The average over $X$ is the [conditional entropy](entropy.llms.md#thm-conditional-entropy-average) ${\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}}$. [The mutual information is the difference of these two entropies](mutual-information.llms.md#thm-mutual-information-reduction).
>
> By [Theorem 2](#thm-logarithmic-excess), no [forecast](#def-probability-forecast) that ignores $X$ has a smaller expected score than $p$. Given $X= x$, no forecast has a smaller expected score than $p_{x}$.

> **NOTE:**
>
> **Example 9 (A gauge that is right four times in five)**  
>
> Rain falls on half of all days. A gauge gives the right answer on $80\%$ of the rainy days and on $80\%$ of the dry ones.
>
> - A forecaster without the gauge says $0.5$ every day, and has [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) $1$ [bit](entropy.llms.md#def-bit).
> - A forecaster with the gauge says $0.8$ or $0.2$, and has expected score $-0.8 \log_2 0.8 - 0.2 \log_2 0.2 \approx 0.722$ bits.
>
> By [Theorem 3](#thm-forecast-information), the difference, $0.278$ bits, is the [mutual information](mutual-information.llms.md#def-mutual-information) of the gauge and the weather.

> **NOTE:**
>
> **Theorem 4 (Extra information lowers the best expected Brier score by a sum of variances)** In the setting of [Theorem 3](#thm-forecast-information), the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier scores](#def-brier-score) differ by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [variances](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [forecast](#def-probability-forecast) [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(p_{X}, Y\right)\mathclose{}}\right]\mathclose{}} = \sum_{k=1}^{K} {\operatorname{Var}\mathopen{}\left(p_{X}(k)\right)\mathclose{}}.
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Given $X= x$, the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$ is $p_{x}$. By [Theorem 1](#thm-brier-excess), the [forecast](#def-probability-forecast) $p$ then has a larger [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score than $p_{x}$ by $\sum_{k=1}^{K} {\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - p_{x}(k)\right)\mathclose{}}^{2}$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $p_{X}(k)$ is ${p\mathopen{}\left(k\right)\mathclose{}}$ by the [law of total probability](https://morrison-lab.github.io/pds/probability-basics.html#thm-total-prob). So the average of ${\mathopen{}\left({p\mathopen{}\left(k\right)\mathclose{}} - p_{X}(k)\right)\mathclose{}}^{2}$ over $X$ is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $p_{X}(k)$.
>
> By [Theorem 1](#thm-brier-excess), no forecast that ignores $X$ has a smaller expected score than $p$. Given $X= x$, no forecast has a smaller expected score than $p_{x}$.

> **NOTE:**
>
> **Example 10 (Knowing a passenger’s sex lowers both expected scores)**  
>
> In [Example 1](#exm-titanic-forecasts), let $X$ be the person’s sex. The chunk computes the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) and [Brier score](#def-brier-score) of the two [forecasts](#def-probability-forecast) for a person [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
>
> Show code
>
> ``` downlit
> counts <- apply(Titanic, c("Sex", "Survived"), sum)
> weight <- rowSums(counts) / sum(counts)
> survival_by_sex <- counts[, "Yes"] / rowSums(counts)
>
> # expected scores in each group, for a forecast probability of survival
> log_score <- function(forecast, truth) {
>   -truth * log(forecast) - (1 - truth) * log(1 - forecast)
> }
> brier_score <- function(forecast, truth) {
>   2 * truth * (1 - forecast)^2 + 2 * (1 - truth) * forecast^2
> }
> average_scores <- function(forecast) {
>   c(
>     logarithmic = sum(weight * log_score(forecast, survival_by_sex)),
>     brier = sum(weight * brier_score(forecast, survival_by_sex))
>   )
> }
>
> same_for_all <- average_scores(sum(counts[, "Yes"]) / sum(counts))
> by_sex <- average_scores(survival_by_sex)
> round(rbind(same_for_all, by_sex, decrease = same_for_all - by_sex), 3)
> ```
>
>     #>              logarithmic brier
>     #> same_for_all       0.629 0.437
>     #> by_sex             0.530 0.347
>     #> decrease           0.099 0.091
>
> By [Theorem 3](#thm-forecast-information), the decrease 0.099 in the logarithmic score is the [mutual information](mutual-information.llms.md#def-mutual-information) between sex and survival in [nats](entropy.llms.md#def-nat). By [Theorem 4](#thm-forecast-variance), the decrease in the Brier score is twice the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the forecast [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of survival.

# 4 Calibration

> **NOTE:**
>
> **Definition 6 (Calibrated forecast)**  
>
> Let $Q$ be a [probability forecast](#def-probability-forecast) of $Y$ that depends on a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values. So $Q$ is a [random](https://morrison-lab.github.io/pds/notation.html#def-random) [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). For each value $q$ that $Q$ takes with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), let
>
> $${{c_{q}}\mathopen{}\left(k\right)\mathclose{}} \stackrel{\text{def}}{=}{{\Pr\mathopen{}\left(Y= k \mid Q= q\right)\mathclose{}}}.
> \tag{14}$$
>
> The [forecast](#def-probability-forecast) is **calibrated** if ${c_{q}} = q$ for every such value $q$ ([Duchi 2026, chap. 15](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 11 (Two calibrated forecasts and one exaggerated forecast)**  
>
> - Both [forecasts](#def-probability-forecast) in [Example 1](#exm-titanic-forecasts) are [calibrated](#def-calibrated-forecast). In each group of people with the same forecast, the forecast is the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) who survived.
> - Suppose that a third forecaster says ${q\mathopen{}\left(1\right)\mathclose{}} = 0.9$ for a woman or girl and ${q\mathopen{}\left(1\right)\mathclose{}} = 0.1$ for a man or boy. Of the people with the forecast $0.9$, the proportion who survived is $0.732$. So the third forecast is not calibrated.
>
> A [calibrated forecast](#def-calibrated-forecast) can still be of little use: the first forecast is the same for everyone.
>
> [Figure 3](#fig-calibrated-forecast) shows all three forecasts. A [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is on the diagonal line if the [forecast](#def-probability-forecast) is equal to the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) who survived.
>
> Show code
>
> ``` downlit
> # forecast and proportion who survived, for each group with one forecast
> survived <- apply(Titanic, c("Sex", "Survived"), sum)
> proportion_by_sex <- survived[, "Yes"] / rowSums(survived)
> proportion_overall <- sum(survived[, "Yes"]) / sum(survived)
> calibration_points <- data.frame(
>   forecast = c(proportion_overall, proportion_by_sex, 0.1, 0.9),
>   proportion = c(proportion_overall, proportion_by_sex, proportion_by_sex),
>   forecaster = c(1, 2, 2, 3, 3)
> )
> forecaster_colors <- c("black", "#0072B2", "#D55E00")
> forecaster_shapes <- c(15, 19, 17)
> old_par <- par(mar = c(6.5, 4, 1, 1), las = 1, pty = "s")
> plot(
>   x = calibration_points$forecast,
>   y = calibration_points$proportion,
>   pch = forecaster_shapes[calibration_points$forecaster],
>   col = forecaster_colors[calibration_points$forecaster],
>   cex = 1.4,
>   xlim = c(0, 1),
>   ylim = c(0, 1),
>   xlab = "Forecast probability of survival",
>   ylab = "Proportion who survived"
> )
> abline(a = 0, b = 1, lty = 3, lwd = 2)
> legend(
>   "bottom",
>   legend = c("same for everyone", "by sex", "exaggerated"),
>   col = forecaster_colors,
>   pch = forecaster_shapes,
>   horiz = TRUE,
>   text.width = NA,
>   bty = "n",
>   inset = c(0, -0.3),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](proper-scoring-rules_files/figure-html/calibrated-forecast-1.svg)](proper-scoring-rules_files/figure-html/calibrated-forecast-1.svg "Figure 3: Proportion who survived the Titanic among the people with each forecast probability, for three forecasters. The marks of a calibrated forecast are on the dotted diagonal line.")
>
> Figure 3: [Proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) who survived the Titanic among the people with each [forecast](#def-probability-forecast) [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), for three forecasters. The marks of a [calibrated forecast](#def-calibrated-forecast) are on the dotted diagonal line.

> **NOTE:**
>
> **Definition 7 (Calibration error)**  
>
> Let $L$ be a [proper scoring rule](#def-proper-scoring-rule), and let $Q$ and ${c_{q}}$ be as in [Definition 6](#def-calibrated-forecast). The [forecast](#def-probability-forecast) ${c_{Q}}$ replaces each value of $Q$ by the true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) given that value. The **calibration error** of $Q$ is the difference of the two [expected losses](https://morrison-lab.github.io/pds/loss-risk.html#def-risk):
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(Q, Y\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left({c_{Q}}, Y\right)\mathclose{}}\right]\mathclose{}}.
> \tag{15}$$

> **NOTE:**
>
> **Example 12 (The calibration error of the exaggerated forecast)**  
>
> The third [forecast](#def-probability-forecast) $Q$ of [Example 11](#exm-calibrated-forecast) says $0.9$ for a woman or girl and $0.1$ for a man or boy. Then ${c_{Q}}$ is the second forecast of [Example 1](#exm-titanic-forecasts), with $0.732$ and $0.212$. The chunk builds on [Example 10](#exm-titanic-information) to compute the [calibration error](#def-calibration-error) for the [logarithmic score](#def-logarithmic-score) and for the [Brier score](#def-brier-score).
>
> Show code
>
> ``` downlit
> exaggerated_forecast <- c(Male = 0.1, Female = 0.9)
> exaggerated <- average_scores(exaggerated_forecast)
> round(
>   rbind(exaggerated, by_sex, calibration_error = exaggerated - by_sex),
>   4
> )
> ```
>
>     #>                   logarithmic  brier
>     #> exaggerated            0.5975 0.3784
>     #> by_sex                 0.5304 0.3466
>     #> calibration_error      0.0671 0.0318

> **NOTE:**
>
> **Theorem 5 (The expected logarithmic score separates information from calibration)** Let $Q$ be a [forecast](#def-probability-forecast) of $Y$ as in [Definition 6](#def-calibrated-forecast), and suppose that every value of $Q$ gives a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Then
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{S}_{Q}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{I}\mathopen{}\left(Q ; Y\right)\mathclose{}} + {\mathbb{E}\mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left({c_{Q}} \,\Vert\, Q\right)\mathclose{}}\right]\mathclose{}}.
> \tag{16}$$
>
> The last term is the [calibration error](#def-calibration-error) of $Q$. That term is zero exactly when $Q$ is [calibrated](#def-calibrated-forecast).

> **NOTE:**
>
> *Proof*. Given $Q= q$, the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$ is ${c_{q}}$. By [Theorem 2](#thm-logarithmic-excess), the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score of $q$ is then larger than that of ${c_{q}}$ by ${{D_{\mathrm{KL}}}\mathopen{}\left({c_{q}} \,\Vert\, q\right)\mathclose{}}$. We average over $Q$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{S}_{Q}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{{c_{Q}}}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left({c_{Q}} \,\Vert\, Q\right)\mathclose{}}\right]\mathclose{}}.
> \tag{17}$$
>
> By [Theorem 3](#thm-forecast-information) with $X= Q$, the first term on the right is ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{I}\mathopen{}\left(Q ; Y\right)\mathclose{}}$. [A divergence is zero only between equal distributions](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative).

> **NOTE:**
>
> **Example 13 (The same forecast every day, scored by the logarithm)**  
>
> Rain falls on half of the days, and a [forecast](#def-probability-forecast) says every day that rain has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. The forecast never changes, so its [mutual information](mutual-information.llms.md#def-mutual-information) with the weather is $0$. On the days with this forecast, rain has probability $1/2$. In [nats](entropy.llms.md#def-nat), the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{Q}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}}
> &= \ln 2 - 0 && \text{(entropy)} \\
> &\quad + \tfrac{1}{2} \ln \tfrac{1/2}{3/4} && \text{(rain)} \\
> &\quad + \tfrac{1}{2} \ln \tfrac{1/2}{1/4} && \text{(dry)} \\
> &\approx 0.693 + 0.144 && \text{(evaluate)} \\
> &= 0.837. && \text{(add)}
> \end{aligned}
> \tag{18}$$
>
> The last term, $0.144$, is the [calibration error](#def-calibration-error). The definition gives the same number. The forecast [scores](#def-logarithmic-score) $-\ln \tfrac{3}{4}$ on a rainy day. It scores $-\ln \tfrac{1}{4}$ on a dry day. The [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of these two numbers is also $0.837$.

> **NOTE:**
>
> **Theorem 6 (The expected Brier score separates information from calibration)** Let $Q$ be a [forecast](#def-probability-forecast) of $Y$ as in [Definition 6](#def-calibrated-forecast), and let $p$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(Q, Y\right)\mathclose{}}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}} - \sum_{k=1}^{K} {\operatorname{Var}\mathopen{}\left({{c_{Q}}\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}} \\
> &\quad + \sum_{k=1}^{K} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{c_{Q}}\mathopen{}\left(k\right)\mathclose{}} - {Q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}.
> \end{aligned}
> \tag{19}$$
>
> The last [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is the [calibration error](#def-calibration-error) of $Q$. That sum is zero exactly when $Q$ is [calibrated](#def-calibrated-forecast).

> **NOTE:**
>
> *Proof*. Given $Q= q$, the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$ is ${c_{q}}$. By [Theorem 1](#thm-brier-excess), the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score of $q$ is then larger than that of ${c_{q}}$ by $\sum_{k=1}^{K} {\mathopen{}\left({{c_{q}}\mathopen{}\left(k\right)\mathclose{}} - {q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}$. We average over $Q$:
>
> $${\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(Q, Y\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left({c_{Q}}, Y\right)\mathclose{}}\right]\mathclose{}} + \sum_{k=1}^{K} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{c_{Q}}\mathopen{}\left(k\right)\mathclose{}} - {Q\mathopen{}\left(k\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}.
> \tag{20}$$
>
> [Theorem 4](#thm-forecast-variance) with $X= Q$ gives the first term on the right.

> **NOTE:**
>
> **Example 14 (The same forecast every day, scored by squared errors)**  
>
> For the [forecast](#def-probability-forecast) of [Example 13](#exm-logarithmic-decomposition-constant-forecast), the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of the weather gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ to rain and to a dry day, and its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score) is $2 \cdot \mathopen{}\left(1/2\right)\mathclose{}^2 = 1/2$. The [variances](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) in [Equation 19](#eq-brier-decomposition) are $0$, because the forecast never changes. So
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(Q, Y\right)\mathclose{}}\right]\mathclose{}}
> &= \tfrac{1}{2} - 0 && \text{(two terms)} \\
> &\quad + \mathopen{}\left(\tfrac{1}{2} - \tfrac{3}{4}\right)\mathclose{}^2 && \text{(rain)} \\
> &\quad + \mathopen{}\left(\tfrac{1}{2} - \tfrac{1}{4}\right)\mathclose{}^2 && \text{(dry)} \\
> &= \tfrac{1}{2} + \tfrac{1}{8} && \text{(square)} \\
> &= \tfrac{5}{8}. && \text{(add)}
> \end{aligned}
> \tag{21}$$
>
> The [calibration error](#def-calibration-error) is $1/8$.

> **NOTE:**
>
> **Corollary 2 (Recalibration never raises the expected score)** Let $Q$ be a [forecast](#def-probability-forecast) as in [Theorem 5](#thm-logarithmic-decomposition). The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) and [Brier score](#def-brier-score) of the recalibrated forecast ${c_{Q}}$ are at most those of $Q$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{{c_{Q}}}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} &\le {\mathbb{E}\mathopen{}\left[{\mathbb{S}_{Q}\mathopen{}\left(Y\right)\mathclose{}}\right]\mathclose{}} \\
> {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left({c_{Q}}, Y\right)\mathclose{}}\right]\mathclose{}} &\le {\mathbb{E}\mathopen{}\left[{B\mathopen{}\left(Q, Y\right)\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> *Proof*. In [Equation 17](#eq-logarithmic-decomposition-proof) and [Equation 20](#eq-brier-decomposition-proof), the last term is not negative.

> **NOTE:**
>
> **Example 15 (The exaggerated forecast is informative but not calibrated)**  
>
> The chunk computes each part of [Equation 16](#eq-logarithmic-decomposition) and [Equation 19](#eq-brier-decomposition) for the [forecast](#def-probability-forecast) $Q$ of [Example 12](#exm-calibration-error). It uses the formulas in the two [theorems](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem), not differences of [expected losses](https://morrison-lab.github.io/pds/loss-risk.html#def-risk).
>
> Show code
>
> ``` downlit
> overall <- sum(weight * survival_by_sex)
> divergence <- function(p, q) {
>   p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))
> }
> no_information <- c(
>   logarithmic = log_score(overall, overall),
>   brier = brier_score(overall, overall)
> )
> information <- c(
>   sum(weight * divergence(survival_by_sex, overall)),
>   2 * sum(weight * (survival_by_sex - overall)^2)
> )
> calibration_error <- c(
>   sum(weight * divergence(survival_by_sex, exaggerated_forecast)),
>   2 * sum(weight * (survival_by_sex - exaggerated_forecast)^2)
> )
> round(
>   rbind(
>     no_information,
>     information,
>     calibration_error,
>     total = no_information - information + calibration_error
>   ),
>   4
> )
> ```
>
>     #>                   logarithmic  brier
>     #> no_information         0.6291 0.4374
>     #> information            0.0987 0.0908
>     #> calibration_error      0.0671 0.0318
>     #> total                  0.5975 0.3784
>
> - In the output, `total` gives the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) and [Brier score](#def-brier-score) of $Q$ in [Example 12](#exm-calibration-error).
> - For the logarithmic score and for the Brier score, `information` is larger than `calibration_error`. So $Q$ does better than the forecast $0.323$ for everyone.
> - The [calibration error](#def-calibration-error) for the Brier score is at most the one for the logarithmic score, as [Corollary 1](#cor-brier-logarithmic) implies for each group.

# 5 Estimating the calibration error

> **NOTE:**
>
> **Theorem 7 (The estimated calibration error of a calibrated forecast is positive on average)** Let $n$ people be in $G$ groups, with ${n_{g}}$ people in group $g$. People survive [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt), and each person in group $g$ survives with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q_{g}$. No $q_{g}$ is $0$ or $1$. The [forecast](#def-probability-forecast) for each person in group $g$ gives survival the same probability $q_{g}$. Let ${{\bar{Y}}_{g}}$ be the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of group $g$ who survive. We [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the [calibration error](#def-calibration-error) for the [Brier score](#def-brier-score) by putting ${{\bar{Y}}_{g}}$ in place of the true probability in [Theorem 6](#thm-brier-decomposition). The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of this estimate is positive:
>
> $${\mathbb{E}\mathopen{}\left[2 \sum_{g=1}^{G} \frac{{n_{g}}}{n} {\mathopen{}\left({{\bar{Y}}_{g}} - q_{g}\right)\mathclose{}}^{2}\right]\mathclose{}}
> = \frac{2}{n} \sum_{g=1}^{G} q_{g} (1 - q_{g}).
> \tag{23}$$

> **NOTE:**
>
> *Proof*. The [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) “survived” and “did not survive” give equal terms in [Equation 19](#eq-brier-decomposition), so the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) has the factor $2$.
>
> The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${{\bar{Y}}_{g}}$ is $q_{g}$, so the mean of ${\mathopen{}\left({{\bar{Y}}_{g}} - q_{g}\right)\mathclose{}}^{2}$ is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of ${{\bar{Y}}_{g}}$. The number who survive in group $g$ is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of ${n_{g}}$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [indicators](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator). Each indicator has variance $q_{g} (1 - q_{g})$, and [the variance of the sum is the sum of the variances](https://morrison-lab.github.io/pds/variance-covariance.html#cor-var-sum-indpt). So
>
> $${\operatorname{Var}\mathopen{}\left({{\bar{Y}}_{g}}\right)\mathclose{}} = \frac{{n_{g}} q_{g} (1 - q_{g})}{{n_{g}}^2} = \frac{q_{g} (1 - q_{g})}{{n_{g}}}.
> \tag{24}$$
>
> The factor ${n_{g}}$ in [Equation 23](#eq-calibration-plug-in) then cancels.

> **NOTE:**
>
> **Example 16 (The mean estimated calibration error depends on the number of groups)** Suppose that $n= 1000$ people satisfy the assumptions of [Theorem 7](#thm-calibration-plug-in).
>
> - Suppose that there are ten groups of $100$, with the [forecasts](#def-probability-forecast) $0.05, 0.15, \ldots, 0.95$. Then the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) [calibration error](#def-calibration-error) is $0.00335$.
> - Suppose that each person is a group of one, and that the forecasts are evenly spaced from $0.0005$ to $0.9995$. Then the mean of the estimated calibration error is $0.333$.
>
> The true calibration error is zero for both sets of forecasts. So an estimated calibration error is hard to interpret unless each forecast is shared by many people. [Figure 4](#fig-calibration-plug-in) shows the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) for other numbers of groups.
>
> Show code
>
> ``` downlit
> # mean estimated calibration error of calibrated forecasts for 1000 people,
> # in equal groups whose forecasts are evenly spaced between 0 and 1
> n_people <- 1000
> n_groups <- c(1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 1000)
> mean_estimate <- vapply(
>   n_groups,
>   function(groups) {
>     group_forecast <- (seq_len(groups) - 0.5) / groups
>     2 / n_people * sum(group_forecast * (1 - group_forecast))
>   },
>   numeric(1)
> )
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = n_groups,
>   y = mean_estimate,
>   log = "x",
>   xaxt = "n",
>   pch = 19,
>   col = "#0072B2",
>   ylim = c(0, 0.35),
>   xlab = "Number of groups",
>   ylab = "Mean estimated calibration error"
> )
> axis(side = 1, at = c(1, 10, 100, 1000))
> abline(h = 0, lty = 2, lwd = 2)
> par(old_par)
> ```
>
> [![](proper-scoring-rules_files/figure-html/calibration-plug-in-1.svg)](proper-scoring-rules_files/figure-html/calibration-plug-in-1.svg "Figure 4: Mean of the estimated calibration error for the Brier score of a calibrated forecast for 1000 people. The people are in equal groups, and the forecasts of the groups are evenly spaced between 0 and 1. The dashed line marks the true calibration error, which is zero.")
>
> Figure 4: [Mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) [calibration error](#def-calibration-error) for the [Brier score](#def-brier-score) of a [calibrated forecast](#def-calibrated-forecast) for $1000$ people. The people are in equal groups, and the [forecasts](#def-probability-forecast) of the groups are evenly spaced between $0$ and $1$. The dashed line marks the true calibration error, which is zero.

# 6 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and other forms of these results). Gneiting and Raftery ([2007](#ref-gneiting2007strictly)) change the sign of the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), so a larger score is better. Duchi ([2026, sec. 14.1](#ref-duchi2026information)) also changes the sign for a scoring rule, and calls a loss as in [Definition 4](#def-proper-scoring-rule) a proper loss. For two [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), Lai et al. ([2011, sec. 1](#ref-lai2011evaluating)) define the [Brier score](#def-brier-score) with the term for the outcome $1$ only, which halves it.
>
> Murphy ([1973](#ref-murphy1973new)) divided the Brier score into the three parts of [Theorem 6](#thm-brier-decomposition). [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 15.1.1 of Duchi ([2026](#ref-duchi2026information)) gives the calibration part for every proper loss. Theorem 14.2.1 of that book expresses every proper loss in terms of a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function).
>
> [Theorem 7](#thm-calibration-plug-in) is one form of a wider problem. Consider [forecasts](#def-probability-forecast) for two outcomes, and suppose that the forecast [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) can take [infinitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-infinite-set) values in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that stays away from $0$ and $1$. Then no method can reliably tell every [calibrated forecast](#def-calibrated-forecast) from every badly [calibrated](#def-calibrated-forecast) one, even with a very large [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) ([Duchi 2026](#ref-duchi2026information), corollary 15.2.4).

> **NOTE:**
>
> **Exercise 1 (The excess expected score of a wrong forecast of rain)** Rain comes with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$. A forecaster says $0.4$.
>
> How much larger is the forecaster’s [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithmic score](#def-logarithmic-score) than the smallest possible one, in [nats](entropy.llms.md#def-nat)?

> **NOTE:**
>
> *Solution 1*. The forecaster’s score is larger by about $0.0915$ [nats](entropy.llms.md#def-nat). Let $p$ give rain the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, and let $q$ give it the probability $0.4$. By [Theorem 2](#thm-logarithmic-excess), the smallest [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) score belongs to $p$, and the difference is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence)
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 0.2 {\ln\mathopen{}\left(\frac{0.2}{0.4}\right)\mathclose{}} + 0.8 {\ln\mathopen{}\left(\frac{0.8}{0.6}\right)\mathclose{}} \\
> &\approx -0.1386 + 0.2301 \\
> &= 0.0915.
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Exercise 2 (The calibration error of a rain forecast)** A forecaster gives rain the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ on $40\%$ of days, and it rains on $60\%$ of those days. On the other days the forecaster gives rain the probability $0.2$, and it rains on $30\%$ of those days.
>
> What is the [calibration error](#def-calibration-error) for the [Brier score](#def-brier-score) on a day [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice)?

> **NOTE:**
>
> *Solution 2*. The [calibration error](#def-calibration-error) is $0.044$. By [Theorem 6](#thm-brier-decomposition) it is the average of the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) differences between the [forecast](#def-probability-forecast) and the true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). The two [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) “rain” and “no rain” have equal squared differences, which gives the factor $2$:
>
> $$\begin{aligned}
> 2 \mathopen{}\left(0.4 \, (0.8 - 0.6)^2 + 0.6 \, (0.2 - 0.3)^2\right)\mathclose{}
> &= 2 \, (0.016 + 0.006) \\
> &= 0.044.
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Exercise 3 (The same forecast every day)** A second forecaster knows only how often it rains on all the days of [Exercise 2](#exr-rain-calibration-error) together, and gives rain that [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) every day.
>
> Which of the two forecasters has the smaller [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score)?

> **NOTE:**
>
> *Solution 3*. The second forecaster has the smaller [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [Brier score](#def-brier-score), by $0.0008$. It rains with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.4 \times 0.6 + 0.6 \times 0.3 = 0.42$, so the second forecaster says $0.42$ every day. The expected score of that [forecast](#def-probability-forecast) is $2 \times 0.42 \times 0.58 = 0.4872$.
>
> By [Theorem 6](#thm-brier-decomposition), the expected score of the first forecaster is $0.4872$ minus the gain from telling the two kinds of days apart, plus the [calibration error](#def-calibration-error). The gain is
>
> $$2 \mathopen{}\left(0.4 \, (0.6 - 0.42)^2 + 0.6 \, (0.3 - 0.42)^2\right)\mathclose{} = 0.0432.
> \tag{27}$$
>
> The calibration error is $0.044$ by [Exercise 2](#exr-rain-calibration-error). So the first forecaster has the expected score $0.4872 - 0.0432 + 0.044 = 0.488$.
>
> The first forecaster does know something about each day. But the calibration error is slightly larger than the gain. If the first forecaster said $0.6$ and $0.3$ instead, then the expected score would be $0.4872 - 0.0432 = 0.444$, the smallest of the three.

> **NOTE:**
>
> **Exercise 4 (The sum of two proper scoring rules)** Let $L_1$ and $L_2$ be [proper scoring rules](#def-proper-scoring-rule) whose values are all finite, and let $L_1$ be [strictly proper](#def-strictly-proper).
>
> Show that the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) ${L\mathopen{}\left(q, y\right)\mathclose{}} = L_1(q, y) + L_2(q, y)$ is also [strictly proper](#def-strictly-proper).

> **NOTE:**
>
> *Solution 4*.
>
> Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$, and let $q$ be a different mass function. The [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is the sum of the expected losses. These expected losses are finite, because $Y$ has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values. In [Equation 28](#eq-sol-sum-of-scores), the first [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) holds because $L_2$ is [proper](#def-proper-scoring-rule), and the second one holds because $L_1$ is [strictly proper](#def-strictly-proper):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[L_1(p, Y)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[L_2(p, Y)\right]\mathclose{}} \\
> &\le {\mathbb{E}\mathopen{}\left[L_1(p, Y)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[L_2(q, Y)\right]\mathclose{}} \\
> &< {\mathbb{E}\mathopen{}\left[L_1(q, Y)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[L_2(q, Y)\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{28}$$
>
> So only the true mass function has the smallest expected loss under $L$.

> **NOTE:**
>
> **Exercise 5 (The spherical score is proper)** The spherical score of a [forecast](#def-probability-forecast) $q$ for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$ is
>
> $${L\mathopen{}\left(q, y\right)\mathclose{}} = -\frac{{q\mathopen{}\left(y\right)\mathclose{}}}{\sqrt{\sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}}^2}}.
> \tag{29}$$
>
> Show that the spherical score is a [proper scoring rule](#def-proper-scoring-rule).

> **NOTE:**
>
> *Solution 5*.
>
> Let $Y$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. The [Cauchy–Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) says that
>
> $$\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} {q\mathopen{}\left(k\right)\mathclose{}} \le \sqrt{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2} \, \sqrt{\sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}}^2}.
> \tag{30}$$
>
> We divide by the last [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) and change the sign:
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(q, Y\right)\mathclose{}}\right]\mathclose{}}
> = -\frac{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}} {q\mathopen{}\left(k\right)\mathclose{}}}{\sqrt{\sum_{k=1}^{K} {q\mathopen{}\left(k\right)\mathclose{}}^2}}
> \ge -\sqrt{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2}.
> \tag{31}$$
>
> The choice $q= p$ gives
>
> $${\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(p, Y\right)\mathclose{}}\right]\mathclose{}}
> = -\frac{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2}{\sqrt{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2}}
> = -\sqrt{\sum_{k=1}^{K} {p\mathopen{}\left(k\right)\mathclose{}}^2},
> \tag{32}$$
>
> so no [forecast](#def-probability-forecast) has a smaller [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) than $p$ ([Duchi 2026](#ref-duchi2026information), example 14.2.4).

# Further reading

> **NOTE:**
>
> - Duchi ([2026, chaps. 14–15](#ref-duchi2026information)): [proper scoring rules](proper-scoring-rules.llms.md#def-proper-scoring-rule) and calibration. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Gneiting and Raftery ([2007](#ref-gneiting2007strictly)): [proper scoring rules](proper-scoring-rules.llms.md#def-proper-scoring-rule) and their use in [estimation](https://morrison-lab.github.io/sds/estimation.html#def-estimate).

# References

Brier, Glenn W. 1950. “Verification of Forecasts Expressed in Terms of Probability.” *Monthly Weather Review* 78 (1): 1–3. <https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2>.

Dawson, Robert J. MacG. 1995. “The ‘Unusual Episode’ Data Revisited.” *Journal of Statistics Education* 3 (3). <https://doi.org/10.1080/10691898.1995.11910499>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Gneiting, Tilmann, and Adrian E. Raftery. 2007. “Strictly Proper Scoring Rules, Prediction, and Estimation.” *Journal of the American Statistical Association* 102 (477): 359–78. <https://doi.org/10.1198/016214506000001437>.

Lai, Tze Leung, Shulamith T. Gross, and David Bo Shen. 2011. “Evaluating Probability Forecasts.” *The Annals of Statistics* 39 (5): 2356–82. <https://doi.org/10.1214/11-AOS902>.

Murphy, Allan H. 1973. “A New Vector Partition of the Probability Score.” *Journal of Applied Meteorology* 12 (4): 595–600. <https://doi.org/10.1175/1520-0450(1973)012%3C0595:ANVPOT%3E2.0.CO;2>.

Back to top
