# Choosing between models by their divergence

Code

Published

Last modified: 2027-01-01 00:12:16 (PST)

Fit a small model and a [larger model](https://morrison-lab.github.io/sds/r-squared-nested-models.html#def-nested-regression-models) that contains it by [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle). The larger model always fits the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) at least as well. The larger model can still be worse for new [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). This page compares models by their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the data, and shows how much too good a [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) looks on its own sample. The correction gives the [Akaike information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-aic).

# 1 Loss on a sample and loss on new data

> **NOTE:**
>
> **Definition 1 (Average log loss of a model on a sample)**  
>
> Let $q$ be a model that gives a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) or a [density](https://morrison-lab.github.io/pds/random-variables.html#def-density-measure) $q(x)$ for each [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x$. The **average log loss** of $q$ on the observations $x_1, \ldots, x_n$ is the average of minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $q$ at each one:
>
> $$\hat{R}(q) \stackrel{\text{def}}{=}- \frac{1}{n}\sum_{i=1}^{n} {\ln\mathopen{}\left(q(x_i)\right)\mathclose{}}.
> \tag{1}$$
>
> For [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), each term is the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score) of $q$ at that observation.

> **NOTE:**
>
> **Example 1 (Ten flips under two models)**  
>
> Suppose that a coin shows heads in $6$ of $10$ flips. Under a model of a fair coin, every flip has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$, so the [average log loss](#def-sample-log-loss) is $\ln 2 \approx 0.693$ [nats](entropy.llms.md#def-nat). The [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) from these flips is $0.6$. Under a model with this heads probability, the average log loss is $- 0.6 {\ln\mathopen{}\left(0.6\right)\mathclose{}} - 0.4 {\ln\mathopen{}\left(0.4\right)\mathclose{}} \approx 0.673$ nats.

> **NOTE:**
>
> **Definition 2 (Expected log loss of a model)**  
>
> Let $X$ be a [new observation](https://morrison-lab.github.io/pds/loss-risk.html#def-new-observation) from the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) $p$ of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), and let $q$ be a model that gives a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) or a [density](https://morrison-lab.github.io/pds/random-variables.html#def-density-measure) $q(x)$ for each [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x$. The **expected log loss** of $q$ is the mean of minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $q$ at $X$:
>
> $${R\mathopen{}\left(q\right)\mathclose{}} \stackrel{\text{def}}{=}- {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(q(X)\right)\mathclose{}}\right]\mathclose{}}.
> \tag{2}$$
>
> For mass functions, the expected log loss is the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) of $q$ relative to $p$.
>
> A [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) depends on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). Its expected log loss is a mean over the new observation only, with the fitted model held fixed. So the expected log loss of a fitted model changes from sample to sample.

