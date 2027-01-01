# Lower bounds from f-divergences

Code

Published

Last modified: 2027-01-01 01:34:11 (PST)

An [f-divergence](f-divergences.llms.md#def-f-divergence) compares two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) by the [ratios](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). This page compares them by the [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of one function of the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) instead. Every such function gives a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the f-divergence, and for a [generator](f-divergences.llms.md#def-divergence-generator) with a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative), the best function gives the f-divergence itself. For the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence), this idea leads to a lower bound on the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of an [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased).

# 1 Convex conjugates

> **NOTE:**
>
> **Definition 1 (Convex conjugate of a divergence generator)**  
>
> Let $f$ be a [divergence generator](f-divergences.llms.md#def-divergence-generator). Its **convex conjugate** ${f^{*}}$ gives to each number $s$ the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of a difference over all positive numbers $t$:
>
> $${{f^{*}}\mathopen{}\left(s\right)\mathclose{}} \stackrel{\text{def}}{=}\sup_{t > 0} \mathopen{}\left(s t - {f\mathopen{}\left(t\right)\mathclose{}}\right)\mathclose{}.
> \tag{1}$$
>
> Its value is infinite when these differences have no [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).

> **NOTE:**
>
> **Example 1 (The conjugate of the Kullback–Leibler generator)**  
>
> Let ${f\mathopen{}\left(t\right)\mathclose{}} = t \ln t$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $s t - t \ln t$ with respect to $t$ is $s - \ln t - 1$. This derivative is positive for $t < \text{e}^{s - 1}$ and negative for $t > \text{e}^{s - 1}$. So the largest value is at $t = \text{e}^{s - 1}$:
>
> $$\begin{aligned}
> {{f^{*}}\mathopen{}\left(s\right)\mathclose{}}
> &= s \, \text{e}^{s - 1} - \text{e}^{s - 1} (s - 1) && \text{(put in } t = \text{e}^{s - 1} \text{)} \\
> &= \text{e}^{s - 1}. && \text{(subtract)}
> \end{aligned}
> \tag{2}$$
>
> [Figure 1](#fig-divergence-generator-conjugate) shows this value for $s = 1.5$ as a vertical gap.
>
> Show code
>
> ``` downlit
> # the widest gap between the line s * t and the curve t * log(t)
> slope <- 1.5
> ratio <- seq(0.001, 3.5, by = 0.001)
> widest <- exp(slope - 1)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = ratio,
>   y = ratio * log(ratio),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(-0.5, 5.5),
>   xlab = "t",
>   ylab = "Value"
> )
> lines(x = ratio, y = slope * ratio, lwd = 2, lty = 2, col = "#D55E00")
> segments(
>   x0 = widest,
>   y0 = widest * log(widest),
>   y1 = slope * widest,
>   lwd = 2,
>   lty = 3
> )
> text(
>   x = widest,
>   y = mean(c(widest * log(widest), slope * widest)),
>   labels = format(round(exp(slope - 1), 2), nsmall = 2),
>   pos = 4
> )
> legend(
>   x = "topleft",
>   bty = "n",
>   lwd = 2,
>   lty = c(2, 1, 3),
>   col = c("#D55E00", "#0072B2", "black"),
>   legend = c("line 1.5 t", "curve t ln t", "widest gap")
> )
> par(old_par)
> ```
>
> [![A dashed straight line through the origin with slope 1.5, and the curve t ln t below it, for t from 0 to 3.5. A dotted vertical segment at t about 1.65 joins the curve to the line where the gap is widest, and its label is 1.65.](divergence-lower-bounds_files/figure-html/divergence-generator-conjugate-1.svg)](divergence-lower-bounds_files/figure-html/divergence-generator-conjugate-1.svg "Figure 1: The line 1.5 \, t and the curve t \ln t, for positive numbers t. The widest vertical gap between them is the convex conjugate of t \ln t at 1.5.")
>
> Figure 1: The line $1.5 \, t$ and the curve $t \ln t$, for positive numbers $t$. The widest vertical gap between them is the [convex conjugate](#def-divergence-generator-conjugate) of $t \ln t$ at $1.5$.

> **NOTE:**
>
> **Lemma 1 (A divergence generator is never below its tangent lines)**  
>
> Let $f$ be a [divergence generator](f-divergences.llms.md#def-divergence-generator) with a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $f'(r)$ at the positive number $r$. For every positive number $t$, the [generator](f-divergences.llms.md#def-divergence-generator) at $t$ is at least the height of its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $r$:
>
> $${f\mathopen{}\left(t\right)\mathclose{}} \ge {f\mathopen{}\left(r\right)\mathclose{}} + f'(r) {\mathopen{}\left(t - r\right)\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. If $t = r$, the two sides are equal. Otherwise, let $\lambda$ be a number in $\mathopen{}\left(0, 1\right)\mathclose{}$. The [generator](f-divergences.llms.md#def-divergence-generator) is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), so
>
> $$\begin{aligned}
> {f\mathopen{}\left(r + \lambda {\mathopen{}\left(t - r\right)\mathclose{}}\right)\mathclose{}}
> &= {f\mathopen{}\left(\lambda t + (1 - \lambda) r\right)\mathclose{}} && \text{(collect the terms)} \\
> &\le \lambda {f\mathopen{}\left(t\right)\mathclose{}} + (1 - \lambda) {f\mathopen{}\left(r\right)\mathclose{}}. && \text{(} f\text{ is convex)}
> \end{aligned}
> \tag{4}$$
>
> Subtract ${f\mathopen{}\left(r\right)\mathclose{}}$ and divide by $\lambda$:
>
> $$\frac{{f\mathopen{}\left(r + \lambda {\mathopen{}\left(t - r\right)\mathclose{}}\right)\mathclose{}} - {f\mathopen{}\left(r\right)\mathclose{}}}{\lambda} \le {f\mathopen{}\left(t\right)\mathclose{}} - {f\mathopen{}\left(r\right)\mathclose{}}.
> \tag{5}$$
>
> As $\lambda$ tends to zero, the left side tends to $f'(r) {\mathopen{}\left(t - r\right)\mathclose{}}$, which gives [Equation 3](#eq-generator-above-tangent).

> **NOTE:**
>
> **Example 2 (A tangent line of the chi-squared generator)**  
>
> Let ${f\mathopen{}\left(t\right)\mathclose{}} = {\mathopen{}\left(t - 1\right)\mathclose{}}^{2}$ and $r = 2$. Then ${f\mathopen{}\left(2\right)\mathclose{}} = 1$ and $f'(2) = 2$. The [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $2$ is $1 + 2 {\mathopen{}\left(t - 2\right)\mathclose{}} = 2 t - 3$. The [generator](f-divergences.llms.md#def-divergence-generator) minus this line is ${\mathopen{}\left(t - 1\right)\mathclose{}}^{2} - \mathopen{}\left(2 t - 3\right)\mathclose{} = {\mathopen{}\left(t - 2\right)\mathclose{}}^{2}$, which is never negative. [Figure 2](#fig-generator-above-tangent) shows both.
>
> Show code
>
> ``` downlit
> # the squared difference and its tangent line at 2
> ratio <- seq(0, 3, by = 0.01)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = ratio,
>   y = (ratio - 1)^2,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(-3, 4),
>   xlab = "t",
>   ylab = "Value"
> )
> lines(x = ratio, y = 2 * ratio - 3, lwd = 2, lty = 2, col = "#D55E00")
> points(x = 2, y = 1, pch = 19)
> legend(
>   x = "bottomright",
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("generator", "tangent line at 2")
> )
> par(old_par)
> ```
>
> [![A parabola with its lowest point at 0 when t is 1, for t from 0 to 3. A dashed straight line with slope 2 touches it at the point where t is 2 and the height is 1, and is below it everywhere else.](divergence-lower-bounds_files/figure-html/generator-above-tangent-1.svg)](divergence-lower-bounds_files/figure-html/generator-above-tangent-1.svg "Figure 2: The divergence generator {\mathopen{}\left(t - 1\right)\mathclose{}}^{2} and its tangent line at 2. The line touches the curve at one point and is below it everywhere else.")
>
> Figure 2: The [divergence generator](f-divergences.llms.md#def-divergence-generator) ${\mathopen{}\left(t - 1\right)\mathclose{}}^{2}$ and its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $2$. The line touches the curve at one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) and is below it everywhere else.

# 2 Variational form

> **NOTE:**
>
> **Theorem 1 (Every function of the outcome with finite conjugate values gives a lower bound on an f-divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $f$ be a [divergence generator](f-divergences.llms.md#def-divergence-generator). Let $g$ be a function that gives a number to each outcome, where every ${{f^{*}}\mathopen{}\left(g(k)\right)\mathclose{}}$ is finite. The mean of $g$ under $p$, minus the mean of its [conjugate](#def-divergence-generator-conjugate) values under $q$, is at most the [f-divergence](f-divergences.llms.md#def-f-divergence) of $q$ from $p$:
>
> $$\sum_{k=1}^{K} p_k g(k) - \sum_{k=1}^{K} q_k {{f^{*}}\mathopen{}\left(g(k)\right)\mathclose{}} \le {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{6}$$
>
> Suppose also that $f$ has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at every positive number. Then the two sides are equal for the function $g(k) = f'\mathopen{}\left(p_k / q_k\right)\mathclose{}$.

> **NOTE:**
>
> *Proof*. The [conjugate](#def-divergence-generator-conjugate) at $g(k)$ is at least the difference in [Equation 1](#eq-divergence-generator-conjugate) for $t = p_k / q_k$:
>
> $${{f^{*}}\mathopen{}\left(g(k)\right)\mathclose{}} \ge g(k) \frac{p_k}{q_k} - {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}.
> \tag{7}$$
>
> Multiply by $q_k$ and add over the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome):
>
> $$\begin{aligned}
> \sum_{k=1}^{K} q_k {{f^{*}}\mathopen{}\left(g(k)\right)\mathclose{}}
> &\ge \sum_{k=1}^{K} p_k g(k) - \sum_{k=1}^{K} q_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(cancel } q_k \text{ in the first sum)} \\
> &= \sum_{k=1}^{K} p_k g(k) - {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. && \text{(definition of the f-divergence)}
> \end{aligned}
> \tag{8}$$
>
> Moving the [f-divergence](f-divergences.llms.md#def-f-divergence) to the left side and the conjugate values to the right side gives [Equation 6](#eq-f-divergence-variational).
>
> For the second part, let $r = p_k / q_k$ and $g(k) = f'(r)$. By [Lemma 1](#lem-generator-above-tangent), for every positive number $t$,
>
> $$f'(r) \, t - {f\mathopen{}\left(t\right)\mathclose{}} \le f'(r) \, r - {f\mathopen{}\left(r\right)\mathclose{}}.
> \tag{9}$$
>
> So the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) in [Equation 1](#eq-divergence-generator-conjugate) for $s = f'(r)$ is the value at $t = r$. Then the two sides of [Equation 7](#eq-f-divergence-variational-outcome) are equal for every outcome.

> **NOTE:**
>
> **Example 3 (Lower bounds on the divergence between two coins)**  
>
> Let $p = (0.5, 0.5)$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = (0.9, 0.1)$ be the mass function of a coin that usually lands heads. Let ${f\mathopen{}\left(t\right)\mathclose{}} = t \ln t$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $f'(t) = 1 + \ln t$, and its [conjugate](#def-divergence-generator-conjugate) is ${{f^{*}}\mathopen{}\left(s\right)\mathclose{}} = \text{e}^{s - 1}$ by [Example 1](#exm-divergence-generator-conjugate). For a number $c$, try the function $g(k) = 1 + c {\ln\mathopen{}\left(p_k / q_k\right)\mathclose{}}$. [Figure 3](#fig-f-divergence-variational) shows the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Equation 6](#eq-f-divergence-variational) for each $c$. It is never above the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). The two are equal at $c = 1$, where $g(k) = f'\mathopen{}\left(p_k / q_k\right)\mathclose{}$.
>
> Show code
>
> ``` downlit
> # lower bound from the function 1 + c * log(p / q), for each c
> fair <- c(0.5, 0.5)
> biased <- c(0.9, 0.1)
> log_ratio <- log(fair / biased)
> multipliers <- seq(0, 1.6, by = 0.01)
> lower_bounds <- vapply(
>   X = multipliers,
>   FUN = function(c) {
>     g <- 1 + c * log_ratio
>     sum(fair * g) - sum(biased * exp(g - 1))
>   },
>   FUN.VALUE = numeric(1)
> )
> kl_nats <- sum(fair * log_ratio)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> plot(
>   x = multipliers,
>   y = lower_bounds,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 0.6),
>   xlab = "Multiplier c",
>   ylab = "Nats"
> )
> abline(h = kl_nats, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.17),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("lower bound", "Kullback-Leibler divergence")
> )
> par(old_par)
> ```
>
> [![One curve that rises from 0 at c equal to 0, touches a dashed horizontal line at about 0.51 when c is 1, and falls to about 0.15 at c equal to 1.6.](divergence-lower-bounds_files/figure-html/f-divergence-variational-1.svg)](divergence-lower-bounds_files/figure-html/f-divergence-variational-1.svg "Figure 3: Lower bounds on the Kullback–Leibler divergence {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} between a fair coin p and a coin q that shows heads with probability 0.9. Each multiplier c gives the bound from the function 1 + c {\ln\mathopen{}\left(p_k / q_k\right)\mathclose{}} of the outcome k.")
>
> Figure 3: [Lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ between a fair coin $p$ and a coin $q$ that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. Each multiplier $c$ gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) from the function $1 + c {\ln\mathopen{}\left(p_k / q_k\right)\mathclose{}}$ of the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $k$.

> **NOTE:**
>
> *Remark 1* (Estimating a divergence from samples).
>
> The left side of [Equation 6](#eq-f-divergence-variational) is a mean under $p$ minus a mean under $q$. [Samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) from the two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) can [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) both [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation), even with $p$ and $q$ unknown. So people choose a set of [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$, and look for the function with the largest [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). With many functions and few samples, this largest estimate can be too high, because the search also picks up chance differences between the samples.

> **NOTE:**
>
> **Proposition 1 (For the Kullback–Leibler divergence, the lower bound with the logarithm of a mean is at least the lower bound from the convex conjugate)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $g$ be a function that gives a number to each outcome. [Another lower bound](pac-bayes-bounds.llms.md#thm-change-of-distribution) on ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ subtracts the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a mean from the mean of $g$ under $p$. It is at least the lower bound in [Equation 6](#eq-f-divergence-variational) for the [generator](f-divergences.llms.md#def-divergence-generator) ${f\mathopen{}\left(t\right)\mathclose{}} = t \ln t$:
>
> $$\sum_{k=1}^{K} p_k g(k) - {\ln\mathopen{}\left(\sum_{k=1}^{K} q_k \text{e}^{g(k)}\right)\mathclose{}}
> \ge \sum_{k=1}^{K} p_k g(k) - \sum_{k=1}^{K} q_k \text{e}^{g(k) - 1}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. The function $- \ln t$ is a [divergence generator](f-divergences.llms.md#def-divergence-generator), and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\text{e}$ is $- 1 / \text{e}$. By [Lemma 1](#lem-generator-above-tangent) with $r = \text{e}$, for every positive number $t$,
>
> $$\begin{aligned}
> - \ln t
> &\ge - {\ln\mathopen{}\left(\text{e}\right)\mathclose{}} - \frac{1}{\text{e}} {\mathopen{}\left(t - \text{e}\right)\mathclose{}} && \text{(tangent line at } \text{e}\text{)} \\
> &= - \frac{t}{\text{e}}. && \text{(cancel)}
> \end{aligned}
> \tag{11}$$
>
> Put $t = \sum_{k=1}^{K} q_k \text{e}^{g(k)}$ in this [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$- {\ln\mathopen{}\left(\sum_{k=1}^{K} q_k \text{e}^{g(k)}\right)\mathclose{}} \ge - \sum_{k=1}^{K} q_k \text{e}^{g(k) - 1}.
> \tag{12}$$
>
> Adding the mean of $g$ under $p$ to both sides gives [Equation 10](#eq-log-mean-bound).

> **NOTE:**
>
> **Example 4 (Two lower bounds from the same function)**  
>
> Let $p$ be the fair coin and $q$ the biased coin in [Example 3](#exm-f-divergence-variational), and let $g$ be $0$ for heads and $1$ for tails. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) with the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a mean is about $0.341$ [nats](entropy.llms.md#def-nat). The other lower bound, from the same function, is about $0.069$ nats. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is about $0.511$ nats, which is larger than both.

# 3 Means and variances

> **NOTE:**
>
> **Theorem 2 (The squared difference of two means is at most the chi-squared divergence times a variance)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $g$ be a function that gives a number to each outcome. Let $m_p$ and $m_q$ be the [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g$ under $p$ and under $q$, and let $v_q$ be the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $g$ under $q$. The [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference of the two means is at most the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) times this variance:
>
> $${\mathopen{}\left(m_p - m_q\right)\mathclose{}}^2 \le {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \, v_q.
> \tag{13}$$
>
> The two sides are equal for the function $g(k) = p_k / q_k$.

> **NOTE:**
>
> *Proof*. For any two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), the differences $p_k - q_k$ add to zero. So we can subtract the constant $m_q$ from $g$:
>
> $$\begin{aligned}
> m_p - m_q
> &= \sum_{k=1}^{K} {\mathopen{}\left(p_k - q_k\right)\mathclose{}} g(k) && \text{(definitions of the means)} \\
> &= \sum_{k=1}^{K} {\mathopen{}\left(p_k - q_k\right)\mathclose{}} {\mathopen{}\left(g(k) - m_q\right)\mathclose{}} && \text{(the differences add to zero)} \\
> &= \sum_{k=1}^{K} \frac{p_k - q_k}{\sqrt{q_k}} \cdot\sqrt{q_k} {\mathopen{}\left(g(k) - m_q\right)\mathclose{}}. && \text{(multiply and divide by } \sqrt{q_k} \text{)}
> \end{aligned}
> \tag{14}$$
>
> By the [Cauchy–Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz), the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of this sum is at most the product of two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square). The first sum of squares is the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence), and the second is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance):
>
> $$\begin{aligned}
> \sum_{k=1}^{K} \frac{{\mathopen{}\left(p_k - q_k\right)\mathclose{}}^2}{q_k} &= {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}, \\
> \sum_{k=1}^{K} q_k {\mathopen{}\left(g(k) - m_q\right)\mathclose{}}^2 &= v_q.
> \end{aligned}
> \tag{15}$$
>
> Now let $g(k) = p_k / q_k$, which has mean $1$ under $q$. Then
>
> $$\sqrt{q_k} {\mathopen{}\left(g(k) - m_q\right)\mathclose{}} = \sqrt{q_k} \mathopen{}\left(\frac{p_k}{q_k} - 1\right)\mathclose{} = \frac{p_k - q_k}{\sqrt{q_k}}.
> \tag{16}$$
>
> The two factors in the last line of [Equation 14](#eq-chi-squared-mean-difference-proof) are then equal, so the square of the sum is equal to the product of the two sums of squares.

> **NOTE:**
>
> **Example 5 (The mean number of heads in one flip)**  
>
> Let $p = (0.5, 0.5)$ and $q = (0.9, 0.1)$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of two coins, and let $g$ be $1$ for heads and $0$ for tails. The [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g$ are $0.5$ and $0.9$, so the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference is $0.16$. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $g$ under $q$ is $0.9 \cdot 0.1 = 0.09$. The [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) is
>
> $$\begin{aligned}
> {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \frac{{\mathopen{}\left(-0.4\right)\mathclose{}}^{2}}{0.9} + \frac{0.4^2}{0.1} && \text{(definition)} \\
> &= \frac{16}{9}. && \text{(add)}
> \end{aligned}
> \tag{17}$$
>
> The right side of [Equation 13](#eq-chi-squared-mean-difference) is $\frac{16}{9} \cdot 0.09 = 0.16$, which is equal to the left side. For two different coins, the two sides are equal for every function $g$. Every function of two [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is a constant plus a multiple of $p_k / q_k$. Adding a constant changes neither side, and [multiplying](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult) $g$ by a number multiplies both sides by its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square).

> **NOTE:**
>
> **Corollary 1 (Hammersley–Chapman–Robbins bound: the variance of an unbiased estimator is at least a squared difference divided by a chi-squared divergence)**  
>
> For each value of a parameter $\theta$, let $p_{\theta}$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that gives every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $\hat{\theta}$ be an [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) of $\theta$, and let $v$ be its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) under $p_{\theta}$. Let $\theta_1$ be another value of the parameter with a different mass function $p_{\theta_1} \ne p_{\theta}$. The variance is at least the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference of the two values divided by the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence):
>
> $$v \ge \frac{{\mathopen{}\left(\theta_1 - \theta\right)\mathclose{}}^2}{{{D_{\chi^{2}}}\mathopen{}\left(p_{\theta_1} \,\Vert\, p_{\theta}\right)\mathclose{}}}.
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Let $g(k)$ be the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) from [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $k$. The [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased), so the [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $g$ under $p_{\theta_1}$ and $p_{\theta}$ are $\theta_1$ and $\theta$. By [Theorem 2](#thm-chi-squared-mean-difference),
>
> $${\mathopen{}\left(\theta_1 - \theta\right)\mathclose{}}^2 \le {{D_{\chi^{2}}}\mathopen{}\left(p_{\theta_1} \,\Vert\, p_{\theta}\right)\mathclose{}} \, v.
> \tag{19}$$
>
> The two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are different, so the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) is positive. Dividing by it gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

> **NOTE:**
>
> **Example 6 (The bound for ten flips of a fair coin)**  
>
> Let the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) be the number of heads in ten [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) flips of a coin, let $\theta$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, and take a fair coin, with $\theta= 0.5$. [Figure 4](#fig-chapman-robbins) shows the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Equation 18](#eq-chapman-robbins) for each other value $\theta_1$. Every [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) on the curve is a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of an [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased). The largest bounds come from values $\theta_1$ close to $0.5$. They approach $0.025$, which is the variance of the [sample proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of heads. The variance of an unbiased estimator is at least every one of these bounds, so it is at least the number that they approach.
>
> Show code
>
> ``` downlit
> # squared difference over the chi-squared divergence, for ten flips
> heads <- 0:10
> fair_count <- dbinom(heads, size = 10, prob = 0.5)
> other_values <- seq(0.02, 0.98, by = 0.01)
> other_values <- other_values[abs(other_values - 0.5) > 1e-6]
> variance_bounds <- vapply(
>   X = other_values,
>   FUN = function(other) {
>     other_count <- dbinom(heads, size = 10, prob = other)
>     (other - 0.5)^2 / sum((other_count - fair_count)^2 / fair_count)
>   },
>   FUN.VALUE = numeric(1)
> )
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = other_values,
>   y = variance_bounds,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 0.028),
>   xlab = "Other value of the parameter",
>   ylab = ""
> )
> title(ylab = "Variance", line = 4)
> abline(h = 0.5 * 0.5 / 10, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.17),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("lower bound", "variance of the sample proportion")
> )
> par(old_par)
> ```
>
> [![A symmetric hump-shaped curve against the other value of the parameter, from 0.02 to 0.98. It peaks at 0.025 near 0.5, where it touches a dashed horizontal line, and falls to nearly zero at both ends.](divergence-lower-bounds_files/figure-html/chapman-robbins-1.svg)](divergence-lower-bounds_files/figure-html/chapman-robbins-1.svg "Figure 4: Lower bounds on the variance of an unbiased estimator of the probability of heads, from ten flips of a fair coin. Each other value of the probability gives one bound.")
>
> Figure 4: [Lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of an [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads, from ten flips of a fair coin. Each other value of the probability gives one [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

> **NOTE:**
>
> *Remark 2* (Relation to the Cramér–Rao lower bound).
>
> The [Cramér–Rao lower bound](https://morrison-lab.github.io/sds/estimator-properties.html#thm-cramer-rao) needs [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) with respect to the parameter. [Corollary 1](#cor-chapman-robbins) does not need them, so it also works for a parameter that takes only separate values, such as the number of defective items in a box. For a [smooth family of mass functions](van-trees-inequality.llms.md#def-smooth-family) with positive [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf), the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the right side of [Equation 18](#eq-chapman-robbins) as $\theta_1$ tends to $\theta$ is one over the expected information, which is the Cramér–Rao lower bound. [Exercise 1](#exr-chi-squared-information) asks for the main step.

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Nearby parameter values)**  
>
> Let $p_{\theta}$ be a [smooth family of mass functions](van-trees-inequality.llms.md#def-smooth-family) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let $\theta$ be a parameter value strictly inside this interval. Let ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ be the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). The nearby value $\theta+ \Delta$ gives the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) ${{D_{\chi^{2}}}\mathopen{}\left(p_{\theta+ \Delta} \,\Vert\, p_{\theta}\right)\mathclose{}}$.
>
> Show that this [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence), divided by $\Delta^2$, tends to ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$ as $\Delta$ tends to zero.

> **NOTE:**
>
> *Solution 1*.
>
> Divide each term of the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) by $\Delta^2$:
>
> $$\frac{{{D_{\chi^{2}}}\mathopen{}\left(p_{\theta+ \Delta} \,\Vert\, p_{\theta}\right)\mathclose{}}}{\Delta^2}
> = \sum_{x=1}^{K} \frac{1}{p_{\theta}(x)} {\mathopen{}\left(\frac{p_{\theta+ \Delta}(x) - p_{\theta}(x)}{\Delta}\right)\mathclose{}}^{2}.
> \tag{20}$$
>
> As $\Delta$ tends to zero, each fraction inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) tends to the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $p'_{\theta}(x)$. The sum has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) terms, so it tends to
>
> $$\sum_{x=1}^{K} \frac{p'_{\theta}(x)^2}{p_{\theta}(x)}
> = \sum_{x=1}^{K} p_{\theta}(x) {\mathopen{}\left(\frac{p'_{\theta}(x)}{p_{\theta}(x)}\right)\mathclose{}}^{2}.
> \tag{21}$$
>
> The fraction $p'_{\theta}(x) / p_{\theta}(x)$ is the derivative of ${\ln\mathopen{}\left(p_{\theta}(x)\right)\mathclose{}}$ with respect to $\theta$, which is the [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score). By the [information equality](https://morrison-lab.github.io/sds/intro-MLEs.html#thm-information-equality), the mean of the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) score is the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) ${\mathcal{I}\mathopen{}\left(\theta\right)\mathclose{}}$.

> **NOTE:**
>
> **Exercise 2 (The number of defective items in a box)** A box has ten items, and five of them are defective. An inspector draws one item [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) and sees whether it is defective. The parameter is the number of defective items in the box, which can be any whole number from $0$ to $10$.
>
> Compare five defective items with six in [Equation 18](#eq-chapman-robbins) to give a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of every [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) of this parameter.

> **NOTE:**
>
> *Solution 2*.
>
> Let $p_6$ and $p_5$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for six and for five defective items. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a defective item and of a good one are $(0.6, 0.4)$ with six defective items, and $(0.5, 0.5)$ with five. The [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) is
>
> $$\begin{aligned}
> {{D_{\chi^{2}}}\mathopen{}\left(p_6 \,\Vert\, p_5\right)\mathclose{}}
> &= \frac{{\mathopen{}\left(0.6 - 0.5\right)\mathclose{}}^2}{0.5} + \frac{{\mathopen{}\left(0.4 - 0.5\right)\mathclose{}}^2}{0.5} && \text{(definition)} \\
> &= 0.04. && \text{(add)}
> \end{aligned}
> \tag{22}$$
>
> The two values of the parameter differ by $1$, so the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is at least $1^2 / 0.04 = 25$ when five items are defective.
>
> One [unbiased estimator](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) reaches this [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). It is $10$ if the item is defective and $0$ if it is good. With five defective items, its variance is $10^2 \cdot 0.5 \cdot 0.5 = 25$.

> **NOTE:**
>
> *Remark 3* (Sources). The [Wikipedia article on f-divergences](https://en.wikipedia.org/wiki/F-divergence) ([Wikipedia contributors 2026](#ref-wikipedia_f_divergence)) gives the variational form and its version for the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence). Duchi ([2026](#ref-duchi2026information), [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 6.1.1) proves the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) with the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a mean, which is called the Donsker–Varadhan representation. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Corollary 1](#cor-chapman-robbins) comes from Hammersley ([1950](#ref-hammersley1950estimating)) and Chapman and Robbins ([1951](#ref-chapman1951minimum)).

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 6.1](#ref-duchi2026information)): the variational form of the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Chapman, Douglas G., and Herbert Robbins. 1951. “Minimum Variance Estimation Without Regularity Assumptions.” *The Annals of Mathematical Statistics* 22 (4): 581–86. <https://doi.org/10.1214/aoms/1177729548>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Hammersley, J. M. 1950. “On Estimating Restricted Parameters.” *Journal of the Royal Statistical Society: Series B* 12 (2): 192–240. <https://doi.org/10.1111/j.2517-6161.1950.tb00056.x>.

Wikipedia contributors. 2026. *f-divergence — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/F-divergence>.

Back to top
