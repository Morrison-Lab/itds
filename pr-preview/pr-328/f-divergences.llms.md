# f-divergences

Code

Published

Last modified: 2026-12-25 13:08:22 (PST)

There are many ways to say how different two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) are. Four of them are the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), the [chi-squared divergence](#def-chi-squared-divergence), and the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](#def-hellinger-distance). The proofs of their basic properties repeat the same steps. This page gives one definition that covers all four, and proves those properties once.

# 1 Convex functions of a ratio

> **NOTE:**
>
> **Definition 1 (Divergence generator)**  
>
> A **divergence generator** is a function $f$ that gives a number ${f\mathopen{}\left(t\right)\mathclose{}}$ to each positive number $t$. It is zero at $1$, and it is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) on the positive numbers: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive numbers $s$ and $t$ and every $\lambda$ in $\mathopen{}\left[0, 1\right]\mathclose{}$,
>
> $${f\mathopen{}\left(\lambda s + (1 - \lambda) t\right)\mathclose{}} \le \lambda {f\mathopen{}\left(s\right)\mathclose{}} + (1 - \lambda) {f\mathopen{}\left(t\right)\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Four divergence generators)**  
>
> [Figure 1](#fig-divergence-generator) shows four [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a positive number $t$:
>
> - $\tfrac{1}{2} \mathopen{}\left|t - 1\right|\mathclose{}$,
> - $t \ln t$,
> - ${\mathopen{}\left(t - 1\right)\mathclose{}}^{2}$,
> - $\tfrac{1}{2} {\mathopen{}\left(\sqrt{t} - 1\right)\mathclose{}}^{2}$.
>
> Each one is $0$ at $t = 1$. In the figure, the [line segment](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) between any two [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of a curve is never below the curve, which is what [Equation 1](#eq-divergence-generator) says.
>
> Show code
>
> ``` downlit
> # value of each generator on a grid of positive numbers
> t_values <- seq(0.001, 3, length.out = 600)
> generators <- cbind(
>   abs(t_values - 1) / 2,
>   t_values * log(t_values),
>   (t_values - 1)^2,
>   (sqrt(t_values) - 1)^2 / 2
> )
> line_colors <- c("#0072B2", "#E69F00", "#D55E00", "#000000")
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> matplot(
>   x = t_values,
>   y = generators,
>   type = "l",
>   lty = 1:4,
>   lwd = 2,
>   col = line_colors,
>   xlab = "t",
>   ylab = "Value of the generator"
> )
> abline(h = 0, col = "gray70")
> legend(
>   x = "topleft",
>   bty = "n",
>   lty = 1:4,
>   lwd = 2,
>   col = line_colors,
>   legend = c(
>     "half the absolute difference",
>     "t ln t",
>     "squared difference",
>     "half the squared difference of roots"
>   )
> )
> par(old_par)
> ```
>
> [![Four curves against t, from 0 to 3, that all pass through zero at t equal to 1. The squared curve is a parabola that ends highest, at 4 for t equal to 3. The t ln t curve is slightly negative between 0 and 1 and rises to about 3.3. The absolute difference is a V that falls from 0.5 to zero and then rises to 1. The Hellinger curve falls from about 0.47 to zero and then rises to about 0.27, and it is the flattest curve to the right of 1.](f-divergences_files/figure-html/divergence-generator-1.svg)](f-divergences_files/figure-html/divergence-generator-1.svg "Figure 1: Four divergence generators, as functions of a positive number t. Each one compares t with 1. Three of the curves bend upward everywhere. The fourth is made of two straight pieces, and it bends upward where they meet.")
>
> Figure 1: Four [divergence generators](#def-divergence-generator), as [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a positive number $t$. Each one compares $t$ with $1$. Three of the curves bend upward everywhere. The fourth is made of two straight pieces, and it bends upward where they meet.

> **NOTE:**
>
> **Lemma 1 (A function with a positive second derivative is strictly convex on the positive numbers)**  
>
> Let $f$ be a function of a positive number whose [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $f''$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and positive. Then $f$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex) on the positive numbers. For any two different positive numbers $s \ne t$ and every $\lambda$ in $\mathopen{}\left(0, 1\right)\mathclose{}$, the value of $f$ at the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) is less than the weighted average of its values:
>
> $${f\mathopen{}\left(\lambda s + (1 - \lambda) t\right)\mathclose{}} < \lambda {f\mathopen{}\left(s\right)\mathclose{}} + (1 - \lambda) {f\mathopen{}\left(t\right)\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $c = \lambda s + (1 - \lambda) t$, which is different from $s$ and from $t$. By [Taylor’s theorem](https://morrison-lab.github.io/vcods/optimization-optimality.html#thm-taylor-1d), there is a number $d$ between $c$ and $s$ such that
>
> $$\begin{aligned}
> {f\mathopen{}\left(s\right)\mathclose{}}
> &= {f\mathopen{}\left(c\right)\mathclose{}} + f'(c) {\mathopen{}\left(s - c\right)\mathclose{}} + \tfrac{1}{2} f''(d) {\mathopen{}\left(s - c\right)\mathclose{}}^2 && \text{(Taylor's theorem)} \\
> &> {f\mathopen{}\left(c\right)\mathclose{}} + f'(c) {\mathopen{}\left(s - c\right)\mathclose{}}. && \text{(} f''(d) \text{ is positive)}
> \end{aligned}
> \tag{3}$$
>
> The same [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) holds with $t$ in place of $s$. Multiply the inequality for $s$ by $\lambda$ and the one for $t$ by $1 - \lambda$, and add them:
>
> $$\begin{aligned}
> \lambda {f\mathopen{}\left(s\right)\mathclose{}} + (1 - \lambda) {f\mathopen{}\left(t\right)\mathclose{}}
> &> {f\mathopen{}\left(c\right)\mathclose{}} + f'(c) \mathopen{}\left(\lambda s + (1 - \lambda) t - c\right)\mathclose{} && \text{(collect the terms)} \\
> &= {f\mathopen{}\left(c\right)\mathclose{}}. && \text{(definition of } c \text{)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (The generator that is minus the logarithm)**  
>
> The function ${f\mathopen{}\left(t\right)\mathclose{}} = - \ln t$ has [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $1 / t^2$, which is positive. Take the numbers $1$ and $3$ with $\lambda = \tfrac{1}{2}$. The left side of [Equation 2](#eq-positive-second-derivative) is $- \ln 2 \approx -0.693$. The right side is $- \tfrac{1}{2} \ln 3 \approx -0.549$, which is larger.

> **NOTE:**
>
> **Definition 2 (f-divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let $f$ be a [divergence generator](#def-divergence-generator). The **f-divergence** of $q$ from $p$ with [generator](#def-divergence-generator) $f$ is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation), under $q$, of $f$ of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the probabilities:
>
> $${D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{k=1}^{K} q_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> **Example 3 (An f-divergence between two coins)**  
>
> Let $p = (0.5, 0.5)$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = (0.9, 0.1)$ be the mass function of a coin that usually lands heads. The [ratios](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are $p_1 / q_1 = \tfrac{5}{9}$ and $p_2 / q_2 = 5$. With the [generator](#def-divergence-generator) ${f\mathopen{}\left(t\right)\mathclose{}} = \tfrac{1}{2} \mathopen{}\left|t - 1\right|\mathclose{}$,
>
> $$\begin{aligned}
> {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 0.9 \cdot\tfrac{1}{2} \mathopen{}\left|\tfrac{5}{9} - 1\right|\mathclose{} + 0.1 \cdot\tfrac{1}{2} \mathopen{}\left|5 - 1\right|\mathclose{} && \text{(definition)} \\
> &= 0.2 + 0.2 && \text{(multiply)} \\
> &= 0.4. && \text{(add)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Definition 3 (Chi-squared divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). The **chi-squared divergence** of $q$ from $p$ is
>
> $${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{k=1}^{K} \frac{{\mathopen{}\left(p_k - q_k\right)\mathclose{}}^2}{q_k}.
> \tag{7}$$

> **NOTE:**
>
> **Example 4 (The chi-squared divergence of a model from a sample)**  
>
> Suppose that a coin shows heads in $60$ of $100$ flips. The [sample proportions](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) are $p = (0.6, 0.4)$. The model of a fair coin is $q = (0.5, 0.5)$. Then
>
> $${{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \frac{0.1^2}{0.5} + \frac{(-0.1)^2}{0.5} = 0.04.
> \tag{8}$$
>
> For $100$ flips, $100 \cdot 0.04 = 4$, which is the [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) of [Pearson’s chi-squared test](https://en.wikipedia.org/wiki/Pearson%27s_chi-squared_test) that the coin is fair: the sum, over heads and tails, of the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference between the observed count and the mean count for a fair coin, divided by the second of these counts. Here that sum is ${\mathopen{}\left(60 - 50\right)\mathclose{}}^{2} / 50 + {\mathopen{}\left(40 - 50\right)\mathclose{}}^{2} / 50 = 4$.

> **NOTE:**
>
> **Definition 4 (Hellinger distance)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **Hellinger distance** between $p$ and $q$ is
>
> $${{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\sqrt{\tfrac{1}{2} \sum_{k=1}^{K} {\mathopen{}\left(\sqrt{p_k} - \sqrt{q_k}\right)\mathclose{}}^{2}}.
> \tag{9}$$

> **NOTE:**
>
> **Example 5 (The Hellinger distance between two coins)**  
>
> A [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p = (p_1, p_2)$ for a coin gives a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathopen{}\left(\sqrt{p_1}, \sqrt{p_2}\right)\mathclose{}$ in the plane. The two [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) add to $1$, so this point is on the [circle of radius](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) $1$ around the origin. The [Hellinger distance](#def-hellinger-distance) between two coins is the length of the [line segment](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) between their points, divided by $\sqrt{2}$. [Figure 2](#fig-hellinger-distance) shows the points of the coins $(0.5, 0.5)$ and $(0.9, 0.1)$. Their [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) Hellinger distance is
>
> $$\begin{aligned}
> {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2
> &= \tfrac{1}{2} {\mathopen{}\left(\sqrt{0.5} - \sqrt{0.9}\right)\mathclose{}}^{2} + \tfrac{1}{2} {\mathopen{}\left(\sqrt{0.5} - \sqrt{0.1}\right)\mathclose{}}^{2} && \text{(definition)} \\
> &\approx 0.029 + 0.076 && \text{(compute each term)} \\
> &\approx 0.106, && \text{(add before rounding)}
> \end{aligned}
> \tag{10}$$
>
> so the Hellinger distance is about $0.325$.
>
> Show code
>
> ``` downlit
> # each coin is a point whose coordinates are the roots of its probabilities
> fair_point <- sqrt(c(0.5, 0.5))
> biased_point <- sqrt(c(0.9, 0.1))
> angles <- seq(0, pi / 2, length.out = 200)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = cos(angles),
>   y = sin(angles),
>   type = "l",
>   asp = 1,
>   col = "gray50",
>   xlim = c(0, 1.1),
>   ylim = c(0, 1.1),
>   xlab = "Square root of the probability of heads",
>   ylab = "Square root of the probability of tails"
> )
> segments(
>   x0 = fair_point[1],
>   y0 = fair_point[2],
>   x1 = biased_point[1],
>   y1 = biased_point[2],
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> coin_points <- rbind(fair_point, biased_point)
> points(coin_points, pch = 19, cex = 1.3, col = "#0072B2")
> text(coin_points, labels = c("fair", "biased"), pos = 2, offset = 0.8)
> par(old_par)
> ```
>
> [![A quarter circle of radius 1 with two points on it. The fair coin is at about 0.71 on both axes. The biased coin is at about 0.95 on the horizontal axis and 0.32 on the vertical axis. A straight dashed segment joins the two points.](f-divergences_files/figure-html/hellinger-distance-1.svg)](f-divergences_files/figure-html/hellinger-distance-1.svg "Figure 2: A fair coin, and a coin that shows heads with probability 0.9, as points on the circle of radius 1. The Hellinger distance is the length of the dashed line segment divided by \sqrt{2}.")
>
> Figure 2: A fair coin, and a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, as [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) on the [circle of radius](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) $1$. The [Hellinger distance](#def-hellinger-distance) is the length of the dashed [line segment](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment) divided by $\sqrt{2}$.

> **NOTE:**
>
> **Theorem 1 (Five distances and divergences are f-divergences)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), the [Kullback–Leibler divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in both directions in [nats](entropy.llms.md#def-nat), the [chi-squared divergence](#def-chi-squared-divergence), and the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [Hellinger distance](#def-hellinger-distance) are [f-divergences](#def-f-divergence) of $q$ from $p$. Their [divergence generators](#def-divergence-generator) are
>
> $$\begin{aligned}
> {f\mathopen{}\left(t\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left|t - 1\right|\mathclose{} && \text{for } {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}, \\
> {f\mathopen{}\left(t\right)\mathclose{}} &= t \ln t && \text{for } {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}, \\
> {f\mathopen{}\left(t\right)\mathclose{}} &= - \ln t && \text{for } {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}, \\
> {f\mathopen{}\left(t\right)\mathclose{}} &= {\mathopen{}\left(t - 1\right)\mathclose{}}^{2} && \text{for } {{D_{\chi^{2}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}, \\
> {f\mathopen{}\left(t\right)\mathclose{}} &= \tfrac{1}{2} {\mathopen{}\left(\sqrt{t} - 1\right)\mathclose{}}^{2} && \text{for } {{d_{\mathrm{H}}}\mathopen{}\left(p, q\right)\mathclose{}}^2.
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Each function is $0$ at $t = 1$. The first one satisfies [Equation 1](#eq-divergence-generator) by the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality) for [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value):
>
> $$\begin{aligned}
> \mathopen{}\left|\lambda s + (1 - \lambda) t - 1\right|\mathclose{}
> &= \mathopen{}\left|\lambda {\mathopen{}\left(s - 1\right)\mathclose{}} + (1 - \lambda) {\mathopen{}\left(t - 1\right)\mathclose{}}\right|\mathclose{} && \text{(} \lambda + (1 - \lambda) = 1 \text{)} \\
> &\le \lambda \mathopen{}\left|s - 1\right|\mathclose{} + (1 - \lambda) \mathopen{}\left|t - 1\right|\mathclose{}. && \text{(triangle inequality)}
> \end{aligned}
> \tag{12}$$
>
> The [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of the other four are $\frac{1}{t}$, $\frac{1}{t^2}$, $2$, and $\tfrac{1}{4} t^{-3/2}$. They are positive for every positive $t$. By [Lemma 1](#lem-positive-second-derivative), these four [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) satisfy [Equation 1](#eq-divergence-generator) for $s \ne t$ and $\lambda$ in $\mathopen{}\left(0, 1\right)\mathclose{}$. In all other [cases](https://morrison-lab.github.io/sds/categorical-tests.html#def-case) the two sides are equal.
>
> Put $t = p_k / q_k$ in each function and multiply by $q_k$:
>
> $$\begin{aligned}
> q_k \cdot\tfrac{1}{2} \mathopen{}\left|\frac{p_k}{q_k} - 1\right|\mathclose{} &= \tfrac{1}{2} \mathopen{}\left|p_k - q_k\right|\mathclose{}, \\
> q_k \cdot\frac{p_k}{q_k} {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} &= p_k {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}, \\
> - q_k {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} &= q_k {\ln\mathopen{}\left(\frac{q_k}{p_k}\right)\mathclose{}}, \\
> q_k {\mathopen{}\left(\frac{p_k}{q_k} - 1\right)\mathclose{}}^{2} &= \frac{{\mathopen{}\left(p_k - q_k\right)\mathclose{}}^2}{q_k}, \\
> q_k \cdot\tfrac{1}{2} {\mathopen{}\left(\sqrt{\frac{p_k}{q_k}} - 1\right)\mathclose{}}^{2} &= \tfrac{1}{2} {\mathopen{}\left(\sqrt{p_k} - \sqrt{q_k}\right)\mathclose{}}^{2}.
> \end{aligned}
> \tag{13}$$
>
> Add each line over the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). The first line adds to the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), because [that distance is half the sum of the absolute differences](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum). The next two lines add to [the divergences of two mass functions](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-discrete). The last two add to the [chi-squared divergence](#def-chi-squared-divergence) in [Equation 7](#eq-chi-squared-divergence) and to the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [Hellinger distance](#def-hellinger-distance) in [Equation 9](#eq-hellinger-distance).

> **NOTE:**
>
> **Example 6 (Five numbers for the same two coins)**  
>
> [Figure 3](#fig-f-divergence-generators) shows the five quantities in [Theorem 1](#thm-f-divergence-generators) for the coins $p = (0.5, 0.5)$ and $q = (0.9, 0.1)$. They are different numbers for the same two coins, so a value [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) little without the name of the quantity. The [chi-squared divergence](#def-chi-squared-divergence) is the largest here because its [generator](#def-divergence-generator) [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) the difference between each [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) and $1$, and that difference is $4$ for tails.
>
> Show code
>
> ``` downlit
> # mean of a generator of the ratio p / q under q
> f_divergence <- function(p, q, generator) sum(q * generator(p / q))
> fair <- c(0.5, 0.5)
> biased <- c(0.9, 0.1)
> values <- c(
>   "squared Hellinger" = f_divergence(
>     fair, biased, function(t) (sqrt(t) - 1)^2 / 2
>   ),
>   "KL divergence of p from q" = f_divergence(fair, biased, function(t) -log(t)),
>   "total variation" = f_divergence(fair, biased, function(t) abs(t - 1) / 2),
>   "KL divergence of q from p" = f_divergence(
>     fair, biased, function(t) t * log(t)
>   ),
>   "chi-squared" = f_divergence(fair, biased, function(t) (t - 1)^2)
> )
> old_par <- par(mar = c(4, 12, 1, 1), las = 1)
> bar_centers <- barplot(
>   values,
>   horiz = TRUE,
>   col = "#0072B2",
>   xlim = c(0, 2),
>   xlab = "Value"
> )
> text(x = values, y = bar_centers, labels = sprintf("%.2f", values), pos = 4)
> par(old_par)
> ```
>
> [![Horizontal bars for five quantities. The chi-squared divergence is the longest, about 1.78. The Kullback-Leibler divergence of q from p is about 0.51, the total variation distance is 0.4, the divergence of p from q is about 0.37, and the squared Hellinger distance is the shortest, about 0.11.](f-divergences_files/figure-html/f-divergence-generators-1.svg)](f-divergences_files/figure-html/f-divergence-generators-1.svg "Figure 3: Five quantities that compare a fair coin p with a coin q that shows heads with probability 0.9. “KL” is short for Kullback–Leibler.")
>
> Figure 3: Five quantities that compare a fair coin $p$ with a coin $q$ that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. “KL” is short for Kullback–Leibler.

# 2 An f-divergence is never negative

> **NOTE:**
>
> **Lemma 2 (Jensen’s inequality: a divergence generator at a weighted average is at most the weighted average of its values)**  
>
> Let $f$ be a [divergence generator](#def-divergence-generator). Let $t_1, \ldots, t_K$ be positive numbers, and let $w_1, \ldots, w_K$ be numbers that are at least $0$ and add to $1$. The value of $f$ at the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the $t_k$ is at most the weighted average of its values:
>
> $${f\mathopen{}\left(\sum_{k=1}^{K} w_k t_k\right)\mathclose{}} \le \sum_{k=1}^{K} w_k {f\mathopen{}\left(t_k\right)\mathclose{}}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The [usual form of the inequality](https://morrison-lab.github.io/mds/algebra-convexity.html#thm-jensen) is for a function that is defined for every number. A [divergence generator](#def-divergence-generator) is defined only for positive numbers, but the same [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $K$ works.
>
> For $K = 1$ the two sides are equal. Suppose that the inequality holds for $K - 1$ numbers. If $w_K = 1$, the other $w_k$ are $0$, and the two sides are equal. Otherwise let $s = \sum_{k=1}^{K - 1} \frac{w_k}{1 - w_K} t_k$, which is positive. Then
>
> $$\begin{aligned}
> {f\mathopen{}\left(\sum_{k=1}^{K} w_k t_k\right)\mathclose{}}
> &= {f\mathopen{}\left((1 - w_K) s + w_K t_K\right)\mathclose{}} && \text{(definition of } s \text{)} \\
> &\le (1 - w_K) {f\mathopen{}\left(s\right)\mathclose{}} + w_K {f\mathopen{}\left(t_K\right)\mathclose{}} && \text{(} f\text{ is a generator)} \\
> &\le (1 - w_K) \sum_{k=1}^{K - 1} \frac{w_k}{1 - w_K} {f\mathopen{}\left(t_k\right)\mathclose{}} + w_K {f\mathopen{}\left(t_K\right)\mathclose{}} && \text{(} K - 1 \text{ numbers)} \\
> &= \sum_{k=1}^{K} w_k {f\mathopen{}\left(t_k\right)\mathclose{}}. && \text{(cancel } 1 - w_K \text{)}
> \end{aligned}
> \tag{15}$$

> **NOTE:**
>
> **Example 7 (Jensen’s inequality for the average of two numbers)**  
>
> Take the [generator](#def-divergence-generator) ${f\mathopen{}\left(t\right)\mathclose{}} = {\mathopen{}\left(t - 1\right)\mathclose{}}^{2}$ and the numbers $1$ and $3$, and give each one $w_k = \tfrac{1}{2}$. The average of the numbers is $2$, so the left side of [Equation 14](#eq-jensen-divergence-generator) is ${f\mathopen{}\left(2\right)\mathclose{}} = 1$. The right side is $\tfrac{1}{2} {f\mathopen{}\left(1\right)\mathclose{}} + \tfrac{1}{2} {f\mathopen{}\left(3\right)\mathclose{}} = 2$, which is larger.

> **NOTE:**
>
> **Theorem 2 (An f-divergence is never negative)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let $f$ be a [divergence generator](#def-divergence-generator). The [f-divergence](#def-f-divergence) of $q$ from $p$ is never negative:
>
> $${D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0.
> \tag{16}$$
>
> It is $0$ when $p$ and $q$ are equal. Suppose also that the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in [Equation 1](#eq-divergence-generator) is strict for any two different numbers $s \ne t$ and every $\lambda$ in $\mathopen{}\left(0, 1\right)\mathclose{}$. Then the f-divergence is $0$ only when $p$ and $q$ are equal.

> **NOTE:**
>
> *Proof*. First suppose that $p$ and $q$ are equal. Every [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) is $1$, and the [generator](#def-divergence-generator) is $0$ at $1$, so the [f-divergence](#def-f-divergence) is $0$.
>
> For any $p$ and $q$,
>
> $$\begin{aligned}
> {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \sum_{k=1}^{K} q_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(definition)} \\
> &\ge {f\mathopen{}\left(\sum_{k=1}^{K} q_k \frac{p_k}{q_k}\right)\mathclose{}} && \text{(Jensen's inequality)} \\
> &= {f\mathopen{}\left(1\right)\mathclose{}} && \text{(the probabilities } p_k \text{ add to } 1 \text{)} \\
> &= 0. && \text{(} f\text{ is a generator)}
> \end{aligned}
> \tag{17}$$
>
> The second line is [Lemma 2](#lem-jensen-divergence-generator) with $w_k = q_k$ and $t_k = p_k / q_k$.
>
> Now suppose that the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in [Equation 1](#eq-divergence-generator) is strict, and that $p$ and $q$ are different. Let $r_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$, which is the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) halfway between $p$ and $q$. Its ratio to $q$ is halfway between $p_k / q_k$ and $1$, so for every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome)
>
> $${f\mathopen{}\left(\frac{r_k}{q_k}\right)\mathclose{}} \le \tfrac{1}{2} {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} + \tfrac{1}{2} {f\mathopen{}\left(1\right)\mathclose{}} = \tfrac{1}{2} {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}.
> \tag{18}$$
>
> This inequality is strict for at least one outcome, because $p$ and $q$ give some outcome different [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Multiply by $q_k$ and add over the outcomes:
>
> $${D_{f}\mathopen{}\left(r \,\Vert\, q\right)\mathclose{}} < \tfrac{1}{2} {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{19}$$
>
> The left side is at least $0$, so the right side is positive.

> **NOTE:**
>
> **Example 8 (A generator with straight pieces, and four that bend everywhere)**  
>
> The [generators](#def-divergence-generator) $t \ln t$, $- \ln t$, ${\mathopen{}\left(t - 1\right)\mathclose{}}^{2}$, and $\tfrac{1}{2} {\mathopen{}\left(\sqrt{t} - 1\right)\mathclose{}}^{2}$ have positive [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative). So the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in [Equation 1](#eq-divergence-generator) is strict for them, by [Lemma 1](#lem-positive-second-derivative). By [Theorem 2](#thm-f-divergence-nonnegative), the [f-divergence](#def-f-divergence) of each one is $0$ only for equal [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf).
>
> The generator $\tfrac{1}{2} \mathopen{}\left|t - 1\right|\mathclose{}$ is not strict: at the midpoint of $s = 2$ and $t = 4$, both sides of [Equation 1](#eq-divergence-generator) are $1$. Its f-divergence, the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), is still $0$ only for equal mass functions, because it is half a sum of [absolute differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value).

# 3 Processing data

> **NOTE:**
>
> **Definition 5 (Output mass function of a channel)**  
>
> Let $p$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Consider a [channel](channel-capacity.llms.md#def-channel) with [inputs](channel-capacity.llms.md#def-channel) $1, \ldots, K$ and outputs $1, \ldots, M$, and let $w(j \mid k)$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of output $j$ when the input is $k$. The **output mass function** for $p$ gives output $j$ the probability
>
> $$a_j \stackrel{\text{def}}{=}\sum_{k=1}^{K} p_k \, w(j \mid k).
> \tag{20}$$

> **NOTE:**
>
> **Example 9 (Reading a coin with errors)**  
>
> A coin shows heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. Someone reads each flip and reports the wrong side with probability $0.2$. The person is a [channel](channel-capacity.llms.md#def-channel) with $w(1 \mid 1) = 0.8$ and $w(1 \mid 2) = 0.2$. The probability of a report of heads is
>
> $$a_1 = 0.9 \cdot 0.8 + 0.1 \cdot 0.2 = 0.74.
> \tag{21}$$
>
> So the [output mass function](#def-channel-output-mass-function) is $(0.74, 0.26)$, which is closer to a fair coin than $(0.9, 0.1)$ is.

> **NOTE:**
>
> **Theorem 3 (Data processing inequality: sending two distributions through one channel does not increase an f-divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Send both through one [channel](channel-capacity.llms.md#def-channel), where every output has a positive probability for at least one [input](channel-capacity.llms.md#def-channel), and let $a$ and $b$ be the [output mass functions](#def-channel-output-mass-function) for $p$ and $q$. For every [divergence generator](#def-divergence-generator) $f$, the [f-divergence](#def-f-divergence) between the outputs is at most the f-divergence between the inputs:
>
> $${D_{f}\mathopen{}\left(a \,\Vert\, b\right)\mathclose{}} \le {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{22}$$

> **NOTE:**
>
> *Proof*. Every $a_j$ and $b_j$ is positive, because some [input](channel-capacity.llms.md#def-channel) that can lead to output $j$ has a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $p$ and under $q$. For a fixed output $j$, let $v_k = q_k \, w(j \mid k) / b_j$. These numbers are at least $0$ and add to $1$, and the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the output probabilities is a [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the ratios of the input probabilities:
>
> $$\begin{aligned}
> \frac{a_j}{b_j}
> &= \sum_{k=1}^{K} \frac{p_k \, w(j \mid k)}{b_j} && \text{(definition of } a_j \text{)} \\
> &= \sum_{k=1}^{K} \frac{q_k \, w(j \mid k)}{b_j} \cdot\frac{p_k}{q_k} && \text{(multiply and divide by } q_k \text{)} \\
> &= \sum_{k=1}^{K} v_k \frac{p_k}{q_k}. && \text{(definition of } v_k \text{)}
> \end{aligned}
> \tag{23}$$
>
> Therefore
>
> $$\begin{aligned}
> {D_{f}\mathopen{}\left(a \,\Vert\, b\right)\mathclose{}}
> &= \sum_{j=1}^{M} b_j {f\mathopen{}\left(\sum_{k=1}^{K} v_k \frac{p_k}{q_k}\right)\mathclose{}} && \text{(definition of the f-divergence)} \\
> &\le \sum_{j=1}^{M} b_j \sum_{k=1}^{K} v_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(Jensen's inequality)} \\
> &= \sum_{j=1}^{M} \sum_{k=1}^{K} q_k \, w(j \mid k) {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(definition of } v_k \text{)} \\
> &= \sum_{k=1}^{K} q_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} \sum_{j=1}^{M} w(j \mid k) && \text{(add over } j \text{ first)} \\
> &= {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. && \text{(the output probabilities add to } 1 \text{)}
> \end{aligned}
> \tag{24}$$
>
> The second line is [Lemma 2](#lem-jensen-divergence-generator).

> **NOTE:**
>
> **Example 10 (Reading errors make two coins harder to tell apart)**  
>
> Someone reads each flip of the fair coin $p$ or the biased coin $q$ in [Example 3](#exm-f-divergence), and reports the wrong side with a fixed [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). [Figure 4](#fig-f-divergence-data-processing) shows how much of each [f-divergence](#def-f-divergence) of $q$ from $p$ is left in the reports. Without errors, all of it is left. When half of the reports are wrong, a report does not depend on the coin, and nothing is left.
>
> Show code
>
> ``` downlit
> # fraction of each f-divergence that is left in reports with errors
> f_divergence <- function(p, q, generator) sum(q * generator(p / q))
> generators <- list(
>   "total variation" = function(t) abs(t - 1) / 2,
>   "squared Hellinger" = function(t) (sqrt(t) - 1)^2 / 2,
>   "Kullback-Leibler" = function(t) t * log(t),
>   "chi-squared" = function(t) (t - 1)^2
> )
> reported <- function(p, error) (1 - error) * p + error * rev(p)
> fair <- c(0.5, 0.5)
> biased <- c(0.9, 0.1)
> errors <- seq(0, 0.5, by = 0.01)
> fraction_left <- sapply(
>   X = generators,
>   FUN = function(generator) {
>     left <- sapply(
>       X = errors,
>       FUN = function(e) {
>         f_divergence(reported(fair, e), reported(biased, e), generator)
>       }
>     )
>     left / f_divergence(fair, biased, generator)
>   }
> )
> line_colors <- c("#0072B2", "#000000", "#E69F00", "#D55E00")
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> matplot(
>   x = errors,
>   y = fraction_left,
>   type = "l",
>   lty = 1:4,
>   lwd = 2,
>   col = line_colors,
>   xlab = "Probability of a reading error",
>   ylab = "Fraction of the divergence left"
> )
> legend(
>   x = "topright",
>   bty = "n",
>   lty = 1:4,
>   lwd = 2,
>   col = line_colors,
>   legend = names(generators)
> )
> par(old_par)
> ```
>
> [![Four decreasing curves against the probability of a reading error, from 0 to 0.5. All compare the fair coin p with the biased coin q, start at 1, and end at 0. The total variation distance falls along a straight line and is the highest. The squared Hellinger distance, the Kullback-Leibler divergence, and the chi-squared divergence fall faster, in that order.](f-divergences_files/figure-html/f-divergence-data-processing-1.svg)](f-divergences_files/figure-html/f-divergence-data-processing-1.svg "Figure 4: Fraction of each f-divergence of q from p that is left after someone reports the flips with errors. The coin p is fair, and q shows heads with probability 0.9.")
>
> Figure 4: Fraction of each [f-divergence](#def-f-divergence) of $q$ from $p$ that is left after someone reports the flips with errors. The coin $p$ is fair, and $q$ shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$.

> **NOTE:**
>
> **Theorem 4 (Merging outcomes with equal ratios keeps every f-divergence)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $T$ be a function that gives each outcome a number in ${\mathopen{}\left\{1, \ldots, M\right\}\mathclose{}}$, where every one of these numbers is the value of at least one outcome. Let $a$ and $b$ be the mass functions of the value of $T$ under $p$ and under $q$. Suppose that all outcomes with the same value of $T$ have the same [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$. Then, for every [divergence generator](#def-divergence-generator) $f$, the values of $T$ have the same [f-divergence](#def-f-divergence) as the outcomes:
>
> $${D_{f}\mathopen{}\left(a \,\Vert\, b\right)\mathclose{}} = {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. Let $r_j$ be the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$ of the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with ${T\mathopen{}\left(k\right)\mathclose{}} = j$. Then
>
> $$a_j = \sum_{k : {T\mathopen{}\left(k\right)\mathclose{}} = j} p_k = \sum_{k : {T\mathopen{}\left(k\right)\mathclose{}} = j} r_j q_k = r_j b_j.
> \tag{26}$$
>
> So $r_j$ is also the ratio of $a_j$ to $b_j$. Therefore
>
> $$\begin{aligned}
> {D_{f}\mathopen{}\left(a \,\Vert\, b\right)\mathclose{}}
> &= \sum_{j=1}^{M} b_j {f\mathopen{}\left(r_j\right)\mathclose{}} && \text{(definition)} \\
> &= \sum_{j=1}^{M} \sum_{k : {T\mathopen{}\left(k\right)\mathclose{}} = j} q_k {f\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(definitions of } b_j \text{ and } r_j \text{)} \\
> &= {D_{f}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. && \text{(each outcome has one value of } T\text{)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Example 11 (The number of heads keeps every f-divergence)**  
>
> Flip a coin ten times, with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) flips. The coin is either fair, with [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ for the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of flips, or shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, with mass function $q$. There are $2^{10} = 1024$ sequences of flips. A sequence with $h$ heads has probability $0.5^{10}$ for the fair coin and $0.9^h \, 0.1^{10 - h}$ for the other coin. The [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two depends only on $h$. So by [Theorem 4](#thm-f-divergence-same-ratio), the number of heads has the same [f-divergence](#def-f-divergence) as the whole sequence.
>
> For the [chi-squared divergence](#def-chi-squared-divergence) of $q$ from $p$, the sum over the $1024$ sequences is about $27,350$, and the sum over the $11$ numbers of heads is also about $27,350$.

> **NOTE:**
>
> *Remark 1* (Sufficient statistics). A [sufficient statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-sufficient) satisfies the condition in [Theorem 4](#thm-f-divergence-same-ratio) when there are [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), for any two values of the parameter at which every sample has a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). By the [factorization theorem](https://morrison-lab.github.io/sds/sufficiency.html#thm-factorization), the probability of a sample is a function of the [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) and the parameter, times a number that does not depend on the parameter. That number cancels in the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio). So a summary that is [sufficient](https://morrison-lab.github.io/sds/sufficiency.html#def-sufficient) keeps every [f-divergence](#def-f-divergence) between two values of the parameter, and no summary can have more, by [Theorem 3](#thm-f-divergence-data-processing).

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (A second generator from each generator)**  
>
> Let $f$ be a [divergence generator](#def-divergence-generator), and let $h(t) = t {f\mathopen{}\left(1/t\right)\mathclose{}}$ for every positive number $t$.
>
> Show that $h$ is also a divergence generator.

> **NOTE:**
>
> *Solution 1*.
>
> First, $h(1) = {f\mathopen{}\left(1\right)\mathclose{}} = 0$. Let $s$ and $t$ be positive numbers, let $\lambda$ be a number in $\mathopen{}\left[0, 1\right]\mathclose{}$, and let $c = \lambda s + (1 - \lambda) t$. The numbers $\lambda s / c$ and $(1 - \lambda) t / c$ are at least $0$ and add to $1$, so
>
> $$\begin{aligned}
> h(c)
> &= c \, {f\mathopen{}\left(\frac{1}{c}\right)\mathclose{}} && \text{(definition of } h \text{)} \\
> &= c \, {f\mathopen{}\left(\frac{\lambda s}{c} \cdot\frac{1}{s} + \frac{(1 - \lambda) t}{c} \cdot\frac{1}{t}\right)\mathclose{}} && \text{(} \lambda + (1 - \lambda) = 1 \text{)} \\
> &\le \lambda s \, {f\mathopen{}\left(\frac{1}{s}\right)\mathclose{}} + (1 - \lambda) t \, {f\mathopen{}\left(\frac{1}{t}\right)\mathclose{}} && \text{(} f\text{ is a generator)} \\
> &= \lambda h(s) + (1 - \lambda) h(t). && \text{(definition of } h \text{)}
> \end{aligned}
> \tag{28}$$
>
> So $h$ is a [divergence generator](#def-divergence-generator).

> **NOTE:**
>
> **Exercise 2 (An f-divergence with the two mass functions reversed)**  
>
> Let $p$ and $q$ be two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $f$ be a [divergence generator](#def-divergence-generator), and let $h(t) = t {f\mathopen{}\left(1/t\right)\mathclose{}}$ be the [generator](#def-divergence-generator) in [Exercise 1](#exr-reversed-generator).
>
> Show that the [f-divergence](#def-f-divergence) of $q$ from $p$ with generator $h$ is equal to the f-divergence of $p$ from $q$ with generator $f$.

> **NOTE:**
>
> *Solution 2*.
>
> $$\begin{aligned}
> {D_{h}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \sum_{k=1}^{K} q_k \, h\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{} && \text{(definition of the f-divergence)} \\
> &= \sum_{k=1}^{K} q_k \cdot\frac{p_k}{q_k} {f\mathopen{}\left(\frac{q_k}{p_k}\right)\mathclose{}} && \text{(definition of } h \text{)} \\
> &= \sum_{k=1}^{K} p_k {f\mathopen{}\left(\frac{q_k}{p_k}\right)\mathclose{}} && \text{(cancel } q_k \text{)} \\
> &= {D_{f}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}. && \text{(definition of the f-divergence)}
> \end{aligned}
> \tag{29}$$
>
> The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is an example. With ${f\mathopen{}\left(t\right)\mathclose{}} = t \ln t$, the reversed [generator](#def-divergence-generator) is $h(t) = - \ln t$.

> **NOTE:**
>
> *Remark 2* (Sources). Duchi ([2026, sec. 2.2](#ref-duchi2026information)) defines [f-divergences](#def-f-divergence), and states the [data processing inequality](#thm-f-divergence-data-processing) for them in section 2.2.5. The [Wikipedia article on f-divergences](https://en.wikipedia.org/wiki/F-divergence) ([Wikipedia contributors 2026](#ref-wikipedia_f_divergence)) says which [statistics](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) keep every f-divergence.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.2](#ref-duchi2026information)): [f-divergences](f-divergences.llms.md#def-f-divergence) and the [data processing inequality](f-divergences.llms.md#thm-f-divergence-data-processing) for them. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Wikipedia contributors. 2026. *f-divergence — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/F-divergence>.

Back to top
