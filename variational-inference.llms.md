# Variational inference

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 02:02:51 (PST)

The [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of an unobserved quantity is often too hard to compute. Variational inference replaces it with a simpler stand-in that is close to it, where closeness is measured by the [KL divergence](kl-divergence.llms.md).

## 1 The evidence lower bound

> **NOTE:**
>
> **Definition 1 (Evidence lower bound (ELBO))**  
>
> Let $x$ be observed data, and let $z$ be an unobserved [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), with [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$. Let $q$ be a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for $z$. Require that $q$ gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) zero to every value $z$ where the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) ${\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}$ is zero. The **evidence lower bound** (**ELBO**) of $q$ is the average, over $z$ drawn from $q$, of the difference between the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ and the logarithm of $q(z)$:
>
> $${\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}} = {\mathbb{E}_{q}\mathopen{}\left[{\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}}\right]\mathclose{}}. \tag{1}$$

> **NOTE:**
>
> **Lemma 1 (The evidence lower bound is a sum over the values of the unobserved variable)**  
>
> Let $x$, $z$, and $q$ be as in [Definition 1](#def-evidence-lower-bound). The [evidence lower bound](#def-evidence-lower-bound) of $q$ is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the values $z$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q(z)$:
>
> $${\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}} = \sum_z q(z) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}}\right)\mathclose{}. \tag{2}$$