> **NOTE:**
>
> **Example 2 (Two models of a slightly biased coin)**  
>
> Suppose that the coin in [Example 1](#exm-sample-log-loss) really shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.55$. The [expected log loss](#def-expected-log-loss) of the fair model is again $\ln 2 \approx 0.693$ [nats](entropy.llms.md#def-nat). For the model with heads probability $0.6$, it is $- 0.55 {\ln\mathopen{}\left(0.6\right)\mathclose{}} - 0.45 {\ln\mathopen{}\left(0.4\right)\mathclose{}} \approx 0.693$ nats. So the two models are almost equally good for new flips, but the ten flips favor the second model, because $0.6$ is the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) from them.

> **NOTE:**
>
> **Proposition 1 (Expected log losses differ by the difference of the divergences)**  
>
> Let $p$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) or the [density](https://morrison-lab.github.io/pds/random-variables.html#def-density-measure) of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), and let $q$ and $r$ be two models. Suppose that their [Kullback–Leibler divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) and [expected log losses](#def-expected-log-loss) are finite. The difference of the expected log losses is the difference of the [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat):
>
> $${R\mathopen{}\left(q\right)\mathclose{}} - {R\mathopen{}\left(r\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{p(X)}{r(X)}\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of the divergence)} \\
> &= {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(r(X)\right)\mathclose{}} - {\ln\mathopen{}\left(q(X)\right)\mathclose{}}\right]\mathclose{}} && \text{(the terms } {\ln\mathopen{}\left(p(X)\right)\mathclose{}} \text{ cancel)} \\
> &= {R\mathopen{}\left(q\right)\mathclose{}} - {R\mathopen{}\left(r\right)\mathclose{}}. && \text{(definition of } R\text{)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 3 (The two models of the coin again)**  
>
> One flip of the coin in [Example 2](#exm-expected-log-loss) has the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p = (0.55, 0.45)$. [Table 1](#tbl-coin-log-loss) compares the two models.
>
> | Heads [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the model | [Expected log loss](#def-expected-log-loss) | [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) |
> |:---|---:|---:|
> | $0.5$ | $0.693147$ | $0.005008$ |
> | $0.6$ | $0.693285$ | $0.005146$ |
> | Difference | $0.000138$ | $0.000138$ |
>
> Table 1: Expected log loss and Kullback–Leibler divergence, in [nats](entropy.llms.md#def-nat), of two models of a coin that shows heads with probability $0.55$.
>
> Both numbers put the models in the same order. The [expected log loss](#def-expected-log-loss) is easier to [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate), because its definition does not use the unknown $p(X)$.

> **NOTE:**
>
> **Theorem 1 (The average log loss of a fitted model is too small on average, for two reasons)**  
>
> Let each parameter value $\theta$ give a model $q_{\theta}$. Let $X_1, \ldots, X_n$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), and let $\hat{\theta}$ be the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) from them. Let $\theta_0$ be a parameter value with the smallest [expected log loss](#def-expected-log-loss). Suppose that all the [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) below are finite. The expected log loss of the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) minus its [average log loss](#def-sample-log-loss) on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) has a mean that is the sum of two terms:
>
> $${\mathbb{E}\mathopen{}\left[{R\mathopen{}\left(q_{\hat{\theta}}\right)\mathclose{}} - \hat{R}(q_{\hat{\theta}})\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{R\mathopen{}\left(q_{\hat{\theta}}\right)\mathclose{}} - {R\mathopen{}\left(q_{\theta_0}\right)\mathclose{}}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[\hat{R}(q_{\theta_0}) - \hat{R}(q_{\hat{\theta}})\right]\mathclose{}}.
> \tag{5}$$
>
> Neither term is negative.

> **NOTE:**
>
> *Proof*. The parameter value $\theta_0$ does not depend on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), so the [average log loss](#def-sample-log-loss) of $q_{\theta_0}$ is an [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of its [expected log loss](#def-expected-log-loss):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\hat{R}(q_{\theta_0})\right]\mathclose{}}
> &= - \frac{1}{n}\sum_{i=1}^{n} {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(q_{\theta_0}(X_i)\right)\mathclose{}}\right]\mathclose{}} && \text{(linearity of expectation)} \\
> &= {R\mathopen{}\left(q_{\theta_0}\right)\mathclose{}}. && \text{(each } X_i \text{ has the distribution of the data)}
> \end{aligned}
> \tag{6}$$
>
> So ${\mathbb{E}\mathopen{}\left[\hat{R}(q_{\theta_0}) - {R\mathopen{}\left(q_{\theta_0}\right)\mathclose{}}\right]\mathclose{}}$ is zero, and adding it to the left side of [Equation 5](#eq-optimism-two-parts) gives the right side.
>
> The first term is not negative, because $\theta_0$ has the smallest expected log loss. The second term is not negative, because the [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) has the smallest average log loss on the sample.

> **NOTE:**
>
> **Example 4 (The two reasons in words)**  
>
> A laboratory [estimates](https://morrison-lab.github.io/sds/estimation.html#def-estimate) one mean from $20$ measurements. The first term is the harm from the error of the estimate: the [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) mean is not the best value for new measurements. The second term is the benefit from fitting: the estimated mean fits these $20$ measurements better than the best value does. The [average log loss](#def-sample-log-loss) on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) includes the benefit but not the harm.

# 2 Estimated means

> **NOTE:**
>
> **Definition 3 (Leading-means model)**  
>
> Let each [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $x = (x_1, \ldots, x_J)$ hold $J$ numbers. Let $d$ be a whole number from $0$ to $J$. The **leading-means model** with $d$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) says that the numbers are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) and [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) with the same known [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. The means of the first $d$ numbers can have any values $m_1, \ldots, m_d$, and the other means are $0$:
>
> $$q_m(x) \stackrel{\text{def}}{=}\prod_{j=1}^{J} \frac{1}{\sqrt{2 \pi\sigma^2}} {\operatorname{exp}\mathopen{}\left\{- \frac{{\mathopen{}\left(x_j - m_j\right)\mathclose{}}^2}{2 \sigma^2}\right\}\mathclose{}},
> \qquad m_j = 0 \text{ for } j > d.
> \tag{7}$$

> **NOTE:**
>
> **Example 5 (Changes in ten blood measurements)**  
>
> A study gives a drug to $20$ patients, and records the change in $J = 10$ blood measurements for each one. Before the study, the researchers put the measurements in order, from the one that they expect to change the most to the one that they expect to change the least. The [leading-means model](#def-first-means-model) with $3$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) allows the drug to change the means of only the first three measurements. The [maximum likelihood estimates](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) of these three means are the three [sample means](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean).

> **NOTE:**
>
> **Proposition 2 (The expected log loss grows with the squared errors of the means)**  
>
> Let the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) come from $J$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) numbers with [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu_1, \ldots, \mu_J$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. Let $q_m$ be a model with means $m_1, \ldots, m_J$ and the same variance. Its [expected log loss](#def-expected-log-loss) is a constant plus the sum of the [squared errors](https://morrison-lab.github.io/vcods/vector-calculus-derivative-rules.html#def-squared-error) of its means divided by $2 \sigma^2$:
>
> $${R\mathopen{}\left(q_m\right)\mathclose{}} = \tfrac{J}{2} {\ln\mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{}} + \sum_{j=1}^{J} \frac{{\mathopen{}\left(m_j - \mu_j\right)\mathclose{}}^2}{2 \sigma^2}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {R\mathopen{}\left(q_m\right)\mathclose{}}
> &= \tfrac{J}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}} + \sum_{j=1}^{J} \frac{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X_j - m_j\right)\mathclose{}}^2\right]\mathclose{}}}{2 \sigma^2} && \text{(Gaussian density)} \\
> &= \tfrac{J}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}} + \sum_{j=1}^{J} \frac{\sigma^2+ {\mathopen{}\left(m_j - \mu_j\right)\mathclose{}}^2}{2 \sigma^2} && \text{(variance plus squared error)} \\
> &= \tfrac{J}{2} {\ln\mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{}} + \sum_{j=1}^{J} \frac{{\mathopen{}\left(m_j - \mu_j\right)\mathclose{}}^2}{2 \sigma^2}. && \text{(add } \tfrac{1}{2} \text{ for each } j \text{)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 6 (One wrong mean)**  
>
> Let the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) be $1$. By [Proposition 2](#prp-expected-log-loss-means), a model that says $0$ for a mean that is really $0.5$ has an [expected log loss](#def-expected-log-loss) that is $0.5^2 / 2 = 0.125$ [nats](entropy.llms.md#def-nat) more than a model with the correct mean.

> **NOTE:**
>
> **Theorem 2 (On average, each estimated mean makes the average log loss too small by one over the number of observations)**  
>
> Let $X_1, \ldots, X_n$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) of $J$ independent [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) numbers with [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $\mu_1, \ldots, \mu_J$ and known [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. Fit the [leading-means model](#def-first-means-model) with $d$ means by [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle), and call the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) $\hat{q}$. Its [expected log loss](#def-expected-log-loss) minus its [average log loss](#def-sample-log-loss) on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) has a mean of $d / n$ [nats](entropy.llms.md#def-nat):
>
> $${\mathbb{E}\mathopen{}\left[{R\mathopen{}\left(\hat{q}\right)\mathclose{}} - \hat{R}(\hat{q})\right]\mathclose{}} = \frac{d}{n}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. Let $X_{ij}$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) number $j$ of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $i$, and let $\bar{X}_j$ denote the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of number $j$. The constants $\tfrac{J}{2} {\ln\mathopen{}\left(2 \pi\sigma^2\right)\mathclose{}}$ in the two [losses](https://morrison-lab.github.io/sds/model-validation.html#def-observation-loss) cancel.
>
> For $j > d$, the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) mean is $0$, which does not depend on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). A [new observation](https://morrison-lab.github.io/pds/loss-risk.html#def-new-observation) and an observation in the sample then have the same mean [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference from it, so number $j$ adds nothing to the left side.
>
> For $j \le d$, the fitted mean is $\bar{X}_j$. Its mean is $\mu_j$ and its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is $\sigma^2/ n$. Let $X_{*j}$ be number $j$ of a new observation, which is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the sample. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X_{*j} - \bar{X}_j\right)\mathclose{}}^2\right]\mathclose{}} &= \sigma^2+ \frac{\sigma^2}{n}, \\
> {\mathbb{E}\mathopen{}\left[\frac{1}{n}\sum_{i=1}^{n} {\mathopen{}\left(X_{ij} - \bar{X}_j\right)\mathclose{}}^2\right]\mathclose{}} &= \sigma^2- \frac{\sigma^2}{n}.
> \end{aligned}
> \tag{11}$$
>
> The first line adds the variances of two independent terms. The second line is the mean of the [sample variance](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-variance) with $n$ in the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator). The difference of the two lines is $2 \sigma^2/ n$. In the losses, that difference is divided by $2 \sigma^2$, so number $j$ adds $1 / n$ to the left side. There are $d$ such numbers.

