# Inequalities between divergences

Code

Published

Last modified: 2026-12-30 15:58:13 (PST)

The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) gives the [least total error of a test](testing-two-distributions.llms.md#thm-least-testing-error), but it is hard to compute for many [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). The [Hellinger distance](f-divergences.llms.md#def-hellinger-distance), the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), and the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) have simple formulas for independent observations. This page compares these four quantities, so that a value of one of them gives a [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on another.

# 1 Hellinger distance and total variation distance

> **NOTE:**
>
> **Definition 1 (Bhattacharyya coefficient)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Their **Bhattacharyya coefficient** is the sum of the [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the products of their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{k=1}^{K} \sqrt{p_k q_k}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The coefficient for two coins)**  
>
> Let $p = (0.5, 0.5)$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = (0.9, 0.1)$ be the mass function of a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. Then
>
> $$\begin{aligned}
> {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \sqrt{0.5 \cdot 0.9} + \sqrt{0.5 \cdot 0.1} && \text{(definition)} \\
> &\approx 0.671 + 0.224 && \text{(take the square roots)} \\
> &\approx 0.894. && \text{(add before rounding)}
> \end{aligned}
> \tag{2}$$
>
> For two equal mass functions, the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) is the sum of the probabilities, which is $1$.

> **NOTE:**
>
> **Lemma 1 (The squared Hellinger distance is one minus the Bhattacharyya coefficient)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Their [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) is one minus their [Bhattacharyya coefficient](#def-bhattacharyya-coefficient):
>
> $${{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 = 1 - {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2
> &= \tfrac{1}{2} \sum_{k=1}^{K} {\mathopen{}\left(\sqrt{p_k} - \sqrt{q_k}\right)\mathclose{}}^{2} && \text{(definition)} \\
> &= \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left(p_k + q_k - 2 \sqrt{p_k q_k}\right)\mathclose{} && \text{(square the difference)} \\
> &= \tfrac{1}{2} \mathopen{}\left(1 + 1 - 2 \, {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{} && \text{(the probabilities add to one)} \\
> &= 1 - {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}. && \text{(multiply)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (The same two coins)**  
>
> For the coins in [Example 1](#exm-bhattacharyya-coefficient), the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) is about $1 - 0.894 = 0.106$, the same value as in [an earlier example](f-divergences.llms.md#exm-hellinger-distance).

> **NOTE:**
>
> **Theorem 1 (The Hellinger distance gives a lower bound and an upper bound on the total variation distance)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Their [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is at least their [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance). It is at most the Hellinger distance times the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of two minus the squared Hellinger distance:
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} &\ge {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} &\le {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}} \sqrt{2 - {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2}.
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is [half the sum of the absolute differences](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Each difference is a product of two factors:
>
> $$\mathopen{}\left|p_k - q_k\right|\mathclose{} = \mathopen{}\left|\sqrt{p_k} - \sqrt{q_k}\right|\mathclose{} \mathopen{}\left(\sqrt{p_k} + \sqrt{q_k}\right)\mathclose{}.
> \tag{6}$$
>
> For the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), the second factor is at least $\mathopen{}\left|\sqrt{p_k} - \sqrt{q_k}\right|\mathclose{}$, because the [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) are not negative. So
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> &\ge \tfrac{1}{2} \sum_{k=1}^{K} {\mathopen{}\left(\sqrt{p_k} - \sqrt{q_k}\right)\mathclose{}}^{2} && \text{(replace the second factor)} \\
> &= {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2. && \text{(definition)}
> \end{aligned}
> \tag{7}$$
>
> For the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound), use the [Cauchy–Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) on the sum of the products:
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2
> &\le \tfrac{1}{2} \sum_{k=1}^{K} {\mathopen{}\left(\sqrt{p_k} - \sqrt{q_k}\right)\mathclose{}}^{2} \cdot\tfrac{1}{2} \sum_{k=1}^{K} {\mathopen{}\left(\sqrt{p_k} + \sqrt{q_k}\right)\mathclose{}}^{2} && \text{(Cauchy--Schwarz inequality)} \\
> &= {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \cdot\tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left(p_k + q_k + 2 \sqrt{p_k q_k}\right)\mathclose{} && \text{(square the sum)} \\
> &= {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \mathopen{}\left(1 + {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{} && \text{(the probabilities add to one)} \\
> &= {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \mathopen{}\left(2 - {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2\right)\mathclose{}. && \text{(squared distance and coefficient)}
> \end{aligned}
> \tag{8}$$
>
> The last step is [Lemma 1](#lem-hellinger-bhattacharyya). Taking square roots gives the upper bound.

> **NOTE:**
>
> **Example 3 (Pairs of coins between the two bounds)**  
>
> [Figure 1](#fig-hellinger-total-variation) shows the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) and the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) for many [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of coins. Every pair is between the two curves from [Theorem 1](#thm-hellinger-total-variation). Some pairs reach the upper curve, such as two coins with heads [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that add to $1$. Two coins reach the curve of the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) only at its two ends: when they are equal, and when one coin always shows heads and the other always shows tails. With three [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), a pair can reach any [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of that curve. For a probability $t$, let $p = (1 - t, t, 0)$ and $q = (1 - t, 0, t)$. Then both the total variation distance and the squared Hellinger distance are $t$.
>
> Show code
>
> ``` downlit
> # both distances for every pair of coins on a grid of heads probabilities
> heads <- seq(0, 1, by = 0.05)
> pairs <- expand.grid(first = heads, second = heads)
> affinity <- sqrt(pairs$first * pairs$second) +
>   sqrt((1 - pairs$first) * (1 - pairs$second))
> hellinger_sq <- 1 - affinity
> variation <- abs(pairs$first - pairs$second)
> grid <- seq(0, 1, by = 0.002)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> plot(
>   x = hellinger_sq,
>   y = variation,
>   pch = 19,
>   cex = 0.5,
>   col = "gray60",
>   xlim = c(0, 1),
>   ylim = c(0, 1),
>   xlab = "Squared Hellinger distance",
>   ylab = "Total variation distance"
> )
> lines(x = grid, y = sqrt(grid * (2 - grid)), lwd = 2, col = "#0072B2")
> lines(x = grid, y = grid, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.14),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("upper bound", "lower bound")
> )
> par(old_par)
> ```
>
> [![A cloud of small gray points between two curves, with the squared Hellinger distance from 0 to 1 on the horizontal axis and the total variation distance from 0 to 1 on the vertical axis. The lower curve is the straight diagonal line. The upper curve rises steeply from 0 and flattens as it reaches 1. The two curves meet at 0 and at 1.](divergence-inequalities_files/figure-html/hellinger-total-variation-1.svg)](divergence-inequalities_files/figure-html/hellinger-total-variation-1.svg "Figure 1: Total variation distance and squared Hellinger distance between two coins. Each gray point is one pair of heads probabilities, and the curves are the lower bound and the upper bound on the total variation distance.")
>
> Figure 1: [Total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) and [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) between two coins. Each gray [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is one [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of heads [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and the curves are the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) and the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the total variation distance.

# 2 Kullback–Leibler divergence and the others

> **NOTE:**
>
> **Lemma 2 (The Kullback–Leibler divergence is at least minus two times the logarithm of the Bhattacharyya coefficient)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat) is at least minus two times the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of their [Bhattacharyya coefficient](#def-bhattacharyya-coefficient):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge - 2 {\ln\mathopen{}\left({\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. The function $- \ln t$ is a [divergence generator](f-divergences.llms.md#def-divergence-generator). Use [Jensen’s inequality](f-divergences.llms.md#lem-jensen-divergence-generator) for it with the [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) $p_k$ and the numbers $\sqrt{q_k / p_k}$:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 2 \sum_{k=1}^{K} p_k \mathopen{}\left(- {\ln\mathopen{}\left(\sqrt{\frac{q_k}{p_k}}\right)\mathclose{}}\right)\mathclose{} && \text{(logarithm of a square root)} \\
> &\ge - 2 {\ln\mathopen{}\left(\sum_{k=1}^{K} p_k \sqrt{\frac{q_k}{p_k}}\right)\mathclose{}} && \text{(Jensen's inequality)} \\
> &= - 2 {\ln\mathopen{}\left({\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{}}. && \text{(} p_k \sqrt{q_k / p_k} = \sqrt{p_k q_k} \text{)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 4 (Two coins)**  
>
> For the coins in [Example 1](#exm-bhattacharyya-coefficient), the right side of [Equation 9](#eq-kl-bhattacharyya) is about $0.223$ [nats](entropy.llms.md#def-nat), from the [coefficient](#def-bhattacharyya-coefficient) before rounding. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is $0.5 {\ln\mathopen{}\left(\frac{0.5}{0.9}\right)\mathclose{}} + 0.5 {\ln\mathopen{}\left(\frac{0.5}{0.1}\right)\mathclose{}} \approx 0.511$ nats, which is larger.

> **NOTE:**
>
> **Corollary 1 (The Kullback–Leibler divergence is at least twice the squared Hellinger distance)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat) is at least twice their [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 2 \, {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. [The logarithm of a positive number](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent) is at most the number minus one. So
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &\ge - 2 {\ln\mathopen{}\left({\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{}} && \text{(lower bound on the divergence)} \\
> &\ge 2 \mathopen{}\left(1 - {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{} && \text{(bound on the logarithm)} \\
> &= 2 \, {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2. && \text{(squared distance and coefficient)}
> \end{aligned}
> \tag{12}$$
>
> The first step is [Lemma 2](#lem-kl-bhattacharyya), and the last is [Lemma 1](#lem-hellinger-bhattacharyya).

> **NOTE:**
>
> **Theorem 2 (The Kullback–Leibler divergence is at most the logarithm of one plus the chi-squared divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat) is at most the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of one plus their [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) ${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le {\ln\mathopen{}\left(1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right)\mathclose{}}.
> \tag{13}$$

> **NOTE:**
>
> *Proof*. First, one plus the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) is a mean of $p_k / q_k$ under $p$:
>
> $$\begin{aligned}
> 1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 1 + \sum_{k=1}^{K} \frac{{\mathopen{}\left(p_k - q_k\right)\mathclose{}}^2}{q_k} && \text{(definition of the chi-squared divergence)} \\
> &= 1 + \sum_{k=1}^{K} \frac{p_k^2 - 2 p_k q_k + q_k^2}{q_k} && \text{(square the difference)} \\
> &= 1 + \sum_{k=1}^{K} \frac{p_k^2}{q_k} - 2 + 1 && \text{(the probabilities add to one)} \\
> &= \sum_{k=1}^{K} p_k \frac{p_k}{q_k}. && \text{(cancel)}
> \end{aligned}
> \tag{14}$$
>
> Now use [Jensen’s inequality](f-divergences.llms.md#lem-jensen-divergence-generator) for the [divergence generator](f-divergences.llms.md#def-divergence-generator) $- \ln t$:
>
> $$\begin{aligned}
> - {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \sum_{k=1}^{K} p_k \mathopen{}\left(- {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}\right)\mathclose{} && \text{(definition)} \\
> &\ge - {\ln\mathopen{}\left(\sum_{k=1}^{K} p_k \frac{p_k}{q_k}\right)\mathclose{}} && \text{(Jensen's inequality)} \\
> &= - {\ln\mathopen{}\left(1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right)\mathclose{}}. && \text{(the mean above)}
> \end{aligned}
> \tag{15}$$
>
> Changing the sign of both sides reverses the inequality.

> **NOTE:**
>
> **Corollary 2 (The Kullback–Leibler divergence is at most the chi-squared divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat) is at most their [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{16}$$

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-kl-chi-squared), the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is at most ${\ln\mathopen{}\left(1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right)\mathclose{}}$. [The logarithm of a number](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent) is at most the number minus one, so this logarithm is at most ${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 5 (Four quantities in order)**  
>
> [Figure 2](#fig-divergence-chain) compares a fair coin $p$ with a coin $q$ for each heads [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $q$ from $0.05$ to $0.95$. The order of the curves never changes: twice the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) is the lowest, then the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), then the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of one plus the [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence), and the chi-squared divergence is the highest. For heads probabilities near $0.5$, the two highest are almost equal. The Kullback–Leibler divergence is about half of the chi-squared divergence, and twice the squared Hellinger distance is about a quarter of it.
>
> Show code
>
> ``` downlit
> # four divergences of a coin from a fair coin
> other_heads <- seq(0.05, 0.95, by = 0.005)
> other_tails <- 1 - other_heads
> hellinger_twice <- 2 * (1 - sqrt(0.5 * other_heads) - sqrt(0.5 * other_tails))
> kl_nats <- 0.5 * log(0.5 / other_heads) + 0.5 * log(0.5 / other_tails)
> chi_squared <- 0.25 / other_heads + 0.25 / other_tails - 1
> curves <- cbind(chi_squared, log(1 + chi_squared), kl_nats, hellinger_twice)
> curve_colors <- c("#0072B2", "#E69F00", "#D55E00", "black")
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> matplot(
>   x = other_heads,
>   y = curves,
>   type = "l",
>   lwd = 2,
>   lty = 1:4,
>   col = curve_colors,
>   ylim = c(0, 2),
>   xlab = "Heads probability of the second coin",
>   ylab = "Value"
> )
> legend(
>   x = "top",
>   bty = "n",
>   lwd = 2,
>   lty = 1:4,
>   col = curve_colors,
>   legend = c(
>     "chi-squared",
>     "ln(1 + chi-squared)",
>     "Kullback-Leibler",
>     "2 x squared Hellinger"
>   )
> )
> par(old_par)
> ```
>
> [![Four U-shaped curves against the heads probability of the second coin, from 0.05 to 0.95. All are 0 at 0.5. At both ends, twice the squared Hellinger distance is about 0.3, the Kullback-Leibler divergence is about 0.8, the logarithm of one plus the chi-squared divergence is about 1.7, and the chi-squared divergence is above the top of the figure at 2.](divergence-inequalities_files/figure-html/divergence-chain-1.svg)](divergence-inequalities_files/figure-html/divergence-chain-1.svg "Figure 2: Four divergences of a second coin from a fair coin, for each heads probability of the second coin. The Kullback–Leibler divergence is in nats.")
>
> Figure 2: Four [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of a second coin from a fair coin, for each heads [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the second coin. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is in [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> **Example 6 (A small divergence with a large chi-squared divergence)**  
>
> The [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) can be much larger than the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). Suppose that a machine makes a defective part with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.01$ under $p$, and with probability $10^{-6}$ under $q$. The Kullback–Leibler divergence ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is only about $0.082$ [nats](entropy.llms.md#def-nat), but the chi-squared divergence ${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is about $100$. Almost all of it comes from the defective part, where the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the difference is divided by $10^{-6}$.

> **NOTE:**
>
> **Theorem 3 (Bretagnolle–Huber inequality: the total variation distance is at most the square root of one minus an exponential of the divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ be their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat). Their [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is at most the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of one minus the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of minus this [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le \sqrt{1 - {\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2
> &\le {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \mathopen{}\left(2 - {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2\right)\mathclose{} && \text{(upper bound from the Hellinger distance)} \\
> &= \mathopen{}\left(1 - {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{} \mathopen{}\left(1 + {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}\right)\mathclose{} && \text{(squared distance and coefficient)} \\
> &= 1 - {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^2 && \text{(multiply)} \\
> &\le 1 - {\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}. && \text{(lower bound on the divergence)}
> \end{aligned}
> \tag{18}$$
>
> The first step is [Theorem 1](#thm-hellinger-total-variation), and the second is [Lemma 1](#lem-hellinger-bhattacharyya). The last step is [Lemma 2](#lem-kl-bhattacharyya), which says that ${\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^2$ is at least ${\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}$. Taking [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) gives the result.

> **NOTE:**
>
> **Example 7 (Two upper bounds on the total variation distance)**  
>
> [Figure 3](#fig-bretagnolle-huber) compares the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 3](#thm-bretagnolle-huber) with [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker). Pinsker’s bound is smaller for small [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). It is more than $1$ for a divergence above $2$ [nats](entropy.llms.md#def-nat), where it says nothing, because the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is never more than $1$. The Bretagnolle–Huber bound is always less than $1$.
>
> Show code
>
> ``` downlit
> # two upper bounds on the total variation distance
> divergence <- seq(0, 5, by = 0.005)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = divergence,
>   y = sqrt(1 - exp(-divergence)),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1.6),
>   xlab = "Divergence (nats)",
>   ylab = "Upper bound"
> )
> lines(
>   x = divergence,
>   y = sqrt(divergence / 2),
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> abline(h = 1, lwd = 1, lty = 3)
> legend(
>   x = "topleft",
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("Bretagnolle-Huber", "Pinsker")
> )
> par(old_par)
> ```
>
> [![Two rising curves against the divergence from 0 to 5 nats. The dashed curve for Pinsker's inequality starts lower, crosses the solid curve at about 1.6 nats, and passes a dotted horizontal line at height 1 at 2 nats. The solid Bretagnolle-Huber curve bends below the dotted line and approaches it.](divergence-inequalities_files/figure-html/bretagnolle-huber-1.svg)](divergence-inequalities_files/figure-html/bretagnolle-huber-1.svg "Figure 3: Two upper bounds on the total variation distance, from the Kullback–Leibler divergence. The dotted line is at 1, the largest possible total variation distance.")
>
> Figure 3: Two [upper bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), from the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). The dotted line is at $1$, the largest possible total variation distance.

> **NOTE:**
>
> **Corollary 3 (The total error of a test is at least half of an exponential of the divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ be their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat). The [total error](testing-two-distributions.llms.md#def-total-testing-error) of every [test between](testing-two-distributions.llms.md#def-two-distribution-test) $p$ and $q$ is at least half of the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of minus this [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $${{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}} \ge \tfrac{1}{2} {\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. Let $c = {\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}$, which is in $\mathopen{}\left[0, 1\right]\mathclose{}$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $1 - c / 2$ is $1 - c + c^2 / 4$, which is at least $1 - c$. So $\sqrt{1 - c}$ is at most $1 - c / 2$. The [total error](testing-two-distributions.llms.md#def-total-testing-error) satisfies
>
> $$\begin{aligned}
> {{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}}
> &\ge 1 - {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} && \text{(least total error)} \\
> &\ge 1 - \sqrt{1 - c} && \text{(Bretagnolle--Huber inequality)} \\
> &\ge \tfrac{c}{2}. && \text{(} \sqrt{1 - c} \text{ is at most } 1 - c / 2 \text{)}
> \end{aligned}
> \tag{20}$$
>
> The first step is the [formula for the least total error](testing-two-distributions.llms.md#thm-least-testing-error). The second step is [Theorem 3](#thm-bretagnolle-huber).

> **NOTE:**
>
> **Example 8 (A test with a very small total error needs a large divergence)**  
>
> Suppose that a [test between](testing-two-distributions.llms.md#def-two-distribution-test) $p$ and $q$ has a [total error](testing-two-distributions.llms.md#def-total-testing-error) of $0.01$. By [Corollary 3](#cor-total-error-exponential), the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) ${\operatorname{exp}\mathopen{}\left\{- {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}}$ is at most $0.02$. So the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is at least $\ln 50 \approx 3.91$ [nats](entropy.llms.md#def-nat). Pinsker’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) gives only $2 \cdot 0.99^2 \approx 1.96$ nats.

# 3 Independent observations

> **NOTE:**
>
> **Lemma 3 (The Bhattacharyya coefficient of independent observations is a power of the coefficient for one observation)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) of their $n$-fold products is the Bhattacharyya coefficient of $p$ and $q$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $n$:
>
> $${\operatorname{BC}\mathopen{}\left({p^{\otimes n}}, {q^{\otimes n}}\right)\mathclose{}} = {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{n}.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) of a product is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $x_1, \ldots, x_n$ of $n$ outcomes. The sum over all lists is a product of $n$ [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation):
>
> $$\begin{aligned}
> {\operatorname{BC}\mathopen{}\left({p^{\otimes n}}, {q^{\otimes n}}\right)\mathclose{}}
> &= \sum_{x_1, \ldots, x_n} \prod_{i=1}^{n} \sqrt{p_{x_i} q_{x_i}} && \text{(definition of the products)} \\
> &= \prod_{i=1}^{n} \sum_{k=1}^{K} \sqrt{p_k q_k} && \text{(distribute the product over the sums)} \\
> &= {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{n}. && \text{(} n\text{ equal factors)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Example 9 (Ten flips)**  
>
> For one flip of the coins in [Example 1](#exm-bhattacharyya-coefficient), the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) is about $0.894$. For ten flips it is about $0.894^{10} \approx 0.33$. So the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) between the two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of ten flips is about $0.67$.

> **NOTE:**
>
> **Theorem 4 (The least total error for independent observations is between two powers of the Bhattacharyya coefficient)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Consider every [test between](testing-two-distributions.llms.md#def-two-distribution-test) their $n$-fold products. The least [total error](testing-two-distributions.llms.md#def-total-testing-error) is at most the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) of $p$ and $q$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $n$. It is at least half of the Bhattacharyya coefficient to the power $2 n$:
>
> $$\begin{aligned}
> \min_{\Psi} {{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}} &\le {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{n}, \\
> \min_{\Psi} {{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}} &\ge \tfrac{1}{2} {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{2 n}.
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> *Proof*. The [least total error](testing-two-distributions.llms.md#thm-least-testing-error) is one minus the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the products. Let $b = {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{n}$, which is the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) of the products by [Lemma 3](#lem-bhattacharyya-n-fold). Their [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) is $1 - b$ by [Lemma 1](#lem-hellinger-bhattacharyya). The two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 1](#thm-hellinger-total-variation) give
>
> $$\begin{aligned}
> 1 - {{d_{\mathrm{TV}}}\mathopen{}\left({p^{\otimes n}}, {q^{\otimes n}}\right)\mathclose{}} &\le 1 - (1 - b) = b, \\
> 1 - {{d_{\mathrm{TV}}}\mathopen{}\left({p^{\otimes n}}, {q^{\otimes n}}\right)\mathclose{}} &\ge 1 - \sqrt{(1 - b)(1 + b)}.
> \end{aligned}
> \tag{24}$$
>
> The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $1 - b^2 / 2$ is $1 - b^2 + b^4 / 4$, which is at least $1 - b^2$. So the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) in the second line is at most $1 - b^2 / 2$, and the least total error is at least $b^2 / 2$.

> **NOTE:**
>
> **Example 10 (Telling a slightly biased coin from a fair coin)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$. [Figure 4](#fig-testing-hellinger) shows the least [total error of a test](testing-two-distributions.llms.md#def-total-testing-error) from $n$ flips, and the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 4](#thm-testing-hellinger). On a logarithmic scale, the least [total error](testing-two-distributions.llms.md#def-total-testing-error) falls almost along a straight line, close to the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).
>
> Show code
>
> ``` downlit
> # least total error between coins with heads probability 0.5 and 0.6
> least_error <- function(n_flips) {
>   n_heads <- 0:n_flips
>   sum(pmin(
>     dbinom(n_heads, size = n_flips, prob = 0.5),
>     dbinom(n_heads, size = n_flips, prob = 0.6)
>   ))
> }
> flips <- 0:1000
> exact_error <- vapply(
>   X = flips,
>   FUN = least_error,
>   FUN.VALUE = numeric(1)
> )
> coefficient <- sqrt(0.5 * 0.6) + sqrt(0.5 * 0.4)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = flips,
>   y = coefficient^flips,
>   type = "l",
>   log = "y",
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00",
>   ylim = c(1e-4, 1),
>   xlab = "Number of flips",
>   ylab = ""
> )
> title(ylab = "Total error", line = 4)
> lines(x = flips, y = exact_error, lwd = 2, col = "#0072B2")
> lines(x = flips, y = coefficient^(2 * flips) / 2, lwd = 2, lty = 3)
> legend(
>   x = "top",
>   inset = c(0, -0.14),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(2, 1, 3),
>   col = c("#D55E00", "#0072B2", "black"),
>   legend = c("upper bound", "least total error", "lower bound")
> )
> par(old_par)
> max_error <- 0.1
> flips_exact <- min(flips[exact_error <= max_error])
> flips_enough <- ceiling(log(1 / max_error) / (1 - coefficient))
> flips_necessary <- ceiling(
>   log(1 / (2 * max_error)) / (2 * log(1 / coefficient))
> )
> ```
>
> [![Three falling curves on a logarithmic vertical axis from 0.0001 to 1, against the number of flips from 0 to 1000. The upper bound is a straight line from 1 to about 0.006. The least total error is a slightly curved line just below it, down to about 0.001. The lower bound is a straight line that starts at 0.5 and falls twice as fast, to 0.0001 before 900 flips.](divergence-inequalities_files/figure-html/testing-hellinger-1.svg)](divergence-inequalities_files/figure-html/testing-hellinger-1.svg "Figure 4: Least total error of a test between a fair coin and a coin that shows heads with probability 0.6, with an upper bound and a lower bound from the Bhattacharyya coefficient of one flip.")
>
> Figure 4: Least [total error of a test](testing-two-distributions.llms.md#def-total-testing-error) between a fair coin and a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, with an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) and a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) from the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) of one flip.

> **NOTE:**
>
> **Corollary 4 (Enough observations for a small total error are a logarithm divided by the squared Hellinger distance)**  
>
> Let $p$ and $q$ be different [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $\delta$ be a number in $\mathopen{}\left(0, 1\right)\mathclose{}$. Suppose that the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $n$ is at least the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $1 / \delta$ divided by the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance):
>
> $$n\ge \frac{{\ln\mathopen{}\left(1 / \delta\right)\mathclose{}}}{{{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2}.
> \tag{25}$$
>
> Then some [test between](testing-two-distributions.llms.md#def-two-distribution-test) the $n$-fold products of $p$ and $q$ has a [total error](testing-two-distributions.llms.md#def-total-testing-error) of at most $\delta$.

> **NOTE:**
>
> *Proof*. The least [total error](testing-two-distributions.llms.md#def-total-testing-error) satisfies
>
> $$\begin{aligned}
> \min_{\Psi} {{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}}
> &\le {\operatorname{BC}\mathopen{}\left(p, q\right)\mathclose{}}^{n} && \text{(upper bound on the least total error)} \\
> &= \mathopen{}\left(1 - {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2\right)\mathclose{}^{n} && \text{(squared distance and coefficient)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{- n\, {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2\right\}\mathclose{}} && \text{(} 1 - t \le \text{e}^{-t} \text{)} \\
> &\le \delta. && \text{(assumption about } n\text{)}
> \end{aligned}
> \tag{26}$$
>
> The first step is [Theorem 4](#thm-testing-hellinger), and the second is [Lemma 1](#lem-hellinger-bhattacharyya).

> **NOTE:**
>
> **Example 11 (Enough flips, and too few)**  
>
> For the coins in [Example 10](#exm-testing-hellinger), the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](f-divergences.llms.md#def-hellinger-distance) is about $0.0051$. By [Corollary 4](#cor-hellinger-sample-size), $455$ flips are enough for a [total error](testing-two-distributions.llms.md#def-total-testing-error) of at most $0.1$. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Theorem 4](#thm-testing-hellinger) says that fewer than $159$ flips are too few. The best [test](testing-two-distributions.llms.md#def-two-distribution-test) first reaches this total error at $267$ flips.

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (The chi-squared divergence of independent observations)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let ${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ be their [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence).
>
> Find the chi-squared divergence ${{D_{\chi^{2}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}}$ between their $n$-fold products in terms of ${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ and $n$.

> **NOTE:**
>
> *Solution 1*.
>
> By [Equation 14](#eq-kl-chi-squared-mean), one plus a [chi-squared divergence](f-divergences.llms.md#def-chi-squared-divergence) is a sum of [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $p$ divided by probabilities under $q$. For the products,
>
> $$\begin{aligned}
> 1 + {{D_{\chi^{2}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}}
> &= \sum_{x_1, \ldots, x_n} \prod_{i=1}^{n} \frac{p_{x_i}^2}{q_{x_i}} && \text{(definition of the products)} \\
> &= \prod_{i=1}^{n} \sum_{k=1}^{K} \frac{p_k^2}{q_k} && \text{(distribute the product over the sums)} \\
> &= \mathopen{}\left(1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right)\mathclose{}^{n}. && \text{(} n\text{ equal factors)}
> \end{aligned}
> \tag{27}$$
>
> So ${{D_{\chi^{2}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}} = \mathopen{}\left(1 + {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right)\mathclose{}^{n} - 1$. For two different [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), it grows exponentially with the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), but the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) grows only [in proportion to the number of observations](testing-two-distributions.llms.md#thm-kl-divergence-n-fold).

> **NOTE:**
>
> **Exercise 2 (Too few flips to tell two coins apart)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$, as in [Example 10](#exm-testing-hellinger). Suppose that we want a [total error](testing-two-distributions.llms.md#def-total-testing-error) of at most $0.1$.
>
> Which numbers of flips does [Corollary 3](#cor-total-error-exponential) rule out for every [test](testing-two-distributions.llms.md#def-two-distribution-test)?

> **NOTE:**
>
> *Solution 2*.
>
> [Corollary 3](#cor-total-error-exponential) rules out $78$ flips and every smaller number. Let $p$ be the fair coin and $q$ the other coin. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) for one flip is
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 0.5 {\ln\mathopen{}\left(\frac{0.5}{0.6}\right)\mathclose{}} + 0.5 {\ln\mathopen{}\left(\frac{0.5}{0.4}\right)\mathclose{}} \\
> &\approx 0.0204 \text{ nats}.
> \end{aligned}
> \tag{28}$$
>
> The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) for $n$ flips is $n$ times as large. So [Corollary 3](#cor-total-error-exponential) gives a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [total error](testing-two-distributions.llms.md#def-total-testing-error) of every [test](testing-two-distributions.llms.md#def-two-distribution-test):
>
> $${{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}} \ge \tfrac{1}{2} {\operatorname{exp}\mathopen{}\left\{-0.0204 n\right\}\mathclose{}}.
> \tag{29}$$
>
> The right side is more than $0.1$ as long as
>
> $$n< \frac{{\ln\mathopen{}\left(5\right)\mathclose{}}}{0.0204} \approx 78.9.
> \tag{30}$$
>
> [Example 11](#exm-hellinger-sample-size) rules out more flips, because the [Bhattacharyya coefficient](#def-bhattacharyya-coefficient) gives a larger lower bound than the divergence does.

> **NOTE:**
>
> *Remark 1* (Sources). Duchi ([2026](#ref-duchi2026information)) proves most of these [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) for general [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). Section 2.2.4 there has the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) from the [Hellinger distance](f-divergences.llms.md#def-hellinger-distance), the Bretagnolle–Huber inequality, and the bounds on the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). Section 9.2.2 there gives the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) Hellinger distance between products.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.2.4](#ref-duchi2026information)): [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) between [divergences](f-divergences.llms.md#def-f-divergence). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
