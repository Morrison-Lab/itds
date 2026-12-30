# KL divergence and maximum likelihood

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 12:45:17 (PST)

The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of one model from another is the number of [bits](entropy.llms.md#def-bit) per value that a code built for the model wastes, by the [cross-entropy decomposition](source-coding.llms.md#thm-cross-entropy-decomposition). This page applies that to data, and shows that the model a [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) picks is the model with the least waste.

## 1 Maximum likelihood

> **NOTE:**
>
> **Theorem 1 (Maximum likelihood minimizes the divergence from the data)** Let $x_1, \ldots, x_n$ be data, and let $\mathop{\hat{\mathbb{p}}}\nolimits$ be their [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution). Let $q_\theta$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) with $q_\theta(v) > 0$ wherever $\mathop{\hat{\mathbb{p}}}\nolimits(v) > 0$, for parameter values $\theta$. Then $\theta$ maximizes the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik) $\prod_{i=1}^n q_\theta(x_i)$ exactly when it minimizes the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, q_\theta\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Let $n_v$ be the number of data equal to $v$. Then $n_v = n \, \mathop{\hat{\mathbb{p}}}\nolimits(v)$.
>
> Group the terms of the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) by value:
>
> $$\sum_{i=1}^n \log_2 q_\theta(x_i) = \sum_v n \, \mathop{\hat{\mathbb{p}}}\nolimits(v) \log_2 q_\theta(v). \tag{1}$$
>
> Divide by $n$. The right side is minus the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits, q_\theta\right)\mathclose{}}$:
>
> $$\frac{1}{n} \sum_{i=1}^n \log_2 q_\theta(x_i) = -{\mathbb{H}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits, q_\theta\right)\mathclose{}}. \tag{2}$$
>
> By the [cross-entropy decomposition](source-coding.llms.md#thm-cross-entropy-decomposition), the cross-entropy is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $\mathop{\hat{\mathbb{p}}}\nolimits$ plus the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $$-{\mathbb{H}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits, q_\theta\right)\mathclose{}} = -{\mathbb{H}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits\right)\mathclose{}} - {{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, q_\theta\right)\mathclose{}}. \tag{3}$$
>
> The entropy ${\mathbb{H}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits\right)\mathclose{}}$ does not depend on $\theta$. So $\theta$ maximizes the average log-likelihood exactly when it minimizes ${{D_{\mathrm{KL}}}\mathopen{}\left(\mathop{\hat{\mathbb{p}}}\nolimits \,\Vert\, q_\theta\right)\mathclose{}}$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) increases, and dividing by $n$ keeps the order, so $\theta$ maximizes the average log-likelihood exactly when it maximizes the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik).

