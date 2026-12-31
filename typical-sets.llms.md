# Typical sets and the asymptotic equipartition property

Code

Published

Last modified: 2026-12-31 02:04:39 (PST)

Flip a coin $100$ times. There are $2^{100}$ possible [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of heads and tails. If the coin is biased, almost all of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is on a tiny fraction of them. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of one flip tells us roughly how many are in this fraction, so it also tells us how many [bits](entropy.llms.md#def-bit) we need to store each flip of a long sequence. All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page have base $2$, so entropies and [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) are in bits.

# 1 The average surprisal of a sequence

> **NOTE:**
>
> **Definition 1 (Average surprisal of a sequence)**  
>
> Let $p$ be a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), and let $x_1, \ldots, x_n$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with $p(x_i) > 0$ for every $i$. The **average surprisal** of the sequence is the average of the [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of its values:
>
> $${\bar{\mathbb{s}}}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^{n} {\mathbb{s}\mathopen{}\left(x_i\right)\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Ten flips of a biased coin)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of heads is $-\log_2 0.9 \approx 0.152$ [bits](entropy.llms.md#def-bit), and the surprisal of tails is $-\log_2 0.1 \approx 3.322$ bits. Suppose that ten flips show $8$ heads and $2$ tails. The [average surprisal](#def-average-surprisal) of the ten flips is
>
> $$\frac{8 \times 0.152 + 2 \times 3.322}{10} \approx 0.786 \text{ bits}.
> \tag{2}$$
>
> The order of the flips does not matter.

> **NOTE:**
>
> **Lemma 1 (The average surprisal determines the probability of a sequence)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) with [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$, and let $x_1, \ldots, x_n$ be [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with positive [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p(x_i) > 0$. With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm),
>
> $${\Pr\mathopen{}\left(X_1 = x_1, \ldots, X_{n} = x_{n}\right)\mathclose{}} = 2^{-n\, {\bar{\mathbb{s}}}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}},
> \tag{3}$$
>
> where ${\bar{\mathbb{s}}}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}$ is the [average surprisal](#def-average-surprisal) of the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence).

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\Pr\mathopen{}\left(X_1 = x_1, \ldots, X_{n} = x_{n}\right)\mathclose{}}
> &= \prod_{i=1}^{n} p(x_i) && \text{(independence)} \\
> &= \prod_{i=1}^{n} 2^{-{\mathbb{s}\mathopen{}\left(x_i\right)\mathclose{}}} && \text{(definition of surprisal)} \\
> &= 2^{-\sum_{i=1}^{n} {\mathbb{s}\mathopen{}\left(x_i\right)\mathclose{}}} && \text{(product of powers)} \\
> &= 2^{-n\, {\bar{\mathbb{s}}}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}} && \text{(definition of average surprisal)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (Probability of one sequence of ten flips)**  
>
> Take one [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of ten flips with $8$ heads and $2$ tails in a given order. In [Example 1](#exm-average-surprisal) it has [average surprisal](#def-average-surprisal) $0.786$ [bits](entropy.llms.md#def-bit). By [Lemma 1](#lem-sequence-probability), its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is about $2^{-7.86} \approx 0.0043$. A direct calculation gives the same number: $0.9^8 \times 0.1^2 \approx 0.0043$.
>
> There are ${\binom{10}{2}} = 45$ such sequences, so the probability of $8$ heads and $2$ tails in any order is about $45 \times 0.0043 \approx 0.19$.

> **NOTE:**
>
> **Theorem 1 (The average surprisal converges to the entropy (asymptotic equipartition property))**  
>
> Let $X_1, X_2, \ldots$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ be the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of one of them. Their [average surprisal](#def-average-surprisal) [converges in probability](https://morrison-lab.github.io/pds/limit-theorems.html#def-convergence-in-probability) to the entropy:
>
> $${\bar{\mathbb{s}}}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \overset{\scriptstyle p}{\longrightarrow}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> *Proof*. The [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) ${\mathbb{s}\mathopen{}\left(X_1\right)\mathclose{}}, {\mathbb{s}\mathopen{}\left(X_2\right)\mathclose{}}, \ldots$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid), because each one is the same function of its own $X_i$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of each one is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, because [entropy is expected surprisal](entropy.llms.md#rem-entropy-expected-surprisal). Each one has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), so its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).
>
> If the variance is positive, the claim follows from the [weak law of large numbers](https://morrison-lab.github.io/pds/limit-theorems.html#thm-wlln), applied to the surprisals. If the variance is zero, every surprisal equals ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, and so does their average.

> **NOTE:**
>
> **Example 3 (Average surprisal of many flips)** The coin in [Example 1](#exm-average-surprisal) has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $0.9 \times 0.152 + 0.1 \times 3.322 \approx 0.469$ [bits](entropy.llms.md#def-bit). [Figure 1](#fig-asymptotic-equipartition) simulates eight people who each flip this coin $5000$ times. After a few flips, their [average surprisals](#def-average-surprisal) differ a lot. After thousands of flips, all eight are close to the entropy, as [Theorem 1](#thm-asymptotic-equipartition) says.
>
> Show code
>
> ``` downlit
> # running average surprisal of simulated flips of a biased coin
> set.seed(1)
> heads_prob <- 0.9
> n_flips <- 5000
> n_people <- 8
> face_probs <- c(heads_prob, 1 - heads_prob)
> entropy <- -sum(face_probs * log2(face_probs))
> is_heads <- matrix(runif(n_flips * n_people) < heads_prob, nrow = n_flips)
> surprisals <- ifelse(is_heads, -log2(heads_prob), -log2(1 - heads_prob))
> running_average <- apply(surprisals, 2, cumsum) / seq_len(n_flips)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = seq_len(n_flips),
>   y = running_average,
>   type = "l",
>   lty = 1,
>   col = "#0072B2",
>   log = "x",
>   xaxt = "n",
>   xlab = "Number of flips",
>   ylab = "Average surprisal (bits)"
> )
> axis(side = 1, at = c(1, 10, 100, 1000, 5000))
> abline(h = entropy, lwd = 3, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = c(1, 3),
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("one person", "entropy")
> )
> par(old_par)
> ```
>
> [![Average surprisal in bits against the number of flips, from 1 to 5000, on a logarithmic horizontal axis. Eight thin blue lines, one per person, all begin at 0.15, and some jump above 1 within the first ten flips. They draw together as the number of flips grows. At 5000 flips all eight are within about 0.03 of a dashed horizontal line at 0.469, the entropy.](typical-sets_files/figure-html/asymptotic-equipartition-1.svg)](typical-sets_files/figure-html/asymptotic-equipartition-1.svg "Figure 1: Average surprisal of the first flips of a coin that shows heads with probability 0.9, for eight simulated people.")
>
> Figure 1: [Average surprisal](#def-average-surprisal) of the first flips of a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, for eight simulated people.

# 2 The typical set

> **NOTE:**
>
> **Definition 2 (Typical set)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$ and [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $\varepsilon$ be a positive number. The **typical set** $T_{n, \varepsilon}$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) whose [average surprisal](#def-average-surprisal) is within $\varepsilon$ of the entropy ([Wikipedia contributors 2026b](#ref-wikipedia_typical_set)):
>
> $$T_{n, \varepsilon} \stackrel{\text{def}}{=}{\mathopen{}\left\{\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} : {\bar{\mathbb{s}}}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} \in \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon, \, {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right]\mathclose{}\right\}\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> **Example 4 (Typical sequences of 100 flips)**  
>
> Flip the coin in [Example 1](#exm-average-surprisal) $100$ times, and let $\varepsilon= 0.1$ [bits](entropy.llms.md#def-bit). If $t$ of the flips are tails, the [average surprisal](#def-average-surprisal) is $0.152 + 0.0317 t$. It is within $0.1$ of the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), $0.469$, when $t$ is from $7$ to $13$. So the [typical set](#def-typical-set) holds the [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) with $7$ to $13$ tails, as [Figure 2](#fig-typical-set) shows.
>
> Show code
>
> ``` downlit
> # average surprisal of 100 flips by the number of tails
> heads_prob <- 0.9
> n_flips <- 100
> tolerance <- 0.1
> face_probs <- c(heads_prob, 1 - heads_prob)
> entropy <- -sum(face_probs * log2(face_probs))
> n_tails <- 0:30
> total_surprisal <- (n_tails - n_flips) * log2(heads_prob) -
>   n_tails * log2(1 - heads_prob)
> average_surprisal <- total_surprisal / n_flips
> is_typical <- abs(average_surprisal - entropy) <= tolerance
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = n_tails,
>   y = average_surprisal,
>   type = "n",
>   xlab = "Number of tails in 100 flips",
>   ylab = "Average surprisal (bits)"
> )
> rect(
>   xleft = -2,
>   ybottom = entropy - tolerance,
>   xright = 32,
>   ytop = entropy + tolerance,
>   col = "gray88",
>   border = NA
> )
> abline(h = entropy, lwd = 2, lty = 2, col = "#D55E00")
> points(
>   x = n_tails,
>   y = average_surprisal,
>   pch = ifelse(is_typical, 19, 1),
>   col = "#0072B2"
> )
> box()
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(19, 1, NA),
>   lty = c(NA, NA, 2),
>   lwd = c(NA, NA, 2),
>   col = c("#0072B2", "#0072B2", "#D55E00"),
>   legend = c("in the typical set", "not in it", "entropy"),
>   text.width = 1.15 * strwidth("in the typical set")
> )
> par(old_par)
> ```
>
> [![Average surprisal in bits against the number of tails in 100 flips, from 0 to 30. The points lie on a rising straight line, from 0.15 at no tails to about 1.1 at 30 tails. A gray horizontal band from 0.369 to 0.569 surrounds a dashed line at the entropy, 0.469. The points for 7 to 13 tails are filled and lie in the band. The other points are hollow and lie outside it.](typical-sets_files/figure-html/typical-set-1.svg)](typical-sets_files/figure-html/typical-set-1.svg "Figure 2: Average surprisal of 100 flips. The gray band is the entropy plus or minus 0.1.")
>
> Figure 2: [Average surprisal](#def-average-surprisal) of $100$ flips. The gray band is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) plus or minus $0.1$.

> **NOTE:**
>
> **Lemma 2 (Every typical sequence has a probability near** $2^{-n{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}$)  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit), and let $\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}$ be in the [typical set](#def-typical-set) $T_{n, \varepsilon}$. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) around $2^{-n{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}$:
>
> $${\Pr\mathopen{}\left(X_1 = x_1, \ldots, X_{n} = x_{n}\right)\mathclose{}} \in \mathopen{}\left[2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}, \, 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}}\right]\mathclose{}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. By [Definition 2](#def-typical-set), the [average surprisal](#def-average-surprisal) of the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is in $\mathopen{}\left[{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon, \, {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right]\mathclose{}$. By [Lemma 1](#lem-sequence-probability), its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is $2$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $-n$ times the average surprisal. This power decreases as the average surprisal increases, so the ends of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) change places.

> **NOTE:**
>
> **Example 5 (“Near” is meant in the exponent)**  
>
> For the $100$ flips in [Example 4](#exm-typical-set), [Lemma 2](#lem-typical-sequence-probability) puts the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of each typical [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) between $2^{-56.9}$ and $2^{-36.9}$. These numbers are not close to each other. A sequence with $7$ tails is $9^6 = 531{,}441$ times as probable as a sequence with $13$ tails, and both are typical. What is near its target is the [average surprisal](#def-average-surprisal): it is $0.374$ [bits](entropy.llms.md#def-bit) for $7$ tails and $0.564$ bits for $13$ tails, and both are within $0.1$ bits of the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), $0.469$ bits. Equipartition is division into equal parts, and the name describes equality only in this sense ([MacKay 2003, sec. 4.6](#ref-mackay2003information)).

> **NOTE:**
>
> **Theorem 2 (Long sequences are probably typical)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let $\sigma^2$ be the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of one of them. For every positive number $\varepsilon$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is in the [typical set](#def-typical-set) is
>
> $${\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in T_{n, \varepsilon}\right)\mathclose{}} \ge 1 - \frac{\sigma^2}{n\varepsilon^2}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. If $\sigma^2= 0$, the [average surprisal](#def-average-surprisal) equals the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, so the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is in the [typical set](#def-typical-set) with probability $1$.
>
> Let $\sigma^2> 0$. The [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $X_1, \ldots, X_n$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$. Let $D = \mathopen{}\left|{\bar{\mathbb{s}}}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}\right|\mathclose{}$ be the [distance](https://morrison-lab.github.io/mds/algebra-basics.html#rem-absolute-value-distance) from their average to the mean. Then
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in T_{n, \varepsilon}\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(D \le \varepsilon\right)\mathclose{}} && \text{(definition of the typical set)} \\
> &= 1 - {\Pr\mathopen{}\left(D > \varepsilon\right)\mathclose{}} && \text{(complement)} \\
> &\ge 1 - {\Pr\mathopen{}\left(D \ge \varepsilon\right)\mathclose{}} && \text{(a larger event)} \\
> &\ge 1 - \frac{\sigma^2}{n\varepsilon^2}. && \text{(Chebyshev's inequality)}
> \end{aligned}
> \tag{9}$$
>
> The last step is [Chebyshev’s inequality for a sample mean](https://morrison-lab.github.io/pds/limit-theorems.html#thm-chebyshev-sample-mean).

> **NOTE:**
>
> **Example 6 (True probability of typical flips)** For the coin in [Example 1](#exm-average-surprisal), the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of one flip is $0.9 \times 0.1 \times (3.322 - 0.152)^2 \approx 0.904$. [Figure 3](#fig-typical-set-probability) compares the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Theorem 2](#thm-typical-set-probability) with the true [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the [typical set](#def-typical-set), for $\varepsilon= 0.1$ [bits](entropy.llms.md#def-bit). With $100$ flips, the true probability is $0.76$ and the lower bound is only $0.10$. With $1000$ flips, the true probability is $0.999$ and the lower bound is $0.91$. Both approach $1$.
>
> Show code
>
> ``` downlit
> # exact probability of the typical set and its Chebyshev bound
> heads_prob <- 0.9
> tolerance <- 0.1
> surprisal_gap <- log2(heads_prob / (1 - heads_prob))
> surprisal_variance <- heads_prob * (1 - heads_prob) * surprisal_gap^2
> typical_probability <- function(n_flips) {
>   n_tails <- 0:n_flips
>   distance <- abs(n_tails / n_flips - (1 - heads_prob)) * surprisal_gap
>   tail_probs <- dbinom(n_tails, size = n_flips, prob = 1 - heads_prob)
>   sum(tail_probs[distance <= tolerance])
> }
> flip_counts <- c(20, 30, 50, 70, 100, 150, 200, 300, 500, 700, 1000, 2000, 5000)
> exact <- vapply(flip_counts, typical_probability, numeric(1))
> curve_counts <- exp(seq(log(20), log(5000), length.out = 400))
> lower_bound <- pmax(0, 1 - surprisal_variance / (curve_counts * tolerance^2))
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = flip_counts,
>   y = exact,
>   pch = 19,
>   col = "#0072B2",
>   log = "x",
>   xaxt = "n",
>   ylim = c(0, 1),
>   xlab = "Number of flips",
>   ylab = "Probability"
> )
> axis(side = 1, at = c(20, 100, 500, 1000, 5000))
> lines(x = curve_counts, y = lower_bound, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(19, NA),
>   lty = c(NA, 2),
>   lwd = c(NA, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("true probability", "lower bound"),
>   text.width = 1.15 * strwidth("true probability")
> )
> par(old_par)
> ```
>
> [![Probability against the number of flips, from 20 to 5000, on a logarithmic horizontal axis. Blue dots for the true probability rise unevenly from about 0.3 at 20 flips to 0.76 at 100 and almost 1 at 1000. An orange dashed curve for the lower bound is 0 until about 90 flips, then rises to 0.91 at 1000 and 0.98 at 5000. The dots are above the curve everywhere.](typical-sets_files/figure-html/typical-set-probability-1.svg)](typical-sets_files/figure-html/typical-set-probability-1.svg "Figure 3: Probability that the average surprisal of the flips is within 0.1 bits of the entropy, and its lower bound.")
>
> Figure 3: [Probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [average surprisal](#def-average-surprisal) of the flips is within $0.1$ [bits](entropy.llms.md#def-bit) of the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), and its [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).

> **NOTE:**
>
> **Theorem 3 (The typical set has at most** $2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}$ sequences)  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit). The [number of elements](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-cardinality) of its [typical set](#def-typical-set) $T_{n, \varepsilon}$ is
>
> $${\mathopen{}\left|T_{n, \varepsilon}\right|\mathclose{}} \le 2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) copies of $X$. [Probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) add up to at most $1$, and [Lemma 2](#lem-typical-sequence-probability) gives a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the probability of each typical [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence):
>
> $$\begin{aligned}
> 1
> &\ge \sum_{\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} \in T_{n, \varepsilon}} {\Pr\mathopen{}\left(X_1 = x_1, \ldots, X_{n} = x_{n}\right)\mathclose{}} && \text{(total probability is 1)} \\
> &\ge \sum_{\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} \in T_{n, \varepsilon}} 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}} && \text{(lower bound for each term)} \\
> &= {\mathopen{}\left|T_{n, \varepsilon}\right|\mathclose{}} \, 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}. && \text{(equal terms)}
> \end{aligned}
> \tag{11}$$
>
> Dividing both sides by $2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}$ gives [Equation 10](#eq-typical-set-size).

> **NOTE:**
>
> **Example 7 (A small set with most of the probability)**  
>
> There are $2^{100}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $100$ flips. The [typical set](#def-typical-set) in [Example 4](#exm-typical-set) holds those with $7$ to $13$ tails, and there are
>
> $$\sum_{t = 7}^{13} {\binom{100}{t}} \approx 2^{52.9}
> \tag{12}$$
>
> of them. [Theorem 3](#thm-typical-set-size) allows at most $2^{56.9}$. So the typical set is about $2^{-47}$ of all the sequences, less than one in a hundred trillion. The $100$ flips are still in it with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.76$, by the calculation in [Example 6](#exm-typical-set-probability).

> **NOTE:**
>
> *Remark 1* (The perplexity is an effective number of values).
>
> A variable with $K$ equally likely [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) has $K^{n}$ equally likely [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of length $n$. For any variable with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, long sequences are probably in a [typical set](#def-typical-set) of about $2^{n{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}} = \mathopen{}\left(2^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}\right)\mathclose{}^{n}$ sequences, all with [average surprisal](#def-average-surprisal) near ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$. So the variable behaves like one with $2^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}$ equally likely values. This number is its [perplexity](entropy.llms.md#def-perplexity). The coin in [Example 1](#exm-average-surprisal) has two values and perplexity $2^{0.469} \approx 1.38$.

# 3 Codes with one length

> **NOTE:**
>
> **Definition 3 (Fixed-length code)**  
>
> A **fixed-length code** with length $\ell$ assigns different [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $\ell$ binary digits to the [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) in some [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $B$ ([Wikipedia contributors 2026a](#ref-wikipedia_prefix_code)). There are $2^{\ell}$ such strings, so $B$ has at most $2^{\ell}$ sequences:
>
> $${\mathopen{}\left|B\right|\mathclose{}} \le 2^{\ell}.
> \tag{13}$$
>
> A fixed-length code fails for a sequence that is not in $B$.

> **NOTE:**
>
> **Example 8 (Three flips in two binary digits)**  
>
> This [fixed-length code](#def-fixed-length-code) stores three flips of the coin in [Example 1](#exm-average-surprisal) in $\ell= 2$ binary digits:
>
> | Flips               | Digits |
> |:--------------------|:-------|
> | heads, heads, heads | 00     |
> | heads, heads, tails | 01     |
> | heads, tails, heads | 10     |
> | tails, heads, heads | 11     |
>
> Table 1: Binary digits that the [fixed-length code](#def-fixed-length-code) assigns to three flips with at most one tail.
>
> The [code](#def-fixed-length-code) in [Table 1](#tbl-fixed-length-code) fails when two or three of the flips are tails. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of these flips is $3 \times 0.9 \times 0.1^2 + 0.1^3 = 0.028$.

> **NOTE:**
>
> **Theorem 4 (More bits per observation than the entropy are enough)**  
>
> Let $X_1, X_2, \ldots$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) and [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit), and let $r$ be a number larger than the entropy. For every $n$ there is a [fixed-length code](#def-fixed-length-code) with length ${\mathopen{}\left\lceil nr\right\rceil\mathclose{}}$, for some [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $B_{n}$ of [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ values, such that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [code](#def-fixed-length-code) fails tends to $0$:
>
> $$\lim_{n\to \infty} {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \notin B_{n}\right)\mathclose{}} = 0.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Let $\varepsilon= r - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, which is positive, and let $B_{n}$ be the [typical set](#def-typical-set) $T_{n, \varepsilon}$. By [Theorem 3](#thm-typical-set-size),
>
> $$\begin{aligned}
> {\mathopen{}\left|B_{n}\right|\mathclose{}}
> &\le 2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}} && \text{(size of the typical set)} \\
> &= 2^{nr} && \text{(choice of } \varepsilon\text{)} \\
> &\le 2^{{\mathopen{}\left\lceil nr\right\rceil\mathclose{}}}, && \text{(rounding up)}
> \end{aligned}
> \tag{15}$$
>
> so there are enough [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of ${\mathopen{}\left\lceil nr\right\rceil\mathclose{}}$ binary digits for the [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) in $B_{n}$. By [Theorem 2](#thm-typical-set-probability), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}$ is not in $B_{n}$ is at most $\sigma^2/ \mathopen{}\left(n\varepsilon^2\right)\mathclose{}$, where $\sigma^2$ is the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $X_1$. This [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) tends to $0$ as $n$ grows.

> **NOTE:**
>
> **Example 9 (A thousand flips in 570 binary digits)**  
>
> Flip the coin in [Example 1](#exm-average-surprisal) $1000$ times, and let $r = 0.57$. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $0.469$ [bits](entropy.llms.md#def-bit), so [Theorem 4](#thm-fixed-length-enough) applies. The [typical set](#def-typical-set) with $\varepsilon= 0.1$ has at most $2^{569}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), so $570$ binary digits are enough to give each one its own [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string). This [fixed-length code](#def-fixed-length-code) fails with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) about $0.0009$. Storing each flip as one binary digit takes $1000$ digits.

> **NOTE:**
>
> **Theorem 5 (Fewer bits per observation than the entropy are not enough)**  
>
> Let $X_1, X_2, \ldots$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) and [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit), and let $r$ be a positive number smaller than the entropy. For every $n$, take any [fixed-length code](#def-fixed-length-code) with length at most $nr$, for any [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $B_{n}$ of [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ values. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [code](#def-fixed-length-code) fails tends to $1$:
>
> $$\lim_{n\to \infty} {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \notin B_{n}\right)\mathclose{}} = 1.
> \tag{16}$$

> **NOTE:**
>
> *Proof*. The [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $B_{n}$ has at most $2^{nr}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), by [Equation 13](#eq-fixed-length-code). Let $\varepsilon= \mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - r\right)\mathclose{} / 2$, which is positive. Every sequence in $B_{n}$ either is in the [typical set](#def-typical-set) $T_{n, \varepsilon}$ or is not, so
>
> $${\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in B_{n}\right)\mathclose{}}
> \le {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in B_{n} \cap T_{n, \varepsilon}\right)\mathclose{}} + {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \notin T_{n, \varepsilon}\right)\mathclose{}}.
> \tag{17}$$
>
> The second [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) on the right tends to $0$, by [Theorem 2](#thm-typical-set-probability). For the first one,
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in B_{n} \cap T_{n, \varepsilon}\right)\mathclose{}}
> &\le {\mathopen{}\left|B_{n}\right|\mathclose{}} \, 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}} && \text{(each typical sequence)} \\
> &\le 2^{nr} \, 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}} && \text{(size of } B_{n} \text{)} \\
> &= 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - r - \varepsilon\right)\mathclose{}} && \text{(product of powers)} \\
> &= 2^{-n\varepsilon}, && \text{(} {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - r = 2 \varepsilon\text{)}
> \end{aligned}
> \tag{18}$$
>
> which also tends to $0$. The first step uses the largest probability that [Lemma 2](#lem-typical-sequence-probability) allows for a typical sequence. So the probability that $\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}$ is in $B_{n}$ tends to $0$, and the probability that it is not tends to $1$.

> **NOTE:**
>
> **Example 10 (A step at the entropy)** For the coin in [Example 1](#exm-average-surprisal), the best [fixed-length code](#def-fixed-length-code) of length $\ell$ stores the $2^{\ell}$ most probable [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), which are those with the fewest tails. [Figure 4](#fig-fixed-length-code) shows the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that this [code](#def-fixed-length-code) works. For $10$ flips, it rises gradually with the number of binary digits per flip. For $1000$ flips, it is $0.02$ at $0.4$ digits per flip and $0.999$ at $0.55$. As the number of flips grows, the curve approaches a step at the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), $0.469$: [Theorem 5](#thm-fixed-length-too-short) covers the left side of the step, and [Theorem 4](#thm-fixed-length-enough) covers the right side.
>
> Show code
>
> ``` downlit
> # probability that the best fixed-length code can store the flips
> heads_prob <- 0.9
> face_probs <- c(heads_prob, 1 - heads_prob)
> entropy <- -sum(face_probs * log2(face_probs))
> success_probability <- function(code_length, n_flips) {
>   n_tails <- 0:n_flips
>   # work with the share of the 2^code_length strings that each group needs
>   strings_needed <- 2^(lchoose(n_flips, n_tails) / log(2) - code_length)
>   strings_before <- cumsum(c(0, strings_needed[-length(strings_needed)]))
>   share_stored <- pmin(1, pmax(0, 1 - strings_before) / strings_needed)
>   sum(share_stored * dbinom(n_tails, size = n_flips, prob = 1 - heads_prob))
> }
> flip_counts <- c(10, 100, 1000)
> line_colors <- c("#7FB8DA", "#2B83BA", "#08306B")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = NULL,
>   xlim = c(0, 1),
>   ylim = c(0, 1),
>   xlab = "Binary digits per flip",
>   ylab = "Probability that the code works"
> )
> abline(v = entropy, lwd = 2, lty = 2, col = "#D55E00")
> for (i in seq_along(flip_counts)) {
>   n_flips <- flip_counts[[i]]
>   code_lengths <- 0:n_flips
>   success <- vapply(
>     code_lengths,
>     success_probability,
>     numeric(1),
>     n_flips = n_flips
>   )
>   lines(
>     x = code_lengths / n_flips,
>     y = success,
>     lwd = 2.5,
>     col = line_colors[[i]]
>   )
> }
> legend(
>   x = "top",
>   inset = c(0, -0.15),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = c(2.5, 2.5, 2.5, 2),
>   lty = c(1, 1, 1, 2),
>   col = c(line_colors, "#D55E00"),
>   legend = c("10 flips", "100 flips", "1000 flips", "entropy")
> )
> par(old_par)
> ```
>
> [![Probability that the best fixed-length code works, against the number of binary digits per flip, from 0 to 1. The light blue line for 10 flips rises gradually from 0.35 at 0 to 1 at 1. The medium blue line for 100 flips is near 0 up to 0.2, crosses 0.5 at about 0.43, and is near 1 from 0.65 on. The dark blue line for 1000 flips is near 0 up to 0.39 and near 1 from 0.55 on, with a steep rise between them. A vertical dashed line marks the entropy, 0.469.](typical-sets_files/figure-html/fixed-length-code-1.svg)](typical-sets_files/figure-html/fixed-length-code-1.svg "Figure 4: Probability that the best fixed-length code can store the flips of a coin that shows heads with probability 0.9.")
>
> Figure 4: [Probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the best [fixed-length code](#def-fixed-length-code) can store the flips of a coin that shows heads with probability $0.9$.

# 4 Sources and exercises

> **NOTE:**
>
> *Remark 2* (Sources, and other kinds of code). [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 3 of Shannon ([1948](#ref-shannon1948mathematical)) is the [asymptotic equipartition property](#thm-asymptotic-equipartition), proved for more general sources. Cover and Thomas ([2006, sec. 3.1](#ref-cover2006elements) to 3.3) cover most of the results on this page. MacKay ([2003, chap. 4](#ref-mackay2003information)) states [Theorem 4](#thm-fixed-length-enough) and [Theorem 5](#thm-fixed-length-too-short) as one theorem, and draws curves like those in [Figure 4](#fig-fixed-length-code).
>
> A [fixed-length code](#def-fixed-length-code) can fail. The [codes](source-coding.llms.md#def-code) in the [source coding theorem](source-coding.llms.md#thm-source-coding) never fail, but their codewords have different lengths. Both need about as many [bits](entropy.llms.md#def-bit) per [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) as the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

> **NOTE:**
>
> **Exercise 1 (Typical sequences of a uniform variable)**  
>
> Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $K$ [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization).
>
> Which of the $K^{n}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ values are in the [typical set](#def-typical-set) $T_{n, \varepsilon}$?

> **NOTE:**
>
> *Solution 1*.
>
> All of them, for every $\varepsilon> 0$. Each [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 / K$ and so [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) $\log_2 K$. The [average surprisal](#def-average-surprisal) of every [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is therefore $\log_2 K$, and this number is also the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$.

> **NOTE:**
>
> **Exercise 2 (The most probable sequence)**  
>
> Flip the coin in [Example 1](#exm-average-surprisal) $n$ times. The most probable [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of flips is all heads.
>
> For which values of $\varepsilon$ is it in the [typical set](#def-typical-set) $T_{n, \varepsilon}$?

> **NOTE:**
>
> *Solution 2*.
>
> The [average surprisal](#def-average-surprisal) of all heads is $-\log_2 0.9 \approx 0.152$ [bits](entropy.llms.md#def-bit), for every $n$. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is about $0.469$ bits. So all heads is in the [typical set](#def-typical-set) only when $\varepsilon$ is at least the difference, ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log_2 0.9 \approx 0.317$.
>
> For a smaller $\varepsilon$, the typical set leaves out the single most probable [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence). This sequence holds almost none of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability): for $100$ flips, all heads has probability $0.9^{100} \approx 0.00003$.

> **NOTE:**
>
> **Exercise 3 (Flips that make a typical sequence almost certain)** For the coin in [Example 1](#exm-average-surprisal), the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of one flip is about $0.904$.
>
> Find a number of flips $n$ for which [Theorem 2](#thm-typical-set-probability) guarantees that the [typical set](#def-typical-set) with $\varepsilon= 0.1$ has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.99$.

> **NOTE:**
>
> *Solution 3*. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is at least $0.99$ when
>
> $$\frac{0.904}{n\times 0.1^2} \le 0.01.
> \tag{19}$$
>
> Solving for $n$ gives $n\ge 0.904 / 0.0001 = 9040$. Because $0.904$ is rounded, a round number such as $n= 10{,}000$ is a safe answer. The guarantee is cautious: [Example 6](#exm-typical-set-probability) shows that $1000$ flips are already enough.

> **NOTE:**
>
> **Exercise 4 (The typical set is not much smaller than its upper bound)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit). Suppose that $\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}$ is in the [typical set](#def-typical-set) $T_{n, \varepsilon}$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \delta$.
>
> Show from [Lemma 2](#lem-typical-sequence-probability) that the typical set has at least $(1 - \delta) \, 2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence).

> **NOTE:**
>
> *Solution 4*.
>
> $$\begin{aligned}
> 1 - \delta
> &\le {\Pr\mathopen{}\left(\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{} \in T_{n, \varepsilon}\right)\mathclose{}} && \text{(assumption)} \\
> &= \sum_{\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{} \in T_{n, \varepsilon}} {\Pr\mathopen{}\left(X_1 = x_1, \ldots, X_{n} = x_{n}\right)\mathclose{}} && \text{(sum over the sequences)} \\
> &\le {\mathopen{}\left|T_{n, \varepsilon}\right|\mathclose{}} \, 2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}}. && \text{(largest typical probability)}
> \end{aligned}
> \tag{20}$$
>
> Dividing both sides by $2^{-n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}}$ gives the claim. So the size of the [typical set](#def-typical-set) is between $1 - \delta$ times $2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - \varepsilon\right)\mathclose{}}$ and, by [Theorem 3](#thm-typical-set-size), $2^{n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \varepsilon\right)\mathclose{}}$.

# Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 3](#ref-cover2006elements)): [typical sets](typical-sets.llms.md#def-typical-set) and their use to compress messages.
> - MacKay ([2003, secs. 4.3 and 4.4](#ref-mackay2003information)): lossy compression and [typical sets](typical-sets.llms.md#def-typical-set), with many figures.

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Shannon, C. E. 1948. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27 (3): 379–423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>.

Wikipedia contributors. 2026a. *Prefix Code — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Prefix_code>.

Wikipedia contributors. 2026b. *Typical Set — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Typical_set>.

Back to top