> **NOTE:**
>
> *Proof*. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a function of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) is the sum of its values, each multiplied by its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). In [Equation 1](#eq-evidence-lower-bound) the probability of $z$ is $q(z)$.

> **NOTE:**
>
> **Example 1 (Two coins and one toss)**  
>
> One of two coins is chosen, each with [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, and tossed once. One coin is fair and the other has heads on both sides. The toss lands heads. This result is the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $x$, and the coin is the unobserved variable $z$. Their [joint probabilities](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) are
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(x, \text{fair}\right)\mathclose{}} &= \tfrac{1}{2} \cdot \tfrac{1}{2}, \\
> {\mathbb{p}\mathopen{}\left(x, \text{two-headed}\right)\mathclose{}} &= \tfrac{1}{2} \cdot 1.
> \end{aligned}
> \tag{3}$$
>
> Let $q$ give each coin probability $1/2$. With [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), the [ELBO](#def-evidence-lower-bound) of $q$ is the sum in [Lemma 1](#lem-evidence-lower-bound-sum):
>
> $$\begin{aligned}
> {\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(\ln \tfrac{1}{4} - \ln \tfrac{1}{2}\right)\mathclose{} && \text{(fair)} \\
> &\quad + \tfrac{1}{2} \mathopen{}\left(\ln \tfrac{1}{2} - \ln \tfrac{1}{2}\right)\mathclose{} && \text{(other)} \\
> &= \tfrac{1}{2} \ln \tfrac{1}{2} && \text{(combine)} \\
> &\approx -0.347. && \text{(evaluate)}
> \end{aligned}
> \tag{4}$$
>
> The [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) ${\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}$ is the sum of the two joint probabilities, $3/4$. Its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is about $-0.288$, and the ELBO is below it.

> **NOTE:**
>
> **Theorem 1 (The log evidence is the ELBO plus a divergence)** Let ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ and $q$ be as in [Definition 1](#def-evidence-lower-bound). Let ${\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} = \sum_z {\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ be the [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) of the data, also called its [marginal likelihood](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood). The evidence is nonzero, because a data value $x$ was observed. Then the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the evidence is the [ELBO](#def-evidence-lower-bound) of $q$ plus the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior):
>
> $${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}} = {\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, {\mathbb{p}\mathopen{}\left(\cdot \mid x\right)\mathclose{}}\right)\mathclose{}}. \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $z$ be a value with $q(z) > 0$. Then ${\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}} \ne 0$, and ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}} = {\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}} \, {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}$. Apply $\operatorname{log}$ to both sides and rearrange:
>
> $${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}} = {\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}\right\}\mathclose{}}. \tag{6}$$
>
> Add and subtract ${\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}}$ on the right:
>
> $${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}} = \mathopen{}\left({\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}}\right)\mathclose{} + \mathopen{}\left({\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}. \tag{7}$$
>
> Multiply both sides by $q(z)$, then sum over the values $z$ with $q(z) > 0$. The left side sums to ${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}$, because $q$ sums to $1$:
>
> $${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}} = \sum_z q(z) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}}\right)\mathclose{} + \sum_z q(z) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{q(z)\right\}\mathclose{}} - {\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}. \tag{8}$$
>
> The first sum is ${\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}}$ by [Lemma 1](#lem-evidence-lower-bound-sum). The second sum is ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, {\mathbb{p}\mathopen{}\left(\cdot \mid x\right)\mathclose{}}\right)\mathclose{}}$ by the definition of the divergence.

> **NOTE:**
>
> **Example 2 (The ELBO and the divergence for a three-valued latent variable)**  
>
> Let $z$ take the values $1, 2, 3$ with [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5, 0.3, 0.2$. A data value $x$ is observed, and its probabilities given $z$ are $0.1, 0.4, 0.8$. The R chunk below finds the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior), then computes the [ELBO](#def-evidence-lower-bound) and the divergence for three choices of $q$, with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).
>
> Show code
>
> ``` downlit
> prior <- c(0.5, 0.3, 0.2)
> likelihood <- c(0.1, 0.4, 0.8)
> joint <- prior * likelihood
> evidence <- sum(joint)
> posterior <- joint / evidence
> log_evidence <- log(evidence)
>
> elbo_and_divergence <- function(q) {
>   log_ratio <- log(joint) - log(q)
>   elbo <- sum(q * log_ratio)
>   log_gap <- log(q) - log(posterior)
>   divergence <- sum(q * log_gap)
>   c(elbo = elbo, divergence = divergence, total = elbo + divergence)
> }
>
> uniform <- rep(1 / 3, 3)
> shifted <- c(0.2, 0.3, 0.5)
> rows <- rbind(
>   uniform = elbo_and_divergence(uniform),
>   shifted = elbo_and_divergence(shifted),
>   posterior = elbo_and_divergence(posterior)
> )
> round(rows, 4)
> #>              elbo divergence   total
> #> uniform   -1.2176     0.1089 -1.1087
> #> shifted   -1.1219     0.0132 -1.1087
> #> posterior -1.1087     0.0000 -1.1087
> ```
>
> The [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) is $0.33$, so its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is $-1.1087$. In every row the ELBO plus the divergence equals this value, as [Theorem 1](#thm-evidence-lower-bound-decomposition) says. The ELBO is largest, and the divergence is $0$, for $q$ equal to the posterior.

> **NOTE:**
>
> *Remark 1* (Variational inference maximizes the ELBO). The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) ${\operatorname{log}\mathopen{}\left\{{\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}$ does not depend on $q$. By [Theorem 1](#thm-evidence-lower-bound-decomposition), choosing $q$ to maximize the [ELBO](#def-evidence-lower-bound) is therefore the same as choosing $q$ to minimize its [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior). The ELBO never exceeds the logarithm of the evidence, because the divergence is at least $0$. Variational inference searches a restricted family of choices for $q$ this way ([Blei et al. 2017](#ref-blei2017variational)).

## 2 The direction of the divergence

> **NOTE:**
>
> **Example 3 (One bell curve for two peaks)**  
>
> Let $z$ take the values $-6, -5.9, \ldots, 6$. Suppose that the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) given the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $x$ has two equal peaks, at $-2$ and $2$, and that every stand-in $q$ is a single bell curve on these values. Each curve has a center and a width that we may choose. [Figure 1](#fig-two-peaked-posterior) shows the best stand-in in each direction of the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence).
>
> Show code
>
> ``` downlit
> z <- seq(from = -6, to = 6, by = 0.1)
> bell <- function(center, width) {
>   heights <- dnorm(z, mean = center, sd = width)
>   heights / sum(heights)
> }
> two_peaks <- (bell(-2, width = 0.7) + bell(2, width = 0.7)) / 2
> divergence <- function(from, to) {
>   log_ratio <- log(from) - log(to)
>   sum(from * log_ratio)
> }
> stand_in <- function(settings) {
>   bell(settings[1], width = exp(settings[2]))
> }
> variational_gap <- function(settings) {
>   divergence(stand_in(settings), two_peaks)
> }
> opposite_gap <- function(settings) {
>   divergence(two_peaks, stand_in(settings))
> }
> start <- c(-1.5, 0)
> variational_fit <- optim(start, fn = variational_gap)
> opposite_fit <- optim(start, fn = opposite_gap)
> narrow <- stand_in(variational_fit$par)
> wide <- stand_in(opposite_fit$par)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = z,
>   y = two_peaks,
>   type = "l",
>   lwd = 6,
>   col = "gray75",
>   ylim = c(0, 0.075),
>   bty = "l",
>   xlab = "Value of z",
>   ylab = "Probability"
> )
> lines(x = z, y = narrow, lwd = 2, col = "#0072B2")
> lines(x = z, y = wide, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   "topright",
>   legend = c("posterior", "variational inference", "opposite direction"),
>   col = c("gray75", "#0072B2", "#D55E00"),
>   lwd = c(6, 2, 2),
>   lty = c(1, 1, 2),
>   bty = "n"
> )
> par(old_par)
> ```
>
> [![Three curves over values from -6 to 6. The gray posterior has two equal peaks, at -2 and 2, and is nearly 0 between them. A solid blue curve lies almost exactly over the left peak and is twice as tall. A dashed orange curve is low and wide, has its center at 0, and is highest where the posterior is nearly 0.](variational-inference_files/figure-html/two-peaked-posterior-1.svg)](variational-inference_files/figure-html/two-peaked-posterior-1.svg "Figure 1: A two-peaked posterior and the bell curve that is closest to it in each direction.")
>
> Figure 1: A two-peaked [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) and the bell curve that is closest to it in each direction.
>
> Variational inference minimizes ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, {\mathbb{p}\mathopen{}\left(\cdot \mid x\right)\mathclose{}}\right)\mathclose{}}$, which is the [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $\ln \frac{q(z)}{{\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}}$ over values $z$ drawn from $q$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is large for a stand-in that puts [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) where the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) has almost none. So the best $q$ in this direction sits on one peak and ignores the other. It is the solid curve in [Figure 1](#fig-two-peaked-posterior). Its divergence is about $0.69$ [nats](entropy.llms.md#def-nat).
>
> The opposite direction, ${{D_{\mathrm{KL}}}\mathopen{}\left({\mathbb{p}\mathopen{}\left(\cdot \mid x\right)\mathclose{}} \,\Vert\, q\right)\mathclose{}}$, is the average of $\ln \frac{{\mathbb{p}\mathopen{}\left(z \mid x\right)\mathclose{}}}{q(z)}$ over values $z$ drawn from the posterior. This divergence is large for a stand-in that misses a peak. So the best $q$ in the opposite direction, the dashed curve, is wide enough to cover both peaks.
>
> The peak that variational inference finds depends on where the search starts. The search in the chunk starts with a center of $-1.5$ and finds the left-hand peak. The [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) is the same on both sides of $0$, so a start at $1.5$ finds the right-hand peak.

## 3 A stand-in with independent parts

> **NOTE:**
>
> **Definition 2 (Mean-field family)**  
>
> Let $z = (z_1, \ldots, z_m)$ be a list of unobserved [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv). The **mean-field family** is the set of all [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $q$ for $z$ that treat its parts as [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt):
>
> $$q(z) = \prod_{j=1}^{m} q_j(z_j). \tag{9}$$
>
> Here each $q_j$ is a probability mass function for $z_j$ alone ([Blei et al. 2017](#ref-blei2017variational)).

> **NOTE:**
>
> **Example 4 (Two parts that usually agree)**  
>
> Let $z_1$ and $z_2$ be binary, with the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) in [Table 1](#tbl-two-binary-parts).
>
> |           | $z_2 = 0$ | $z_2 = 1$ |
> |-----------|-----------|-----------|
> | $z_1 = 0$ | $0.45$    | $0.05$    |
> | $z_1 = 1$ | $0.05$    | $0.45$    |
>
> Table 1: The [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the four [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair).
>
> A member of the [mean-field family](#def-mean-field-family) is set by the two numbers $q_1(1)$ and $q_2(1)$. No choice gives the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) itself. Under the posterior, each part is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, so a stand-in equal to the posterior would need $q_1(1) = q_2(1) = 1/2$. The parts of that stand-in agree with probability $1/2$, but the parts under the posterior agree with probability $0.9$.

> **NOTE:**
>
> **Theorem 2 (The best factor is proportional to an exponential of an average)**  
>
> Let each part of $z$ take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ be positive for every $z$. Fix every factor of a member of the [mean-field family](#def-mean-field-family) except $q_j$. Then the [ELBO](#def-evidence-lower-bound) is largest for exactly one $q_j$, which is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of an average:
>
> $$q_j(z_j) \propto {\operatorname{exp}\mathopen{}\left\{{\mathbb{E}_{-j}\mathopen{}\left[\ln {\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right]\mathclose{}}\right\}\mathclose{}}. \tag{10}$$
>
> The average ${\mathbb{E}_{-j}\mathopen{}\left[\cdot\right]\mathclose{}}$ is over the other parts of $z$, drawn from their fixed factors.

> **NOTE:**
>
> *Proof*. Let $g(z_j) = {\mathbb{E}_{-j}\mathopen{}\left[\ln {\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right]\mathclose{}}$. Every ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ is positive, so $g(z_j)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).
>
> The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $q(z)$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the logarithms of its factors. Only the factor $q_j$ is free, so minus the sum of the [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the other logarithms is a [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $a$. The parts of $z$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) under $q$, so the average of $\ln {\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ can be taken first over the other parts and then over $z_j$:
>
> $${\mathbb{E}_{q}\mathopen{}\left[\ln {\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{E}_{q_j}\mathopen{}\left[g(z_j)\right]\mathclose{}}. \tag{11}$$
>
> Together,
>
> $${\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}} = {\mathbb{E}_{q_j}\mathopen{}\left[g(z_j)\right]\mathclose{}} - {\mathbb{E}_{q_j}\mathopen{}\left[\ln q_j(z_j)\right]\mathclose{}} + a. \tag{12}$$
>
> Add up ${\operatorname{exp}\mathopen{}\left\{g(z_j)\right\}\mathclose{}}$ for the [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of $z_j$, call the result $c$, and let $r(z_j) = {\operatorname{exp}\mathopen{}\left\{g(z_j)\right\}\mathclose{}} / c$. These numbers are positive and sum to $1$, so $r$ is a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). Take logarithms of $r(z_j) = {\operatorname{exp}\mathopen{}\left\{g(z_j)\right\}\mathclose{}} / c$, and solve for $g(z_j)$:
>
> $$g(z_j) = \ln r(z_j) + \ln c. \tag{13}$$
>
> Substitute this value of $g(z_j)$ into the [ELBO](#def-evidence-lower-bound):
>
> $$\begin{aligned}
> {\operatorname{ELBO}\mathopen{}\left(q\right)\mathclose{}}
> &= {\mathbb{E}_{q_j}\mathopen{}\left[\ln r(z_j)\right]\mathclose{}} + \ln c - {\mathbb{E}_{q_j}\mathopen{}\left[\ln q_j(z_j)\right]\mathclose{}} + a && \text{(substitute)} \\
> &= -{\mathbb{E}_{q_j}\mathopen{}\left[\ln \frac{q_j(z_j)}{r(z_j)}\right]\mathclose{}} + \ln c + a && \text{(combine the logarithms)} \\
> &= -{{D_{\mathrm{KL}}}\mathopen{}\left(q_j \,\Vert\, r\right)\mathclose{}} + \ln c + a. && \text{(definition of the divergence)}
> \end{aligned}
> \tag{14}$$
>
> The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is never negative, and it is $0$ only when the two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are equal. So the ELBO is largest when $q_j$ is $r$, and for no other $q_j$.

> **NOTE:**
>
> *Remark 2* (Updating one factor at a time). [Theorem 2](#thm-mean-field-update) gives a way to fit the [mean-field family](#def-mean-field-family). Start with any factors. Replace the first by its best value given the others. Then replace each of the other factors in turn in the same way, and repeat. No step makes the [ELBO](#def-evidence-lower-bound) smaller. This method is called coordinate ascent variational inference ([Blei et al. 2017](#ref-blei2017variational)).

> **NOTE:**
>
> **Example 5 (The best stand-in favors one value)**  
>
> Take the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of [Example 4](#exm-mean-field-family). By [Theorem 2](#thm-mean-field-update), the best $q_1$ for a fixed $q_2$ has this [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of its two [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\begin{aligned}
> \ln \frac{q_1(1)}{q_1(0)}
> &= {\mathopen{}\left(1 - q_2(1)\right)\mathclose{}} \ln \frac{0.05}{0.45} + q_2(1) \ln \frac{0.45}{0.05} \\
> &= \mathopen{}\left(2 \, q_2(1) - 1\right)\mathclose{} \ln 9.
> \end{aligned}
> \tag{15}$$
>
> The rule for $q_2$ is the same with the parts exchanged. [Figure 2](#fig-mean-field-update) follows $q_1(1)$ from five starting values.
>
> Show code
>
> ``` downlit
> best_factor <- function(other) {
>   log_ratio <- (2 * other - 1) * log(9)
>   plogis(log_ratio)
> }
> one_round <- function(first, round_number) {
>   second <- best_factor(first)
>   best_factor(second)
> }
> follow <- function(start) {
>   Reduce(one_round, x = 1:20, init = start, accumulate = TRUE)
> }
> starts <- c(0.05, 0.45, 0.5, 0.55, 0.95)
> paths <- vapply(starts, follow, numeric(21))
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> matplot(
>   x = 0:20,
>   y = paths,
>   type = "o",
>   pch = 19,
>   lty = 1,
>   lwd = 2,
>   col = c("#0072B2", "#0072B2", "gray50", "#D55E00", "#D55E00"),
>   ylim = c(0, 1),
>   bty = "l",
>   xlab = "Rounds of updates",
>   ylab = "Stand-in's probability that part 1 is 1"
> )
> abline(h = c(0.25, 0.75), lty = 3)
> par(old_par)
> ```
>
> [![Five lines showing the stand-in's probability that part 1 is 1, against the number of rounds from 0 to 20. The lines that start at 0.55 and 0.95 both approach 0.75. The lines that start at 0.45 and 0.05 both approach 0.25. The line that starts at 0.5 stays at 0.5.](variational-inference_files/figure-html/mean-field-update-1.svg)](variational-inference_files/figure-html/mean-field-update-1.svg "Figure 2: The probability q_1(1) after each round of updates, from five starting values.")
>
> Figure 2: The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q_1(1)$ after each round of updates, from five starting values.
>
> A start above $1/2$ leads to $3/4$, and a start below $1/2$ leads to $1/4$. At $q_2(1) = 3/4$ the rule gives $q_1(1) / q_1(0) = {\operatorname{exp}\mathopen{}\left\{\tfrac{1}{2} \ln 9\right\}\mathclose{}} = 3$, so $q_1(1) = 3/4$ again. The [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) gives each part [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ of being $1$. The stand-in favors one value because its [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) parts agree more often that way.

## 4 Exercises

> **NOTE:**
>
> **Exercise 1 (The gap below the log evidence)** An unobserved variable $z$ takes two values, and the [joint probabilities](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ at the observed $x$ are $0.3$ and $0.1$. Let $q$ give each value of $z$ [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$.
>
> How far below the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) is the [ELBO](#def-evidence-lower-bound) of $q$, in [nats](entropy.llms.md#def-nat)?

> **NOTE:**
>
> *Solution 1*. The gap is about $0.144$ [nats](entropy.llms.md#def-nat). By [Theorem 1](#thm-evidence-lower-bound-decomposition) the gap is the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior). The [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) is $0.3 + 0.1 = 0.4$, so the posterior [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are $0.3 / 0.4 = 0.75$ and $0.1 / 0.4 = 0.25$, and
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, {\mathbb{p}\mathopen{}\left(\cdot \mid x\right)\mathclose{}}\right)\mathclose{}}
> &= \tfrac{1}{2} \ln \frac{0.5}{0.75} + \tfrac{1}{2} \ln \frac{0.5}{0.25} \\
> &\approx -0.203 + 0.347 \\
> &= 0.144.
> \end{aligned}
> \tag{16}$$
>
> The two sides computed on their own agree: the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the evidence is $\ln 0.4 \approx -0.916$, and the [ELBO](#def-evidence-lower-bound) is $\tfrac{1}{2} \ln \frac{0.3}{0.5} + \tfrac{1}{2} \ln \frac{0.1}{0.5} \approx -1.060$.

> **NOTE:**
>
> **Exercise 2 (One update)**  
>
> Binary parts $z_1$ and $z_2$ have a [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of $0.4$ when both are $0$, $0.4$ when both are $1$, and $0.1$ for each of the other two [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair). The fixed factor $q_2$ puts all its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) on $z_2 = 1$.
>
> Find $q_1(1)$ after one update.

> **NOTE:**
>
> *Solution 2*.
>
> After one update, $q_1(1)$ is $0.8$. The average in [Theorem 2](#thm-mean-field-update) has only the term with $z_2 = 1$. The [joint probability](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) ${\mathbb{p}\mathopen{}\left(x, z\right)\mathclose{}}$ is the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) times a [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant), so
>
> $$q_1(0) \propto {\operatorname{exp}\mathopen{}\left\{\ln 0.1\right\}\mathclose{}} = 0.1, \qquad q_1(1) \propto {\operatorname{exp}\mathopen{}\left\{\ln 0.4\right\}\mathclose{}} = 0.4. \tag{17}$$
>
> Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $0.5$. Divided by it, they become $0.2$ and $0.8$. These two numbers are the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $z_1$ given $z_2 = 1$.

> **NOTE:**
>
> **Exercise 3 (Two fair coins as a stand-in)**  
>
> Take the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of [Exercise 2](#exr-first-mean-field-update), and let $q$ make $z_1$ and $z_2$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), each equal to $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$.
>
> How far below the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [evidence](https://morrison-lab.github.io/sds/bayesian-inference.html#def-marginal-likelihood) is the [ELBO](#def-evidence-lower-bound) of $q$, in [nats](entropy.llms.md#def-nat)?

> **NOTE:**
>
> *Solution 3*.
>
> The gap is about $0.223$ [nats](entropy.llms.md#def-nat). By [Theorem 1](#thm-evidence-lower-bound-decomposition) the gap is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior). The stand-in gives each of the four [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.25$. The posterior gives $0.4$ to two of the pairs and $0.1$ to the other two. So the divergence is
>
> $$\begin{aligned}
> 2 \times 0.25 \ln \frac{0.25}{0.4} + 2 \times 0.25 \ln \frac{0.25}{0.1}
> &\approx -0.235 + 0.458 \\
> &= 0.223.
> \end{aligned}
> \tag{18}$$

## Further reading

> **NOTE:**
>
> - MacKay ([2003, secs. 33.1–33.5](#ref-mackay2003information)): variational methods in physics and in Bayesian inference.
> - Blei et al. ([2017](#ref-blei2017variational)): a review of variational inference for statisticians.

## References

Blei, David M., Alp Kucukelbir, and Jon D. McAuliffe. 2017. “Variational Inference: A Review for Statisticians.” *Journal of the American Statistical Association* 112 (518): 859–77. <https://doi.org/10.1080/01621459.2017.1285773>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