> **NOTE:**
>
> **Example 1 (The divergence from the data for coin flips)** A coin is flipped $100$ times, and it lands heads $70$ times. The chunk below follows [Theorem 1](#thm-maximum-likelihood-kl-divergence) for the [Bernoulli](https://morrison-lab.github.io/pds/random-variables.html#def-bernoulli) models with the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $0.1, 0.2, \ldots, 0.9$. It prints the divergence of each model from the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution), the average [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik), and minus the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the empirical distribution minus the divergence.
>
> Show code
>
> ``` downlit
> n_flips <- 100
> n_heads <- 70
> empirical <- c(tails = n_flips - n_heads, heads = n_heads) / n_flips
> success_prob <- seq(0.1, 0.9, by = 0.1)
> empirical_entropy <- -sum(empirical * log2(empirical))
> divergence <- numeric(length(success_prob))
> avg_loglik <- numeric(length(success_prob))
> for (j in seq_along(success_prob)) {
>   model <- c(1 - success_prob[j], success_prob[j])
>   divergence[j] <- sum(empirical * log2(empirical / model))
>   avg_loglik[j] <- sum(empirical * log2(model))
> }
> decomposition <- -empirical_entropy - divergence
> data.frame(
>   success_prob,
>   divergence = round(divergence, 4),
>   avg_loglik = round(avg_loglik, 4),
>   decomposition = round(decomposition, 4)
> )
> ```
>
> The last two columns agree, as the proof says. The divergence is smallest, at $0$ [bits](entropy.llms.md#def-bit), and the average log-likelihood is largest for the model with probability of heads $0.7$, which is the fraction of heads in the data, so that model is the empirical distribution. [Figure 1](#fig-maximum-likelihood-kl-divergence) shows both quantities for every such model.
>
> Show code
>
> ``` downlit
> # divergence and average log-likelihood of each model, for 70 heads in 100 flips
> heads_chance <- seq(0.01, 0.99, by = 0.005)
> heads_fraction <- 0.7
> mean_loglik <- heads_fraction * log2(heads_chance) +
>   (1 - heads_fraction) * log2(1 - heads_chance)
> # at the fraction of heads itself, the divergence is zero
> best_loglik <- heads_fraction * log2(heads_fraction) +
>   (1 - heads_fraction) * log2(1 - heads_fraction)
> model_colors <- c("#0072B2", "#D55E00")
> old_par <- par(mar = c(6.5, 4, 1, 1), las = 1)
> matplot(
>   x = heads_chance,
>   y = cbind(best_loglik - mean_loglik, mean_loglik),
>   type = "l",
>   lty = 1:2,
>   lwd = 2,
>   col = model_colors,
>   xlim = c(0, 1),
>   ylim = c(-4, 4),
>   xlab = "Probability of heads in the model",
>   ylab = "Bits per flip"
> )
> abline(v = heads_fraction, lty = 3, lwd = 2)
> legend(
>   "bottom",
>   legend = c("divergence", "average log-likelihood"),
>   col = model_colors,
>   lty = 1:2,
>   lwd = 2,
>   horiz = TRUE,
>   text.width = NA,
>   bty = "n",
>   inset = c(0, -0.38),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](kl-divergence_files/figure-html/maximum-likelihood-kl-divergence-plot-1.svg)](kl-divergence_files/figure-html/maximum-likelihood-kl-divergence-plot-1.svg "Figure 1: Divergence of each coin model from the empirical distribution of 70 heads in 100 flips, and average log-likelihood of the model. The dotted line marks the fraction of heads. The dashed curve continues below the plot.")
>
> Figure 1: [Divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of each coin model from the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) of $70$ heads in $100$ flips, and average [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) of the model. The dotted line marks the [fraction of heads](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion). The dashed curve continues below the plot.

> **NOTE:**
>
> *Remark 1* (One labeled example). Take a single labeled example, so that $n = 1$. The [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) then puts all its mass on the observed label. So [Theorem 1](#thm-maximum-likelihood-kl-divergence) says that the model with the largest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) for that label is the model with the smallest divergence from it. This single-example case is the one that [the cross-entropy loss remark](source-coding.llms.md#rem-cross-entropy-loss) describes.

## 2 Evidence for the true model

> **NOTE:**
>
> **Theorem 2 (Data favor the true model at the rate of the divergence)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set), both positive everywhere. Let $X_1, X_2, \ldots$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws from $p$. Then the average [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) [converges in probability](https://morrison-lab.github.io/pds/limit-theorems.html#def-convergence-in-probability) to the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $$\frac{1}{n}\sum_{i=1}^n\log_2 \frac{p(X_i)}{q(X_i)} \longrightarrow {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \quad \text{as } n \to \infty. \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $L_i = \log_2 \frac{p(X_i)}{q(X_i)}$. The $L_i$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) and have the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), because the $X_i$ do. Their common [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is
>
> $${\mathbb{E}\mathopen{}\left[L_i\right]\mathclose{}} = \sum_x p(x) \log_2 \frac{p(x)}{q(x)} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. \tag{5}$$
>
> The $L_i$ take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, so their [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is finite. If the variance is $0$, then each $L_i$ equals its mean with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, and so does their average. Otherwise, by the [weak law of large numbers](https://morrison-lab.github.io/pds/limit-theorems.html#thm-wlln), the [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the $L_i$ [converges in probability](https://morrison-lab.github.io/pds/limit-theorems.html#def-convergence-in-probability) to their mean.

> **NOTE:**
>
> **Example 2 (A fair coin against a model that expects heads)** A coin is fair, and a model says that it lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the model from the truth is
>
> $$\frac{1}{2} \log_2 \frac{0.5}{0.6} + \frac{1}{2} \log_2 \frac{0.5}{0.4} \approx -0.131517 + 0.160964 = 0.029447 \tag{6}$$
>
> [bits](entropy.llms.md#def-bit) per flip. [Figure 2](#fig-data-favor-the-true-model) adds up the [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in [Theorem 2](#thm-data-favor-the-true-model) flip by flip, for six simulated coins.
>
> Show code
>
> ``` downlit
> n_flips <- 2000
> n_coins <- 6
> fair <- c(tails = 0.5, heads = 0.5)
> model <- c(tails = 0.4, heads = 0.6)
> bits_per_side <- log2(fair / model)
> divergence <- sum(fair * bits_per_side)
> simulate_evidence <- function(coin) {
>   flips <- sample(names(fair), size = n_flips, replace = TRUE)
>   cumsum(bits_per_side[flips])
> }
> set.seed(1)
> evidence <- vapply(seq_len(n_coins), simulate_evidence, numeric(n_flips))
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> matplot(
>   x = seq_len(n_flips),
>   y = evidence,
>   type = "l",
>   lty = 1,
>   col = "#0072B2",
>   bty = "l",
>   xlab = "Flips",
>   ylab = "Bits in favor of the fair coin"
> )
> abline(h = 0, col = "gray60")
> abline(a = 0, b = divergence, lty = 2, lwd = 3, col = "#D55E00")
> par(old_par)
> ```
>
> [![Six jagged lines over 2000 flips. The height is the number of bits of evidence for the fair coin. All six start near 0 and some dip below it in the first few hundred flips. Later they rise around a dashed straight line, which reaches about 59 bits at 2000 flips.](kl-divergence_files/figure-html/data-favor-the-true-model-1.svg)](kl-divergence_files/figure-html/data-favor-the-true-model-1.svg "Figure 2: Bits in favor of the true model for six simulated coins, and a dashed line that rises by the divergence at each flip.")
>
> Figure 2: [Bits](entropy.llms.md#def-bit) in favor of the true model for six simulated coins, and a dashed line that rises by the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) at each flip.
>
> At a height of $10$, the fair coin gives the flips so far $2^{10}$ times the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the model gives them. After a few flips, the wrong model can be ahead. After many flips, the average number of [bits](entropy.llms.md#def-bit) per flip is close to the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of the dashed line, as [Theorem 2](#thm-data-favor-the-true-model) says.

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (Two models for four flips)** A coin lands heads three times in four flips. One model gives heads [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$, and another gives it probability $0.9$.
>
> Which model has the smaller [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set)?

> **NOTE:**
>
> *Solution 1*. The model with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$ has the smaller [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). The [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution) gives heads $3/4$ and tails $1/4$. The divergences of the two models from it, in [bits](entropy.llms.md#def-bit), are
>
> $$\begin{aligned}
> \text{model } 0.5: \quad & \tfrac{3}{4} \log_2 \frac{0.75}{0.5} + \tfrac{1}{4} \log_2 \frac{0.25}{0.5} \approx 0.439 - 0.250 = 0.189, \\
> \text{model } 0.9: \quad & \tfrac{3}{4} \log_2 \frac{0.75}{0.9} + \tfrac{1}{4} \log_2 \frac{0.25}{0.1} \approx -0.197 + 0.330 = 0.133.
> \end{aligned}
> \tag{7}$$
>
> [Theorem 1](#thm-maximum-likelihood-kl-divergence) says that this model also gives the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) the larger [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik), and it does: $0.9^3 \cdot 0.1 \approx 0.073$ against $0.5^4 \approx 0.063$.

> **NOTE:**
>
> **Exercise 2 (Flips for ten bits)** Take the fair coin and the model of [Example 2](#exm-data-favor-the-true-model).
>
> After how many flips does the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [bits](entropy.llms.md#def-bit) in favor of the fair coin first reach $10$?

> **NOTE:**
>
> *Solution 2*. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [bits](entropy.llms.md#def-bit) first reaches $10$ at $340$ flips. Each flip adds the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) on average, which is about $0.029447$ bits. The flips add up, so $n$ of them add $0.029447 \, n$ bits on average. Setting $0.029447 \, n= 10$ gives
>
> $$n\approx 339.6. \tag{8}$$
>
> The next whole number is $340$.

> **NOTE:**
>
> **Exercise 3 (Ten bits for the biased coin)** Exchange the coin and the model of [Example 2](#exm-data-favor-the-true-model). The coin now lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, and the model says that the coin is fair.
>
> After how many flips does the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [bits](entropy.llms.md#def-bit) in favor of the true model first reach $10$?

> **NOTE:**
>
> *Solution 3*. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [bits](entropy.llms.md#def-bit) first reaches $10$ at $345$ flips. The expected number for one flip is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the model from the coin:
>
> $$0.6 \log_2 \frac{0.6}{0.5} + 0.4 \log_2 \frac{0.4}{0.5} \approx 0.157821 - 0.128771 \approx 0.02905.
> \tag{9}$$
>
> Dividing $10$ by this number gives about $344.2$. The next whole number is $345$. In [Exercise 2](#exr-flips-for-ten-bits) the result is $340$ flips. The two results differ because the divergence changes a little when the coin and the model are exchanged.

> **NOTE:**
>
> **Exercise 4 (The best model of ten rolls)** A three-sided die is rolled ten times. It shows side $1$ five times, side $2$ three times, and side $3$ twice.
>
> What is the largest average [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik), in [bits](entropy.llms.md#def-bit) per roll, that a model of the die can have?

> **NOTE:**
>
> *Solution 4*. The largest average [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) is about $-1.485$ [bits](entropy.llms.md#def-bit) per roll. By the proof of [Theorem 1](#thm-maximum-likelihood-kl-divergence), the average log-likelihood of a model is minus the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [empirical distribution](https://morrison-lab.github.io/sds/nonparametric-models.html#def-empirical-distribution), minus the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the model from it. The divergence is never negative, and it is zero for the model that gives the sides the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$, $0.3$, and $0.2$. So the largest value is minus the entropy:
>
> $$0.5 \log_2 0.5 + 0.3 \log_2 0.3 + 0.2 \log_2 0.2 \approx -0.500 - 0.521 - 0.464 = -1.485.
> \tag{10}$$

## Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.1](#ref-duchi2026information)): the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence) and its basic properties. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, secs. 2.3 and 2.6](#ref-cover2006elements)): the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence), there called [relative entropy](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence).
> - MacKay ([2003, sec. 2.6](#ref-mackay2003information)): the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence) and Gibbs’ [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).
> - Murphy ([2022, sec. 6.2](#ref-murphy2022probabilistic)): the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence), its link to [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle), and the effect of exchanging its two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). A free copy is on [the author’s book page](https://probml.github.io/pml-book/book1.html).

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Murphy, Kevin P. 2022. *Probabilistic Machine Learning: An Introduction*. MIT Press. <https://probml.github.io/pml-book/book1.html>.

Back to top
