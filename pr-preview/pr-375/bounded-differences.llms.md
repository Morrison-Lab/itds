# Martingales and bounded differences

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

The [concentration inequalities](concentration-inequalities.llms.md) for a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) use the [independence](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). Two extensions use the same method. The first replaces the [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) terms of a sum by terms that can depend on the past. The second replaces the sum by any function that changes little when one observation changes. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [sample fractions](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) is one of these [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so entropies are in [nats](entropy.llms.md#def-nat).

# 1 Martingales

> **NOTE:**
>
> **Definition 1 (Martingale)**  
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable). Let $M_{0}$ be a constant, and for each $i\ge 1$ let $M_{i}$ be a function of $X_1, \ldots, X_{i}$ with a finite [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation). The sequence $M_{0}, M_{1}, \ldots$ is a **martingale** if for every $i\ge 1$,
>
> $${{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} = M_{i- 1}.
> \tag{1}$$
>
> For $i= 1$, the left side is the mean of $M_{1}$.

> **NOTE:**
>
> **Example 1 (Bets on a fair coin)** A player bets on flips of a fair coin. Let $\varepsilon_{i}$ be $1$ if the player wins flip $i$, and $-1$ otherwise. The stake on each flip is a number between $0$ and $1$ that the player chooses after seeing the earlier flips. Let $M_{i}$ be the winnings after $i$ flips, with $M_{0} = 0$.
>
> Given the earlier flips, the stake is a constant, and the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $\varepsilon_{i}$ is $0$. So the winnings are a [martingale](#def-martingale) for every way to choose the stakes.
>
> For example, let the first stake be $1$, and let each later stake be $1$ after a lost flip and $\tfrac{1}{2}$ after a won flip. The differences between terms are not [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), because each stake depends on the flip before. [Figure 1](#fig-martingale) shows three games with this rule.
>
> Show code
>
> ``` downlit
> # winnings when each stake depends on the flip before
> set.seed(20261225)
> n_flips <- 20
> n_games <- 3
> play_game <- function(n_flips) {
>   signs <- sample(x = c(-1, 1), size = n_flips, replace = TRUE)
>   previous_signs <- c(-1, signs[-n_flips])
>   stakes <- ifelse(previous_signs == -1, 1, 0.5)
>   cumsum(c(0, stakes * signs))
> }
> winnings <- replicate(n = n_games, expr = play_game(n_flips))
> game_colors <- c("#000000", "#0072B2", "#D55E00")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = 0:n_flips,
>   y = winnings,
>   type = "o",
>   lty = 1:3,
>   lwd = 2,
>   pch = 15:17,
>   cex = 0.7,
>   col = game_colors,
>   xlab = "Number of flips",
>   ylab = "Winnings"
> )
> abline(h = 0, col = "gray70")
> legend(
>   x = "top",
>   inset = c(0, -0.2),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = 1:3,
>   pch = 15:17,
>   col = game_colors,
>   legend = paste("game", 1:3)
> )
> par(old_par)
> ```
>
> [![](bounded-differences_files/figure-html/martingale-1.svg)](bounded-differences_files/figure-html/martingale-1.svg "Figure 1: Winnings in three simulated games of 20 flips of a fair coin. The first stake is 1. Each later stake is 1 after a lost flip and \tfrac{1}{2} after a won flip.")
>
> Figure 1: Winnings in three simulated games of $20$ flips of a fair coin. The first stake is $1$. Each later stake is $1$ after a lost flip and $\tfrac{1}{2}$ after a won flip.

> **NOTE:**
>
> **Theorem 1 (The Azuma–Hoeffding inequality: a martingale with steps of limited size is sub-Gaussian)** Let $M_{0}, M_{1}, \ldots$ be a [martingale](#def-martingale) with differences $D_{i} = M_{i} - M_{i- 1}$. Suppose that given $X_1, \ldots, X_{i- 1}$, every value of $D_{i}$ is in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of positive width $w_{i}$. The width is a constant, and the ends of the interval may depend on $X_1, \ldots, X_{i- 1}$.
>
> Let $t$ be a positive number. Then $\frac{1}{4} \sum_{i=1}^nw_{i}^2$ is a [variance proxy](concentration-inequalities.llms.md#def-variance-proxy) of $M_{n}$, and the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the martingale rises by at least $t$ is small:
>
> $${\Pr\mathopen{}\left(M_{n} - M_{0} \ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{2 t^2}{\sum_{i=1}^nw_{i}^2}\right\}\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. By [Equation 1](#eq-martingale), the [conditional expectation of](https://morrison-lab.github.io/pds/expectation.html#def-cond-expectation) $D_{i}$ given $X_1, \ldots, X_{i- 1}$ is $0$. We apply [the variance proxy of a bounded variable](concentration-inequalities.llms.md#thm-bounded-variance-proxy) to the [conditional distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-distribution) of $D_{i}$:
>
> $${{\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda D_{i}\right\}\mathclose{}} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} \le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 w_{i}^2}{8}\right\}\mathclose{}}.
> \tag{3}$$
>
> By [Equation 1](#eq-martingale) and the [law of iterated expectations](https://morrison-lab.github.io/pds/fubini-tonelli.html#thm-lie), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $M_{n}$ is the constant $M_{0}$. We can subtract the constant $M_{0}$ from every term, so let $M_{0} = 0$. Given $X_1, \ldots, X_{n- 1}$, the number $M_{n- 1}$ is a constant. We use the law of iterated expectations, then move this constant out of the inner mean, then use [Equation 3](#eq-azuma-one-step):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda M_{n}\right\}\mathclose{}}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda M_{n- 1}\right\}\mathclose{}} \, {\operatorname{exp}\mathopen{}\left\{\lambda D_{n}\right\}\mathclose{}} \mid X_1, \ldots, X_{n- 1}\right]\mathclose{}}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda M_{n- 1}\right\}\mathclose{}} \, {{\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda D_{n}\right\}\mathclose{}} \mid X_1, \ldots, X_{n- 1}\right]\mathclose{}}}\right]\mathclose{}} \\
> &\le {\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2 w_{n}^2}{8}\right\}\mathclose{}} \, {\mathbb{E}\mathopen{}\left[{\operatorname{exp}\mathopen{}\left\{\lambda M_{n- 1}\right\}\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{4}$$
>
> We repeat this step for $n- 1, \ldots, 1$. The result is ${\operatorname{exp}\mathopen{}\left\{\frac{\lambda^2}{8} \sum_{i=1}^nw_{i}^2\right\}\mathclose{}}$, so $\frac{1}{4} \sum_{i=1}^nw_{i}^2$ is a [variance proxy](concentration-inequalities.llms.md#def-variance-proxy). Then [the tail bound for a sub-Gaussian variable](concentration-inequalities.llms.md#thm-sub-gaussian-tail) gives [Equation 2](#eq-azuma).

> **NOTE:**
>
> **Example 2 (The chance of large winnings)** In [Example 1](#exm-martingale), each difference is between $-1$ and $1$ for every allowed stake. So $w_{i} = 2$. After $n= 100$ flips,
>
> $${\Pr\mathopen{}\left(M_{100} \ge 25\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{2 \times 25^2}{100 \times 2^2}\right\}\mathclose{}} = \text{e}^{-3.125} \approx 0.044.
> \tag{5}$$
>
> The [corollary for a sample mean](concentration-inequalities.llms.md#cor-sub-gaussian-mean) gives the same number for one side if every stake is $1$. Stakes that depend on earlier flips do not make the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) larger.
>
> For winnings of at least $t$ or at most $-t$ after $i$ flips, the two upper bounds add to $2 \, {\operatorname{exp}\mathopen{}\left\{-t^2 / (2 i)\right\}\mathclose{}}$. This number is $0.05$ for $t= \sqrt{2 i{\ln\mathopen{}\left(40\right)\mathclose{}}}$, which is about $27.2$ for $100$ flips. [Figure 2](#fig-azuma) shows this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) with $30$ games that use the rule in [Figure 1](#fig-martingale).
>
> Show code
>
> ``` downlit
> # winnings when each stake depends on the flip before
> set.seed(20261225)
> n_flips <- 100
> n_games <- 30
> play_game <- function(n_flips) {
>   signs <- sample(x = c(-1, 1), size = n_flips, replace = TRUE)
>   previous_signs <- c(-1, signs[-n_flips])
>   stakes <- ifelse(previous_signs == -1, 1, 0.5)
>   cumsum(c(0, stakes * signs))
> }
> winnings <- replicate(n = n_games, expr = play_game(n_flips))
> flip_index <- 0:n_flips
> half_width <- sqrt(2 * flip_index * log(2 / 0.05))
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = flip_index,
>   y = winnings,
>   type = "l",
>   lty = 1,
>   col = "gray60",
>   ylim = c(-30, 30),
>   xlab = "Number of flips",
>   ylab = "Winnings"
> )
> matlines(
>   x = flip_index,
>   y = cbind(-half_width, half_width),
>   lwd = 2,
>   lty = 2,
>   col = "#0072B2"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = c(1, 2),
>   lty = c(1, 2),
>   col = c("gray60", "#0072B2"),
>   legend = c("simulated games", "95% bounds")
> )
> par(old_par)
> ```
>
> [![](bounded-differences_files/figure-html/azuma-1.svg)](bounded-differences_files/figure-html/azuma-1.svg "Figure 2: Winnings in 30 simulated games of 100 flips of a fair coin. The stake is 1 after a lost flip and \tfrac{1}{2} after a won flip. The dashed curves are \pm \sqrt{2 i{\ln\mathopen{}\left(40\right)\mathclose{}}} after i flips. At each i, the probability that the winnings are outside the curves is at most 0.05.")
>
> Figure 2: Winnings in $30$ simulated games of $100$ flips of a fair coin. The stake is $1$ after a lost flip and $\tfrac{1}{2}$ after a won flip. The dashed curves are $\pm \sqrt{2 i{\ln\mathopen{}\left(40\right)\mathclose{}}}$ after $i$ flips. At each $i$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the winnings are outside the curves is at most $0.05$.

# 2 Functions with bounded differences

> **NOTE:**
>
> **Definition 2 (Bounded differences)**  
>
> Let $g$ be a function of $n$ variables, and let $c_{1}, \ldots, c_{n}$ be positive numbers. The function $g$ has **bounded differences** with [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $c_{1}, \ldots, c_{n}$ if a change in variable $i$ alone changes the value of $g$ by at most $c_{i}$. For each $i$ and all values of the variables,
>
> $$\mathopen{}\left|{g\mathopen{}\left(\ldots, x_{i- 1}, x_{i}, x_{i+ 1}, \ldots\right)\mathclose{}} - {g\mathopen{}\left(\ldots, x_{i- 1}, x'_{i}, x_{i+ 1}, \ldots\right)\mathclose{}}\right|\mathclose{} \le c_{i}. \tag{6}$$

> **NOTE:**
>
> **Example 3 (A sample mean and a number of distinct values)**  
>
> - The [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of $n$ numbers between $0$ and $1$ has [bounded differences](#def-bounded-differences) with [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $1 / n$.
> - The number of distinct values among $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) has bounded differences with bounds $1$. If one observation changes, at most one value disappears and at most one new value appears.

> **NOTE:**
>
> **Theorem 2 (McDiarmid’s inequality: a function with bounded differences is close to its mean)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and let $g$ have [bounded differences](#def-bounded-differences) with [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $c_{1}, \ldots, c_{n}$. Let $Y= {g\mathopen{}\left(X_1, \ldots, X_{n}\right)\mathclose{}}$. Let $t$ be a positive number. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $Y$ is at least $t$ above its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is small:
>
> $${\Pr\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \ge t\right)\mathclose{}} \le {\operatorname{exp}\mathopen{}\left\{-\frac{2 t^2}{\sum_{i=1}^nc_{i}^2}\right\}\mathclose{}}.
> \tag{7}$$
>
> The probability that $Y- {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \le -t$ has the same [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).

> **NOTE:**
>
> *Proof*. Two values of $g$ differ by at most $\sum_{i=1}^nc_{i}$, so $Y$ has a finite [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation).
>
> Let $M_{0} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ and $M_{i} = {{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_{i}\right]\mathclose{}}}$. Then $M_{n} = Y$. By the [law of iterated expectations given other variables](https://morrison-lab.github.io/pds/fubini-tonelli.html#thm-conditional-lie), this [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) is a [martingale](#def-martingale).
>
> Fix the values of $X_1, \ldots, X_{i- 1}$. The later variables are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $X_{i}$, so $M_{i}$ is a function of the value $x$ of $X_{i}$:
>
> $$g_{i}(x) = {\mathbb{E}\mathopen{}\left[{g\mathopen{}\left(X_1, \ldots, X_{i- 1}, x, X_{i+ 1}, \ldots, X_{n}\right)\mathclose{}}\right]\mathclose{}},
> \tag{8}$$
>
> where the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is over $X_{i+ 1}, \ldots, X_{n}$. A change in $x$ changes $g$ by at most $c_{i}$, so it changes the mean by at most $c_{i}$. So the values of $D_{i} = M_{i} - M_{i- 1}$ are in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of width $c_{i}$. Then [Theorem 1](#thm-azuma) gives [Equation 7](#eq-mcdiarmid).
>
> The function $-g$ has the same [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), which gives the second [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition).

> **NOTE:**
>
> **Corollary 1 (The entropy of the sample fractions is close to its mean)** Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from one [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) on a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set). Let $\hat{\mathbb{H}}$ be the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), in [nats](entropy.llms.md#def-nat), of the [sample fractions](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of the values. Let $t$ be a positive number. By [Theorem 2](#thm-bounded-differences), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the entropy of the sample fractions differs from its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) by at least $t$ is small:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|\hat{\mathbb{H}} - {\mathbb{E}\mathopen{}\left[\hat{\mathbb{H}}\right]\mathclose{}}\right|\mathclose{} \ge t\right)\mathclose{}} \le 2 \, {\operatorname{exp}\mathopen{}\left\{-\frac{2 nt^2}{\mathopen{}\left(1 + {\ln\mathopen{}\left(n\right)\mathclose{}}\right)\mathclose{}^2}\right\}\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. In this proof, $g$ is a function of one count. A value with count $k$ adds ${g\mathopen{}\left(k\right)\mathclose{}} = -\frac{k}{n} {\ln\mathopen{}\left(\frac{k}{n}\right)\mathclose{}}$ to the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), where ${g\mathopen{}\left(0\right)\mathclose{}} = 0$. Suppose that one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) changes from one value to another. One count goes from $k$ to $k- 1$, and another count goes from $j$ to $j+ 1$. So the entropy changes by
>
> $$\mathopen{}\left({g\mathopen{}\left(j+ 1\right)\mathclose{}} - {g\mathopen{}\left(j\right)\mathclose{}}\right)\mathclose{} - \mathopen{}\left({g\mathopen{}\left(k\right)\mathclose{}} - {g\mathopen{}\left(k- 1\right)\mathclose{}}\right)\mathclose{}.
> \tag{10}$$
>
> The function $g$ is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave), so its steps ${g\mathopen{}\left(k\right)\mathclose{}} - {g\mathopen{}\left(k- 1\right)\mathclose{}}$ get smaller as $k$ grows. The first step is ${g\mathopen{}\left(1\right)\mathclose{}} - {g\mathopen{}\left(0\right)\mathclose{}} = \frac{{\ln\mathopen{}\left(n\right)\mathclose{}}}{n}$. The last step, for $n\ge 2$, is
>
> $${g\mathopen{}\left(n\right)\mathclose{}} - {g\mathopen{}\left(n- 1\right)\mathclose{}}
> = -\frac{n- 1}{n} {\ln\mathopen{}\left(\frac{n}{n- 1}\right)\mathclose{}}
> \ge -\frac{n- 1}{n} \times\frac{1}{n- 1}
> = -\frac{1}{n},
> \tag{11}$$
>
> by the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) ${\ln\mathopen{}\left(1 + x\right)\mathclose{}} \le x$ for positive numbers. So two steps differ by at most $\frac{1 + {\ln\mathopen{}\left(n\right)\mathclose{}}}{n}$. The entropy has [bounded differences](#def-bounded-differences) with this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for each observation. The sum of the [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the $n$ bounds is $\mathopen{}\left(1 + {\ln\mathopen{}\left(n\right)\mathclose{}}\right)\mathclose{}^2 / n$. We apply [Theorem 2](#thm-bounded-differences) and add the [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for the two sides. For $n= 1$ the entropy is always $0$.

> **NOTE:**
>
> **Example 4 (The entropy of Wolf’s die)**  
>
> Wolf threw a die $20{,}000$ times. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [fractions of the six faces](maximum-entropy.llms.md#exm-wolf-die) is $1.785$ [nats](entropy.llms.md#def-nat). By [Corollary 1](#cor-entropy-concentration) with the right side equal to $0.05$, an entropy from $20{,}000$ throws is within
>
> $$\mathopen{}\left(1 + {\ln\mathopen{}\left(20000\right)\mathclose{}}\right)\mathclose{} \sqrt{\frac{{\ln\mathopen{}\left(40\right)\mathclose{}}}{40000}} \approx 0.105
> \tag{12}$$
>
> of its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$.
>
> This number does not use the number of faces or their probabilities. It is large for a die. We simulated $10{,}000$ sets of $20{,}000$ throws, with the fractions of Wolf’s die as the probabilities. Of the $10{,}000$ entropies, $95\%$ were within $0.0016$ of their mean. The [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is more useful when we do not know how many values the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) can take.
>
> The inequality compares the entropy of the [sample fractions](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) with its own mean. The mean of each fraction is the true probability. So the mean of the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) entropy is at most the entropy of the true [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), by [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#cor-jensen-expectation-concave) for each face: the entropy is a sum with one term for each face, and each term is a [concave function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) of the fraction of that face, which is between $0$ and $1$.

# 3 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). Section 4.2 of Duchi ([2026](#ref-duchi2026information)) contains most of these results. [Theorem 1](#thm-azuma) is a special case of its [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 4.2.4, and [Theorem 2](#thm-bounded-differences) has the number 4.2.6 there. McDiarmid ([1989](#ref-mcdiarmid1989method)) gives many uses of [Theorem 2](#thm-bounded-differences). Paninski ([2003](#ref-paninski2003estimation)) applies [bounded differences](#def-bounded-differences) to the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [sample fractions](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion).

> **NOTE:**
>
> **Exercise 1 (The mean number of distinct birthdays)** There are $100$ students in a room. Suppose that birthdays are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) and uniform on $365$ days. Let $Y$ be the number of distinct birthdays in the room.
>
> Find the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $Y$.

> **NOTE:**
>
> *Solution 1*. Birthdays are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so a given day is the birthday of nobody with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathopen{}\left(364 / 365\right)\mathclose{}^{100} \approx 0.760$. The number $Y$ is a sum of $365$ [indicators](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator), one for each day that is the birthday of somebody. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the sum is the sum of their probabilities:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 365 \times\mathopen{}\left(1 - \mathopen{}\left(364 / 365\right)\mathclose{}^{100}\right)\mathclose{} \approx 87.6.
> \tag{13}$$

> **NOTE:**
>
> **Exercise 2 (An interval for the number of distinct birthdays)** Let $Y$ be the number of distinct birthdays in the room of [Exercise 1](#exr-distinct-values).
>
> Find a number $t$ for which [Theorem 2](#thm-bounded-differences) guarantees that $Y$ is within $t$ of its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.95$.

> **NOTE:**
>
> *Solution 2*. By [Example 3](#exm-bounded-differences), each [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is $1$ and the sum of their [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is $100$. The two sides together have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2 \, {\operatorname{exp}\mathopen{}\left\{-2 t^2 / 100\right\}\mathclose{}}$. This [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) is $0.05$ for
>
> $$t= \sqrt{50 {\ln\mathopen{}\left(40\right)\mathclose{}}} \approx 13.6.
> \tag{14}$$

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 4.2](#ref-duchi2026information)): [martingales](bounded-differences.llms.md#def-martingale) and [bounded differences](bounded-differences.llms.md#def-bounded-differences). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - McDiarmid ([1989](#ref-mcdiarmid1989method)): a survey of the uses of [bounded differences](bounded-differences.llms.md#def-bounded-differences).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

McDiarmid, Colin. 1989. “On the Method of Bounded Differences.” In *Surveys in Combinatorics, 1989*. Cambridge University Press. <https://doi.org/10.1017/CBO9781107359949.008>.

Paninski, Liam. 2003. “Estimation of Entropy and Mutual Information.” *Neural Computation* 15 (6): 1191–253. <https://doi.org/10.1162/089976603321780272>.

Back to top