> **NOTE:**
>
> **Example 7 (Too few means and too many)**  
>
> In the study in [Example 5](#exm-first-means-model), suppose that the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is $1$ and the true mean changes are $\mu_j = 1 / j$. [Figure 1](#fig-optimism-means) shows the mean of each [loss](https://morrison-lab.github.io/sds/model-validation.html#def-observation-loss) over many studies of $20$ patients. The mean of the [average log loss](#def-sample-log-loss) on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) falls with every added mean. The mean of the [expected log loss](#def-expected-log-loss) falls at first and then rises, and the model with $4$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) has the smallest one. By [Proposition 2](#prp-expected-log-loss-means), a mean that a model leaves out adds half of its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) to the expected log loss. The means that this model leaves out are smaller than the typical error of an [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) mean.
>
> Show code
>
> ``` downlit
> # mean of each loss for the model with the first d means, less a constant
> n_patients <- 20
> true_means <- 1 / (1:10)
> n_means <- 0:10
> left_out <- rev(cumsum(c(0, rev(true_means^2)))) / 2
> loss_new <- left_out + n_means / (2 * n_patients)
> loss_sample <- left_out - n_means / (2 * n_patients)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = n_means,
>   y = loss_new,
>   type = "b",
>   pch = 19,
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(-0.3, 0.8),
>   xlab = "Number of estimated means",
>   ylab = "Mean loss above the minimum (nats)"
> )
> lines(
>   x = n_means,
>   y = loss_sample,
>   type = "b",
>   pch = 17,
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> legend(
>   x = "topright",
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   pch = c(19, 17),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("new observation", "sample of 20 patients")
> )
> par(old_par)
> ```
>
> [![Two sets of connected points show mean losses against the number of estimated means, from 0 to 10. Both start at the same height, about 0.77 nats, at 0 means and fall steeply at first. The solid line for new observations is lowest at 4 means, at about 0.16 nats, and rises slowly to 0.25 at 10. The dashed line for the sample keeps falling, to about minus 0.25 at 10.](model-selection-divergence_files/figure-html/optimism-means-1.svg)](model-selection-divergence_files/figure-html/optimism-means-1.svg "Figure 1: Means, over many samples of 20 patients, of the expected log loss and the average log loss of fitted models of ten blood measurements. Each model estimates the means of the first few measurements and sets the others to 0. The smallest possible expected log loss is subtracted from both.")
>
> Figure 1: [Means](https://morrison-lab.github.io/pds/expectation.html#def-expectation), over many [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of $20$ patients, of the [expected log loss](#def-expected-log-loss) and the [average log loss](#def-sample-log-loss) of [fitted models](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) of ten blood measurements. Each model [estimates](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the means of the first few measurements and sets the others to $0$. The smallest possible expected log loss is subtracted from both.

# 3 Akaike information criterion

> **NOTE:**
>
> **Corollary 1 (AIC divided by twice the number of observations is an unbiased estimate of the mean expected log loss)**  
>
> Fit the [leading-means model](#def-first-means-model) with $d$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) to $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) as in [Theorem 2](#thm-optimism-means), and call the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) $\hat{q}$. Let $\operatorname{AIC}$ be its [Akaike information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-aic), which is minus twice the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) plus twice the number $d$ of [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) parameters. The mean of $\operatorname{AIC}/ (2 n)$ is the mean of the [expected log loss](#def-expected-log-loss) ${R\mathopen{}\left(\hat{q}\right)\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[\frac{\operatorname{AIC}}{2 n}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{R\mathopen{}\left(\hat{q}\right)\mathclose{}}\right]\mathclose{}}.
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) of the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) is $- n\, \hat{R}(\hat{q})$. So [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) gives
>
> $$\begin{aligned}
> \frac{\operatorname{AIC}}{2 n}
> &= \frac{2 n\, \hat{R}(\hat{q}) + 2 d}{2 n} && \text{(formula for AIC)} \\
> &= \hat{R}(\hat{q}) + \frac{d}{n}. && \text{(divide)}
> \end{aligned}
> \tag{13}$$
>
> By [Theorem 2](#thm-optimism-means), the mean of the last line is the mean of ${R\mathopen{}\left(\hat{q}\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 8 (The penalty for four means and** $20$ patients)  
>
> For the model with $4$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) in [Example 7](#exm-optimism-means), the [average log loss](#def-sample-log-loss) on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is too small by $4 / 20 = 0.2$ [nats](entropy.llms.md#def-nat) [on average](https://morrison-lab.github.io/pds/expectation.html#def-expectation). [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) adds $2 \cdot 4 = 8$ to minus twice the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik). Dividing by $2 \cdot 20 = 40$ gives the same $0.2$ nats.

> **NOTE:**
>
> *Remark 1* (AIC and the divergence).
>
> The [expected log loss](#def-expected-log-loss) and the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) differ by a number that is the same for every model. So [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) does not [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) itself. By [Proposition 1](#prp-expected-log-loss-divergence), the difference in AIC between two models, divided by $2 n$, is an [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) estimate of the difference of their mean divergences.

> **NOTE:**
>
> *Remark 2* (The smallest AIC is not unbiased).
>
> [Corollary 1](#cor-aic-unbiased) holds for a number of [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) that is chosen before the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) are seen. The smallest [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) among several models is often the smallest by chance. [On average](https://morrison-lab.github.io/pds/expectation.html#def-expectation), the smallest AIC divided by $2 n$ is at most the smallest mean [expected log loss](#def-expected-log-loss) among the models.

> **NOTE:**
>
> **Proposition 3 (AIC keeps the last mean when its squared standardized estimate is more than two)**  
>
> Let $d$ be a whole number from $1$ to $J$. Fit the [leading-means models](#def-first-means-model) with $d - 1$ and $d$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) to the same $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). Let $\bar{x}_d$ be the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of number $d$. The model with $d$ means has the smaller [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) exactly when the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) sample mean, divided by its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2/ n$, is more than $2$:
>
> $$\frac{n\, \bar{x}_d^2}{\sigma^2} > 2.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The two [fitted models](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) differ only in the mean of number $d$, which is $0$ in the first model and $\bar{x}_d$ in the second. Minus twice the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik) of the second model is smaller by
>
> $$\begin{aligned}
> \frac{1}{\sigma^2} {\sum_{i=1}^{n} \mathopen{}\left(x_{id}^2 - {\mathopen{}\left(x_{id} - \bar{x}_d\right)\mathclose{}}^2\right)\mathclose{}}
> &= \frac{1}{\sigma^2} {\sum_{i=1}^{n} \mathopen{}\left(2 x_{id} \bar{x}_d - \bar{x}_d^2\right)\mathclose{}} && \text{(square the difference)} \\
> &= \frac{n\, \bar{x}_d^2}{\sigma^2}. && \text{(add over the observations)}
> \end{aligned}
> \tag{15}$$
>
> The second model has one more parameter, so its penalty is larger by $2$. Its [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) is smaller exactly when the decrease in [Equation 15](#eq-aic-last-mean-proof) is more than $2$.

> **NOTE:**
>
> **Example 9 (AIC sometimes keeps a mean that is really zero)**  
>
> Suppose that the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is $1$. If the true mean of number $d$ is $0$, the standardized [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) $\sqrt{n} \, \bar{X}_d$ has a [standard Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal) at every [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size. By [Proposition 3](#prp-aic-last-mean), [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) keeps the mean when the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of this estimate is more than $2$. This [event](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-event) has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) about $0.157$. AIC therefore keeps an unnecessary mean about once in six studies, however large each study is. [Figure 2](#fig-aic-last-mean) also shows a true mean of $0.2$, which AIC keeps more often as the sample grows.
>
> Show code
>
> ``` downlit
> # probability that the squared standardized estimate is more than 2
> keep_probability <- function(n_obs, true_mean) {
>   shift <- sqrt(n_obs) * true_mean
>   pnorm(-sqrt(2) - shift) + pnorm(-sqrt(2) + shift)
> }
> sample_sizes <- 1:500
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = sample_sizes,
>   y = keep_probability(sample_sizes, true_mean = 0.2),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Number of observations",
>   ylab = "Probability of keeping the mean"
> )
> lines(
>   x = sample_sizes,
>   y = keep_probability(sample_sizes, true_mean = 0),
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> legend(
>   x = "right",
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("true mean 0.2", "true mean 0")
> )
> par(old_par)
> ```
>
> [![Two curves of the probability of keeping the last mean against the number of observations, from 1 to 500. For a true mean of 0, a dashed line is flat at about 0.16. For a true mean of 0.2, a solid curve starts at about 0.17, passes one half near 50 observations, and is almost 1 from about 300.](model-selection-divergence_files/figure-html/aic-last-mean-1.svg)](model-selection-divergence_files/figure-html/aic-last-mean-1.svg "Figure 2: Probability that AIC keeps one more mean in a Gaussian model with variance 1, for a true mean of 0.2 and for a true mean of 0.")
>
> Figure 2: [Probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) keeps one more mean in a [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) model with [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$, for a true mean of $0.2$ and for a true mean of $0$.

> **NOTE:**
>
> *Remark 3* (Other models).
>
> Suppose that the [density](https://morrison-lab.github.io/pds/random-variables.html#def-density-measure) of a model changes smoothly with its parameters, and that one parameter value gives the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). For large [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), the mean in [Equation 10](#eq-optimism-means) is then approximately the number of [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) parameters divided by $n$ ([Hastie et al. 2009, sec. 7.5](#ref-hastie2009elements)). Each of the two terms in [Theorem 1](#thm-optimism-two-parts) is approximately half of this number. If no parameter value gives the distribution of the data, the number of parameters can be the wrong penalty.

> **NOTE:**
>
> *Remark 4* (AIC and the length of a description).
>
> A [two-part description length](minimum-description-length.llms.md#def-two-part-description-length) also adds a penalty to minus the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik). Its penalty is the number of [bits](entropy.llms.md#def-bit) that name the model. An [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) from $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) usually has an error near a multiple of $1 / \sqrt{n}$, so it is enough to name one of about $\sqrt{n}$ values, which takes about $\tfrac{1}{2} \log_2 n$ bits for each parameter. In [nats](entropy.llms.md#def-nat), two times this penalty is the ${\ln\mathopen{}\left(n\right)\mathclose{}}$ for each parameter in the [Bayesian information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-bic).

> **NOTE:**
>
> *Remark 5* (AIC and a description length have different goals).
>
> [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) charges $1$ [nat](entropy.llms.md#def-nat) for each parameter at every [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size, which is about $1.44$ [bits](entropy.llms.md#def-bit). AIC [estimates](https://morrison-lab.github.io/sds/estimation.html#def-estimate) the [loss](https://morrison-lab.github.io/sds/model-validation.html#def-observation-loss) of a [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) on [new observations](https://morrison-lab.github.io/pds/loss-risk.html#def-new-observation). A [two-part description length](minimum-description-length.llms.md#def-two-part-description-length) counts the bits that send a model and the observed [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) to a reader.

> **NOTE:**
>
> *Remark 6* (Sources). Akaike ([1974](#ref-akaike1974new)) describes the criterion and its connection with the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). Hastie et al. ([2009, sec. 7.4](#ref-hastie2009elements) to 7.7) study a closely related gap, which the book calls the optimism of the [training error](https://morrison-lab.github.io/sds/model-validation.html#def-training-mse), and compare [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) with the [Bayesian information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-bic).

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (The Bayesian information criterion and an unnecessary mean)**  
>
> The [Bayesian information criterion](https://morrison-lab.github.io/sds/model-validation.html#def-bic) charges ${\ln\mathopen{}\left(n\right)\mathclose{}}$ for each parameter, and [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) charges $2$. Use the Bayesian information criterion to choose between the [leading-means models](#def-first-means-model) with $d - 1$ and $d$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation). Suppose that the true mean of number $d$ is $0$.
>
> Show that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that this criterion keeps the unnecessary mean tends to zero as $n$ tends to infinity.

> **NOTE:**
>
> *Solution 1*.
>
> The proof of [Proposition 3](#prp-aic-last-mean) works for any penalty. With ${\ln\mathopen{}\left(n\right)\mathclose{}}$ in place of $2$, the condition for keeping the mean is $n\, \bar{x}_d^2 / \sigma^2> {\ln\mathopen{}\left(n\right)\mathclose{}}$.
>
> The true mean is $0$, so the standardized [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) $Z = \sqrt{n} \, \bar{X}_d / \sigma$ has a [standard Gaussian distribution](https://morrison-lab.github.io/pds/random-variables.html#def-normal) for every $n$. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of keeping the mean is
>
> $${\Pr\mathopen{}\left(Z^2 > {\ln\mathopen{}\left(n\right)\mathclose{}}\right)\mathclose{}}.
> \tag{16}$$
>
> The [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $Z^2$ does not depend on $n$, and ${\ln\mathopen{}\left(n\right)\mathclose{}}$ tends to infinity, so this probability tends to zero.

> **NOTE:**
>
> **Exercise 2 (The sample size at which AIC keeps a small mean)**  
>
> Let $d$ be the number of [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) in the larger of two [leading-means models](#def-first-means-model). The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) in both models is $1$. The [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of number $d$ is $0.15$.
>
> What is the smallest [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size for which the model with $d$ means has a smaller [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) than the model with $d - 1$?

> **NOTE:**
>
> *Solution 2*.
>
> The exercise compares models with $d$ and $d - 1$ [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation). [Proposition 3](#prp-aic-last-mean) says that the model with $d$ means has the smaller [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic) exactly when
>
> $$\frac{n\cdot 0.15^2}{1} > 2.
> \tag{17}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance). Dividing both sides by $0.15^2 = 0.0225$ gives $n> 88.9$. So the smallest [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size is $89$.

# Further reading

> **NOTE:**
>
> - Hastie et al. ([2009, secs. 7.4–7.7](#ref-hastie2009elements)): [optimism](model-selection-divergence.llms.md#thm-optimism-two-parts), [AIC](https://morrison-lab.github.io/sds/model-validation.html#def-aic), and [BIC](https://morrison-lab.github.io/sds/model-validation.html#def-bic). A free copy is on [the authors’ website](https://hastie.su.domains/ElemStatLearn/).

# References

Akaike, Hirotugu. 1974. “A New Look at the Statistical Model Identification.” *IEEE Transactions on Automatic Control* 19 (6): 716–23. <https://doi.org/10.1109/TAC.1974.1100705>.

Hastie, Trevor, Robert Tibshirani, and Jerome Friedman. 2009. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*. 2nd ed. Springer. <https://doi.org/10.1007/978-0-387-84858-7>.

Back to top
