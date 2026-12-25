# Strong data processing inequalities

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 13:08:22 (PST)

[Data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) often reach us with errors. A [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) gives some wrong results, people misremember, and a survey has missing replies. The [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality) says that such errors never add [information](mutual-information.llms.md#def-mutual-information). It does not say how much information is lost. A *strong data processing inequality* does: a noisy [channel](channel-capacity.llms.md#def-channel) multiplies the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) by at most a number that is often less than one. This page finds such a number for every channel, and turns it into a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size. All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so divergences are in [nats](entropy.llms.md#def-nat).

# 1 Distances after a channel

> **NOTE:**
>
> *Remark 1* (Notation for the output of a channel). A [discrete channel](channel-capacity.llms.md#def-channel) $W$ replaces an [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) $x$ by a [random](https://morrison-lab.github.io/pds/notation.html#def-random) output. The output is $y$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${W\mathopen{}\left(y \mid x\right)\mathclose{}}$. When the input has the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$, the [output mass function](f-divergences.llms.md#def-channel-output-mass-function) is ${pW}$:
>
> $${\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(y\right)\mathclose{}} = \sum_{x} {p\mathopen{}\left(x\right)\mathclose{}} \, {W\mathopen{}\left(y \mid x\right)\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (A diagnostic test is a channel)**  
>
> A [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) for a disease has [sensitivity](https://morrison-lab.github.io/sds/classification.html#def-sensitivity) $0.9$ and [specificity](https://morrison-lab.github.io/sds/classification.html#def-specificity) $0.8$. The [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) is $1$ for a person with the disease and $0$ for a person without it, and the output is $1$ for a positive result. So ${W\mathopen{}\left(1 \mid 1\right)\mathclose{}} = 0.9$ and ${W\mathopen{}\left(1 \mid 0\right)\mathclose{}} = 1 - 0.8 = 0.2$.
>
> In one city $10\%$ of the people have the disease, and in another city $30\%$ do. Let $p$ and $q$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of the input in the two cities. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a positive result are
>
> $$\begin{aligned}
> {\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} &= 0.1 \cdot 0.9 + 0.9 \cdot 0.2 = 0.27, \\
> {\mathopen{}\left({qW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} &= 0.3 \cdot 0.9 + 0.7 \cdot 0.2 = 0.41.
> \end{aligned}
> \tag{2}$$
>
> The cities differ by $0.2$ in the disease and by only $0.14$ in the results of the diagnostic test.

> **NOTE:**
>
> **Definition 1 (Contraction coefficient)** The **contraction coefficient** of a [channel](channel-capacity.llms.md#def-channel) $W$, also called its *Dobrushin [coefficient](#def-contraction-coefficient)*, is the largest [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between its output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) for two [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) ([Duchi 2026](#ref-duchi2026information), definition 10.2):
>
> $${\eta\mathopen{}\left(W\right)\mathclose{}} \stackrel{\text{def}}{=}\max_{x, x'} {{d_{\mathrm{TV}}}\mathopen{}\left({W\mathopen{}\left(\cdot \mid x\right)\mathclose{}}, {W\mathopen{}\left(\cdot \mid x'\right)\mathclose{}}\right)\mathclose{}}.
> \tag{3}$$
>
> It is a number from $0$ to $1$. If the largest [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is $0$, then the channel has the same output distribution for every input.

> **NOTE:**
>
> **Example 2 (The coefficients of three channels with two inputs)**  
>
> With two [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) there is only one [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of different inputs.
>
> | [channel](channel-capacity.llms.md#def-channel) | [contraction coefficient](#def-contraction-coefficient) |
> |:---|:---|
> | [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) with [sensitivity](https://morrison-lab.github.io/sds/classification.html#def-sensitivity) $0.9$ and [specificity](https://morrison-lab.github.io/sds/classification.html#def-specificity) $0.8$ | $\mathopen{}\left|0.9 - 0.2\right|\mathclose{} = 0.7$ |
> | [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$ | $\mathopen{}\left|1 - 2 \epsilon\right|\mathclose{}$ |
> | [binary erasure channel](channel-capacity.llms.md#def-binary-erasure-channel) with erasure probability $0.2$ | $0.8$ |
>
> Table 1: Contraction coefficients of three channels.
>
> For a channel with two outputs, the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is the difference between the two probabilities of the output $1$. For the erasure channel, the two output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) both give probability $0.2$ to the erasure symbol, and the other $0.8$ is on different symbols.

> **NOTE:**
>
> **Theorem 1 (A channel multiplies the total variation distance by at most its contraction coefficient)** Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) of a [channel](channel-capacity.llms.md#def-channel) $W$. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is at most the [contraction coefficient](#def-contraction-coefficient) times the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the input distributions:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left({pW}, {qW}\right)\mathclose{}}
> \le {\eta\mathopen{}\left(W\right)\mathclose{}} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{4}$$
>
> If the channel has at least two inputs, then no smaller factor works for every [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of different mass functions.

> **NOTE:**
>
> *Proof*. Let $A$ be a set of outputs, and let ${W\mathopen{}\left(A \mid x\right)\mathclose{}}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the output is in $A$ when the [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) is $x$. Then
>
> $$\sum_{y\in A} \mathopen{}\left({\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(y\right)\mathclose{}} - {\mathopen{}\left({qW}\right)\mathclose{}\mathopen{}\left(y\right)\mathclose{}}\right)\mathclose{}
> = \sum_{x} \mathopen{}\left({p\mathopen{}\left(x\right)\mathclose{}} - {q\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{} {W\mathopen{}\left(A \mid x\right)\mathclose{}}.
> \tag{5}$$
>
> The differences ${p\mathopen{}\left(x\right)\mathclose{}} - {q\mathopen{}\left(x\right)\mathclose{}}$ add to zero, and [their absolute values add to](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) $2 {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. So the positive differences add to ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$, and the negative ones add to $-{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. Therefore the sum in [Equation 5](#eq-tv-contraction-event) is at most
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \mathopen{}\left(\max_{x} {W\mathopen{}\left(A \mid x\right)\mathclose{}} - \min_{x} {W\mathopen{}\left(A \mid x\right)\mathclose{}}\right)\mathclose{}
> \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \, {\eta\mathopen{}\left(W\right)\mathclose{}}.
> \tag{6}$$
>
> The last step holds because the difference between the probabilities of $A$ for two inputs is at most the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between their output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). The same [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) holds after we exchange $p$ and $q$, so it holds for the absolute value of the sum. The total variation distance on the left side of [Equation 4](#eq-tv-contraction) is the largest of these absolute values over all sets $A$.
>
> For the last claim, let $x$ and $x'$ be two different inputs with the largest [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) in [Equation 3](#eq-contraction-coefficient). Let $p$ always give $x$, and let $q$ always give $x'$. The distance between $p$ and $q$ is $1$. The distance between the output distributions is ${\eta\mathopen{}\left(W\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 3 (The diagnostic test in two cities)**  
>
> In [Example 1](#exm-channel-output), the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two cities is $0.2$ for the disease, and the [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) has the [contraction coefficient](#def-contraction-coefficient) $0.7$. [Theorem 1](#thm-tv-contraction) says that the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) for the results is at most $0.7 \cdot 0.2 = 0.14$. The distance is equal to this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound). With two [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input), the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) is always an equality.

> **NOTE:**
>
> **Corollary 1 (Contraction coefficients multiply when channels follow each other)** Let the output of a [channel](channel-capacity.llms.md#def-channel) $W_1$ be the [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) of a second channel $W_2$. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) after both channels is at most the product of their [contraction coefficients](#def-contraction-coefficient) times the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the inputs:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left({\mathopen{}\left({pW_1}\right)\mathclose{}W_2}, {\mathopen{}\left({qW_1}\right)\mathclose{}W_2}\right)\mathclose{}}
> \le {\eta\mathopen{}\left(W_2\right)\mathclose{}} \, {\eta\mathopen{}\left(W_1\right)\mathclose{}} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*. We apply [Theorem 1](#thm-tv-contraction) to the [channel](channel-capacity.llms.md#def-channel) $W_2$ with the [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) ${pW_1}$ and ${qW_1}$, and then to the channel $W_1$.

> **NOTE:**
>
> **Example 4 (A message that passes through many people)** A person hears “yes” or “no” and tells it to the next person. Each person says the wrong word with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. Each person is a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with [contraction coefficient](#def-contraction-coefficient) $1 - 2 \cdot 0.1 = 0.8$. By [Corollary 1](#cor-channels-in-sequence), every person multiplies the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) for “yes” and for “no” by at most $0.8$.
>
> [Figure 1](#fig-channels-in-sequence) shows this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), and the distance from a direct calculation is equal to it. After ten people the distance is $0.8^{10} \approx 0.11$. If both first words are equally likely, then the best [guess](fano-inequality.llms.md#def-guess) of the first word from the last one is wrong with probability $(1 - 0.11) / 2 \approx 0.45$, which is [half of the least total error of a test](testing-two-distributions.llms.md#thm-least-testing-error).
>
> Show code
>
> ``` downlit
> # each row is an input word, and each column is the word that is said
> one_person <- matrix(c(0.9, 0.1, 0.1, 0.9), nrow = 2)
> n_people <- 0:20
> word_probabilities <- diag(2)
> distance <- numeric(length(n_people))
> for (person in seq_along(n_people)) {
>   difference <- word_probabilities[1, ] - word_probabilities[2, ]
>   distance[person] <- sum(abs(difference)) / 2
>   word_probabilities <- word_probabilities %*% one_person
> }
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = n_people,
>   y = distance,
>   pch = 19,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Number of people who passed the message on",
>   ylab = "Total variation distance"
> )
> lines(x = n_people, y = 0.8^n_people, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(19, NA),
>   lty = c(NA, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("direct calculation", "bound: a power of 0.8")
> )
> par(old_par)
> ```
>
> [![](strong-data-processing_files/figure-html/channels-in-sequence-1.svg)](strong-data-processing_files/figure-html/channels-in-sequence-1.svg "Figure 1: The distance between the distributions of the last word for the two possible first words, when each person says the wrong word with probability 0.1.")
>
> Figure 1: The [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the last word for the two possible first words, when each person says the wrong word with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) 0.1.

# 2 Divergences after a channel

> **NOTE:**
>
> **Definition 2 (Excess of one mass function over a multiple of another)** Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the same [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set), and let $\gamma$ be a number that is at least $1$. The [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) ${{\mathopen{}\left(\cdot\right)\mathclose{}}_{+}}$ of a number is the number itself if it is positive, and $0$ otherwise. The **excess** of $p$ over $\gamma$ times $q$ adds the positive parts of the differences:
>
> $${E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{x} {{\mathopen{}\left({p\mathopen{}\left(x\right)\mathclose{}} - \gamma\, {q\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}}_{+}}.
> \tag{8}$$

> **NOTE:**
>
> **Example 5 (The excess for two coins)** Let $p$ be a fair coin, and let $q$ be a coin with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$ of heads. At the level $\gamma= 1$ the [excess](#def-excess-divergence) is $0.5 - 0.1 = 0.4$, which is the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance). At $\gamma= 2$ it is $0.5 - 2 \cdot 0.1 = 0.3$. For every $\gamma$ that is at least $0.5 / 0.1 = 5$ it is zero, because $p$ is never more than $5$ times $q$. [Figure 2](#fig-excess-divergence) shows the excess in both directions.
>
> Show code
>
> ``` downlit
> fair_coin <- c(0.5, 0.5)
> biased_coin <- c(0.1, 0.9)
> excess <- function(first, second, level) {
>   sum(pmax(first - level * second, 0))
> }
> level <- seq(1, 6, by = 0.02)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = level,
>   y = sapply(level, function(g) excess(fair_coin, biased_coin, g)),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 0.5),
>   xlab = "Level",
>   ylab = "Excess"
> )
> lines(
>   x = level,
>   y = sapply(level, function(g) excess(biased_coin, fair_coin, g)),
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("fair over biased", "biased over fair")
> )
> par(old_par)
> ```
>
> [![](strong-data-processing_files/figure-html/excess-divergence-1.svg)](strong-data-processing_files/figure-html/excess-divergence-1.svg "Figure 2: The excess of each coin over a multiple of the other.")
>
> Figure 2: The [excess](#def-excess-divergence) of each coin over a multiple of the other.

> **NOTE:**
>
> **Lemma 1 (A channel multiplies every excess by at most its contraction coefficient)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) of a [channel](channel-capacity.llms.md#def-channel) $W$, and let $\gamma$ be a number that is at least $1$. The [excess](#def-excess-divergence) between the output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is at most the [contraction coefficient](#def-contraction-coefficient) times the excess between the input distributions:
>
> $${E_{\gamma}\mathopen{}\left({pW} \,\Vert\, {qW}\right)\mathclose{}}
> \le {\eta\mathopen{}\left(W\right)\mathclose{}} \, {E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Both [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) add to $1$, so the numbers ${p\mathopen{}\left(x\right)\mathclose{}} - \gamma{q\mathopen{}\left(x\right)\mathclose{}}$ add to $1 - \gamma$, which is at most $0$. The positive numbers among them add to ${E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$. So the negative ones add to $1 - \gamma- {E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, which is at most $-{E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$.
>
> Let $A$ be the set of outputs $y$ with ${\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(y\right)\mathclose{}} > \gamma{\mathopen{}\left({qW}\right)\mathclose{}\mathopen{}\left(y\right)\mathclose{}}$. The [excess](#def-excess-divergence) between the output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) adds the differences over $A$, so
>
> $$\begin{aligned}
> {E_{\gamma}\mathopen{}\left({pW} \,\Vert\, {qW}\right)\mathclose{}}
> &= \sum_{x} \mathopen{}\left({p\mathopen{}\left(x\right)\mathclose{}} - \gamma{q\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{} {W\mathopen{}\left(A \mid x\right)\mathclose{}} \\
> &\le {E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \mathopen{}\left(\max_{x} {W\mathopen{}\left(A \mid x\right)\mathclose{}} - \min_{x} {W\mathopen{}\left(A \mid x\right)\mathclose{}}\right)\mathclose{} \\
> &\le {E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \, {\eta\mathopen{}\left(W\right)\mathclose{}}.
> \end{aligned}
> \tag{10}$$
>
> The second line replaces each [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${W\mathopen{}\left(A \mid x\right)\mathclose{}}$ by the largest one in a positive term, and by the smallest one in a negative term. The third line is the same step as in [Equation 6](#eq-tv-contraction-range).

> **NOTE:**
>
> **Lemma 2 (The Kullback–Leibler divergence is an integral of the excesses)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the same [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set), and let ${q\mathopen{}\left(x\right)\mathclose{}}$ be positive for every $x$ with positive ${p\mathopen{}\left(x\right)\mathclose{}}$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat) is an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over the level $\gamma$ of the [excesses](#def-excess-divergence) in both directions:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> = \int_1^\infty \mathopen{}\left(\frac{{E_{\gamma}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}{\gamma} + \frac{{E_{\gamma}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}}{\gamma^2}\right)\mathclose{} d\gamma.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Each [excess](#def-excess-divergence) is a sum over the values $x$. We show that the term for each value $x$ has the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral)
>
> $${p\mathopen{}\left(x\right)\mathclose{}} {\ln\mathopen{}\left(\frac{{p\mathopen{}\left(x\right)\mathclose{}}}{{q\mathopen{}\left(x\right)\mathclose{}}}\right)\mathclose{}} - {p\mathopen{}\left(x\right)\mathclose{}} + {q\mathopen{}\left(x\right)\mathclose{}}.
> \tag{12}$$
>
> The sum of these integrals is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence), because the numbers ${p\mathopen{}\left(x\right)\mathclose{}}$ and the numbers ${q\mathopen{}\left(x\right)\mathclose{}}$ both add to $1$.
>
> *The first number is larger.* Let ${p\mathopen{}\left(x\right)\mathclose{}} > {q\mathopen{}\left(x\right)\mathclose{}}$. Then ${{\mathopen{}\left({q\mathopen{}\left(x\right)\mathclose{}} - \gamma{p\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}}_{+}}$ is $0$ for every level. The other [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) is ${p\mathopen{}\left(x\right)\mathclose{}} - \gamma{q\mathopen{}\left(x\right)\mathclose{}}$ up to the level ${p\mathopen{}\left(x\right)\mathclose{}} / {q\mathopen{}\left(x\right)\mathclose{}}$, and $0$ above it, so the integral is
>
> $$\int_1^{{p\mathopen{}\left(x\right)\mathclose{}} / {q\mathopen{}\left(x\right)\mathclose{}}} \mathopen{}\left(\frac{{p\mathopen{}\left(x\right)\mathclose{}}}{\gamma} - {q\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{} d\gamma
> = {p\mathopen{}\left(x\right)\mathclose{}} {\ln\mathopen{}\left(\frac{{p\mathopen{}\left(x\right)\mathclose{}}}{{q\mathopen{}\left(x\right)\mathclose{}}}\right)\mathclose{}} - {q\mathopen{}\left(x\right)\mathclose{}} \mathopen{}\left(\frac{{p\mathopen{}\left(x\right)\mathclose{}}}{{q\mathopen{}\left(x\right)\mathclose{}}} - 1\right)\mathclose{}.
> \tag{13}$$
>
> *The first number is smaller and positive.* Let ${p\mathopen{}\left(x\right)\mathclose{}} < {q\mathopen{}\left(x\right)\mathclose{}}$. Now only ${{\mathopen{}\left({q\mathopen{}\left(x\right)\mathclose{}} - \gamma{p\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}}_{+}}$ is positive, up to the level ${q\mathopen{}\left(x\right)\mathclose{}} / {p\mathopen{}\left(x\right)\mathclose{}}$, so the integral is
>
> $$\int_1^{{q\mathopen{}\left(x\right)\mathclose{}} / {p\mathopen{}\left(x\right)\mathclose{}}} \mathopen{}\left(\frac{{q\mathopen{}\left(x\right)\mathclose{}}}{\gamma^2} - \frac{{p\mathopen{}\left(x\right)\mathclose{}}}{\gamma}\right)\mathclose{} d\gamma
> = {q\mathopen{}\left(x\right)\mathclose{}} \mathopen{}\left(1 - \frac{{p\mathopen{}\left(x\right)\mathclose{}}}{{q\mathopen{}\left(x\right)\mathclose{}}}\right)\mathclose{} - {p\mathopen{}\left(x\right)\mathclose{}} {\ln\mathopen{}\left(\frac{{q\mathopen{}\left(x\right)\mathclose{}}}{{p\mathopen{}\left(x\right)\mathclose{}}}\right)\mathclose{}}.
> \tag{14}$$
>
> *The first number is zero.* The integral is $\int_1^\infty {q\mathopen{}\left(x\right)\mathclose{}} / \gamma^2 \, d\gamma= {q\mathopen{}\left(x\right)\mathclose{}}$. The term ${p\mathopen{}\left(x\right)\mathclose{}} {\ln\mathopen{}\left({p\mathopen{}\left(x\right)\mathclose{}} / {q\mathopen{}\left(x\right)\mathclose{}}\right)\mathclose{}}$ of the divergence is $0$ here.
>
> *The two numbers are equal.* Both positive parts are $0$ for every level, and [Equation 12](#eq-divergence-from-excess-term) is $0$ too.

> **NOTE:**
>
> **Theorem 2 (A channel multiplies the Kullback–Leibler divergence by at most its contraction coefficient)** Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) of a [channel](channel-capacity.llms.md#def-channel) $W$. Let ${q\mathopen{}\left(x\right)\mathclose{}}$ be positive for every $x$ with positive ${p\mathopen{}\left(x\right)\mathclose{}}$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between the output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is at most the [contraction coefficient](#def-contraction-coefficient) times the divergence between the input distributions:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left({pW} \,\Vert\, {qW}\right)\mathclose{}}
> \le {\eta\mathopen{}\left(W\right)\mathclose{}} \, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{15}$$

> **NOTE:**
>
> *Proof*. An output that is possible for $p$ is also possible for $q$. So we can write both [divergences](https://morrison-lab.github.io/pds/entropy.html#def-divergence) as in [Lemma 2](#lem-divergence-from-excess). By [Lemma 1](#lem-excess-contraction), the [channel](channel-capacity.llms.md#def-channel) multiplies both [excesses](#def-excess-divergence) at every level by at most ${\eta\mathopen{}\left(W\right)\mathclose{}}$. Therefore it multiplies the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) by at most ${\eta\mathopen{}\left(W\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 6 (The diagnostic test keeps less than its coefficient)** A city has a disease [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of $30\%$, and we compare it with cities that have other proportions. [Figure 3](#fig-kl-contraction) shows which fraction of the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) remains after the [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) of [Example 1](#exm-channel-output). [Theorem 2](#thm-kl-contraction) says that the fraction is at most $0.7$. The true fractions are smaller for every proportion. So the [contraction coefficient](#def-contraction-coefficient) is a safe [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), and a calculation for one [channel](channel-capacity.llms.md#def-channel) can give a better one.
>
> Show code
>
> ``` downlit
> binary_divergence <- function(first, second) {
>   first * log(first / second) +
>     (1 - first) * log((1 - first) / (1 - second))
> }
> positive_result <- function(rate, sensitivity = 0.9, specificity = 0.8) {
>   rate * sensitivity + (1 - rate) * (1 - specificity)
> }
> # an even number of rates, so that none is equal to the rate 0.3
> other_rate <- seq(0.001, 0.999, length.out = 500)
> fraction <-
>   binary_divergence(positive_result(other_rate), positive_result(0.3)) /
>   binary_divergence(other_rate, 0.3)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = other_rate,
>   y = fraction,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Disease proportion in the other city",
>   ylab = "Fraction of the divergence that remains"
> )
> abline(h = 0.7, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("true fraction", "contraction coefficient")
> )
> par(old_par)
> ```
>
> [![](strong-data-processing_files/figure-html/kl-contraction-1.svg)](strong-data-processing_files/figure-html/kl-contraction-1.svg "Figure 3: The divergence between the results of the diagnostic test in two cities, divided by the divergence between the diseases. One city has a disease proportion of 30%, and the diagnostic test has sensitivity 0.9 and specificity 0.8.")
>
> Figure 3: The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between the results of the [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) in two cities, divided by the divergence between the diseases. One city has a disease [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of 30%, and the diagnostic test has [sensitivity](https://morrison-lab.github.io/sds/classification.html#def-sensitivity) 0.9 and [specificity](https://morrison-lab.github.io/sds/classification.html#def-specificity) 0.8.

> **NOTE:**
>
> **Corollary 2 (A noisy copy of the data keeps at most a fraction of the information about a parameter)** Let $\Theta$ be a [random](https://morrison-lab.github.io/pds/notation.html#def-random) parameter, $X$ the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), and $Y$ the output of a [channel](channel-capacity.llms.md#def-channel) $W$ with [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) $X$. All three have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values. Then $\Theta\to X\to Y$ is a [Markov chain](mutual-information.llms.md#def-markov-chain), and the output has at most a fraction ${\eta\mathopen{}\left(W\right)\mathclose{}}$ of the [information](mutual-information.llms.md#def-mutual-information) in the data about the parameter:
>
> $${\mathbb{I}\mathopen{}\left(\Theta ; Y\right)\mathclose{}} \le {\eta\mathopen{}\left(W\right)\mathclose{}} \, {\mathbb{I}\mathopen{}\left(\Theta ; X\right)\mathclose{}}.
> \tag{16}$$

> **NOTE:**
>
> *Proof*.
>
> Let $p_{\theta}$ be the [conditional mass function](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-pmf) of $X$ given $\Theta= \theta$, and let $q$ be the [marginal](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal) [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $X$. The [formula for mutual information as a divergence](mutual-information.llms.md#thm-mutual-information-kl) gives
>
> $${\mathbb{I}\mathopen{}\left(\Theta ; X\right)\mathclose{}} = \sum_{\theta} {\Pr\mathopen{}\left(\Theta= \theta\right)\mathclose{}} \, {{D_{\mathrm{KL}}}\mathopen{}\left(p_{\theta} \,\Vert\, q\right)\mathclose{}}.
> \tag{17}$$
>
> The output has the conditional mass function ${p_{\theta}W}$ given $\Theta= \theta$, and the marginal mass function ${qW}$. So the same formula holds for $Y$ with these two mass functions, and [Theorem 2](#thm-kl-contraction) applies to each divergence.

> **NOTE:**
>
> **Example 7 (A test result says less than the disease status about a person’s city)**  
>
> A person comes from one of the two cities in [Example 1](#exm-channel-output), each with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2}$. The parameter is the disease [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of the city. We compare the [information](mutual-information.llms.md#def-mutual-information) about the city in the person’s disease status with the information in the result of the [diagnostic test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test).
>
> Show code
>
> ``` downlit
> binary_divergence <- function(first, second) {
>   first * log(first / second) +
>     (1 - first) * log((1 - first) / (1 - second))
> }
> # mutual information, for two equally likely rates
> information <- function(rates) {
>   mean(binary_divergence(rates, mean(rates)))
> }
>
> disease_rates <- c(0.1, 0.3)
> positive_rates <- 0.9 * disease_rates + 0.2 * (1 - disease_rates)
> signif(c(
>   disease = information(disease_rates),
>   test = information(positive_rates),
>   bound = 0.7 * information(disease_rates)
> ), 3)
> ```
>
>     #> disease    test   bound 
>     #>  0.0324  0.0110  0.0227
>
> The result has 34% of the information, and [Corollary 2](#cor-information-contraction) says that it has at most $70\%$.

# 3 Sample sizes for noisy data

> **NOTE:**
>
> **Corollary 3 (Noisy observations increase the necessary sample size)**  
>
> Let $p$ and $q$ be different [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input) of a [channel](channel-capacity.llms.md#def-channel) $W$ with a positive [contraction coefficient](#def-contraction-coefficient). Let ${q\mathopen{}\left(x\right)\mathclose{}}$ be positive for every $x$ with positive ${p\mathopen{}\left(x\right)\mathclose{}}$. We see only the outputs for $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) inputs, which all come from $p$ or all come from $q$. Every [test](testing-two-distributions.llms.md#def-two-distribution-test) that uses these outputs to choose between $p$ and $q$ with [total error](testing-two-distributions.llms.md#def-total-testing-error) at most $\delta$, for a number $\delta$ between $0$ and $1$, needs a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size of at least
>
> $$n\ge \frac{2 (1 - \delta)^2}{{\eta\mathopen{}\left(W\right)\mathclose{}} \, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}.
> \tag{18}$$

> **NOTE:**
>
> *Proof*. If the two output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) are equal, then every [test](testing-two-distributions.llms.md#def-two-distribution-test) has [total error](testing-two-distributions.llms.md#def-total-testing-error) $1$, and no [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size is enough. Otherwise [the lower bound for the sample size of a test](testing-two-distributions.llms.md#cor-testing-sample-size) applies to the output distributions. It is $2 (1 - \delta)^2$ divided by their [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence), and [Theorem 2](#thm-kl-contraction) gives an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) for this divergence.

> **NOTE:**
>
> **Theorem 3 (Binary noise multiplies the divergence by at most the square of the contraction coefficient)** Let $W$ be a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$. Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, where ${q\mathopen{}\left(1\right)\mathclose{}}$ is strictly between $0$ and $1$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between the output [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is at most ${\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2}$ times the divergence between the [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) distributions:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left({pW} \,\Vert\, {qW}\right)\mathclose{}}
> \le {\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2} \, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. We keep $q$ fixed and change $p$. Let $\pi= {p\mathopen{}\left(1\right)\mathclose{}}$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between the [inputs](https://morrison-lab.github.io/pds/loss-risk.html#def-input), as a function of $\pi$, is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \pi{\ln\mathopen{}\left(\frac{\pi}{{q\mathopen{}\left(1\right)\mathclose{}}}\right)\mathclose{}} + (1 - \pi) {\ln\mathopen{}\left(\frac{1 - \pi}{{q\mathopen{}\left(0\right)\mathclose{}}}\right)\mathclose{}}.
> \tag{20}$$
>
> Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is zero at $\pi= {q\mathopen{}\left(1\right)\mathclose{}}$, and its [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is
>
> $$\frac{1}{\pi} + \frac{1}{1 - \pi} = \frac{1}{\pi(1 - \pi)}.
> \tag{21}$$
>
> The output is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} = \epsilon+ (1 - 2 \epsilon) \pi$. Its [derivative with respect to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\pi$ is $1 - 2 \epsilon$. So the divergence between the outputs has the second derivative
>
> $$\frac{{\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2}}{{\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} \, {\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(0\right)\mathclose{}}}.
> \tag{22}$$
>
> The [channel](channel-capacity.llms.md#def-channel) does not move the probability of $1$ further from $\tfrac{1}{2}$:
>
> $$\begin{aligned}
> {\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} \, {\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(0\right)\mathclose{}}
> &= \tfrac{1}{4} - {\mathopen{}\left({\mathopen{}\left({pW}\right)\mathclose{}\mathopen{}\left(1\right)\mathclose{}} - \tfrac{1}{2}\right)\mathclose{}}^{2} \\
> &= \tfrac{1}{4} - {\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2} {\mathopen{}\left(\pi- \tfrac{1}{2}\right)\mathclose{}}^{2} \\
> &\ge \tfrac{1}{4} - {\mathopen{}\left(\pi- \tfrac{1}{2}\right)\mathclose{}}^{2} \\
> &= \pi(1 - \pi).
> \end{aligned}
> \tag{23}$$
>
> Therefore the right side of [Equation 19](#eq-binary-noise-contraction) minus the left side has a second derivative that is at least $0$, so this difference is a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) of $\pi$. At $\pi= {q\mathopen{}\left(1\right)\mathclose{}}$ both divergences are $0$ and have derivative $0$. A convex function has its smallest value where its derivative is $0$, so the difference is at least $0$ for every $\pi$ strictly between $0$ and $1$. Both sides are [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $\pi= 0$ and at $\pi= 1$, so the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) holds there too.

> **NOTE:**
>
> **Example 8 (Two smoking rates and replies with errors)**  
>
> In one [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) $20\%$ of the people smoke, and in another $25\%$ do. Each reply is recorded wrongly with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$. We want a [test](testing-two-distributions.llms.md#def-two-distribution-test) with [total error](testing-two-distributions.llms.md#def-total-testing-error) at most $\tfrac{1}{2}$. The chunk computes the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence), and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the number of people from the [sample size of a test](testing-two-distributions.llms.md#cor-testing-sample-size).
>
> Show code
>
> ``` downlit
> binary_divergence <- function(first, second) {
>   first * log(first / second) +
>     (1 - first) * log((1 - first) / (1 - second))
> }
> with_errors <- function(rate, error = 0.1) error + (1 - 2 * error) * rate
> divergence <- c(
>   true_replies = binary_divergence(0.2, 0.25),
>   noisy_replies = binary_divergence(with_errors(0.2), with_errors(0.25))
> )
> data.frame(
>   divergence = signif(divergence, 3),
>   people = ceiling(2 * (1 - 0.5)^2 / divergence)
> )
> ```
>
> The errors multiply the divergence by 0.56. The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) for this factor in [Theorem 3](#thm-binary-noise-contraction) is $0.8^2 = 0.64$. The weaker upper bound in [Theorem 2](#thm-kl-contraction) is $0.8$. So the lower bound for the number of people is at least $1 / 0.64 \approx 1.56$ times as large for noisy replies.

> **NOTE:**
>
> *Remark 2* (The square cannot be improved).
>
> Let $q$ be a fair coin, and let ${p\mathopen{}\left(1\right)\mathclose{}} = \tfrac{1}{2} + \Delta$ for a small number $\Delta$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between them has the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $4$ at a fair coin, by [Equation 21](#eq-binary-noise-second-derivative). So it is approximately $\tfrac{1}{2} \cdot 4 \Delta^2 = 2 \Delta^2$. After the [channel](channel-capacity.llms.md#def-channel), the coin $q$ is still fair, and $p$ gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2} + (1 - 2 \epsilon) \Delta$ to $1$. So the divergence is approximately $2 {\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2} \Delta^2$, and the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two divergences has the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) ${\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2}$ as $\Delta$ goes to zero.

# 4 Exercises and sources

> **NOTE:**
>
> **Exercise 1 (Missing replies)** Each person’s reply is missing with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the reply. So the recorded reply is the output of a [binary erasure channel](channel-capacity.llms.md#def-binary-erasure-channel) with erasure probability $0.2$. Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a yes-or-no reply, where $q$ gives both replies a positive probability.
>
> Show that the [channel](channel-capacity.llms.md#def-channel) multiplies the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) by exactly $0.8$.

> **NOTE:**
>
> *Solution 1*. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the reply $x$ after the [channel](channel-capacity.llms.md#def-channel) is $0.8 \, {p\mathopen{}\left(x\right)\mathclose{}}$ or $0.8 \, {q\mathopen{}\left(x\right)\mathclose{}}$. The probability of a missing reply is $0.2$ for both [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), so its term in the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) is $0.2 {\ln\mathopen{}\left(1\right)\mathclose{}} = 0$. Therefore
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left({pW} \,\Vert\, {qW}\right)\mathclose{}}
> &= \sum_{x} 0.8 \, {p\mathopen{}\left(x\right)\mathclose{}} {\ln\mathopen{}\left(\frac{0.8 \, {p\mathopen{}\left(x\right)\mathclose{}}}{0.8 \, {q\mathopen{}\left(x\right)\mathclose{}}}\right)\mathclose{}} \\
> &= 0.8 \, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \end{aligned}
> \tag{24}$$
>
> The [contraction coefficient](#def-contraction-coefficient) of this channel is $0.8$ too. So [Theorem 2](#thm-kl-contraction) is an equality for it, and no smaller multiple of the contraction coefficient works for every channel. If replies are missing [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of their values, as here, then $n$ people have the same divergence as $0.8 n$ people with complete replies.

> **NOTE:**
>
> **Exercise 2 (Randomized response needs more people)** In [randomized response](differential-privacy.llms.md#def-randomized-response) with the privacy parameter $\varepsilon$, each person gives the wrong reply with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 / (1 + \text{e}^{\varepsilon})$.
>
> A team of investigators uses the factor of [Theorem 3](#thm-binary-noise-contraction) in a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size.
>
> By what factor does that lower bound grow if $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 2*. The reply passes through a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with $\epsilon= 1 / (1 + \text{e}^{\varepsilon})$, so
>
> $${\mathopen{}\left(1 - 2 \epsilon\right)\mathclose{}}^{2} = {\mathopen{}\left(\frac{1 + \text{e}^{\varepsilon} - 2}{1 + \text{e}^{\varepsilon}}\right)\mathclose{}}^{2} = {\mathopen{}\left(\frac{\text{e}^{\varepsilon} - 1}{\text{e}^{\varepsilon} + 1}\right)\mathclose{}}^{2}.
> \tag{25}$$
>
> For $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}}$ the factor is ${\mathopen{}\left(2 / 4\right)\mathclose{}}^{2} = \tfrac{1}{4}$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) for each person is at most a quarter of the divergence without privacy, so the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the number of people is at least four times as large.

> **NOTE:**
>
> *Remark 3* (Sources). Section 10.1 of Duchi ([2026](#ref-duchi2026information)) states the strong [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) processing [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality). Its [Proposition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) 10.1.1 is [Theorem 1](#thm-tv-contraction), and its [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 10.1.2 extends [Theorem 2](#thm-kl-contraction) to other [divergences](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). Its Exercise 10.3 outlines a proof of that theorem. The proof here uses the same idea, because it compares the two distributions at one level at a time. Section 10.6 of the book names Dobrushin as the first author who proved the result for the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance).
>
> The [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality) is the weaker form of [Corollary 2](#cor-information-contraction) with the factor $1$. It holds for every [channel](channel-capacity.llms.md#def-channel), and does not say how much [information](mutual-information.llms.md#def-mutual-information) is lost.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 10.1 and 10.2](#ref-duchi2026information)): strong [data processing inequalities](chain-rules.llms.md#thm-data-processing-inequality) and their use for private [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
