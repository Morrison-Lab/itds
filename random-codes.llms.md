# Random codes

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 00:12:16 (PST)

The [noisy-channel coding theorem](channel-capacity.llms.md#thm-channel-coding) says that [channel codes](channel-capacity.llms.md#def-channel-code) with a small [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of error exist at every [rate](channel-capacity.llms.md#def-code-rate) below [capacity](channel-capacity.llms.md#def-channel-capacity). The proof of that part does not construct a good one. Instead it shows that a [code](channel-capacity.llms.md#def-channel-code) drawn [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) is good on average, so at least one is good.

# 1 Information density

> **NOTE:**
>
> **Definition 1 (Information density)**  
>
> Let $X$ be an [input](channel-capacity.llms.md#def-channel) of a [discrete memoryless channel](channel-capacity.llms.md#def-channel) and $Y$ its output. For an input $x$ with $p(y \mid x) > 0$ and an output $y$ with $\mathbb{P}(Y = y) > 0$, the **information density** of the two is
>
> $$i(x; y) \stackrel{\text{def}}{=}\log_2 \frac{p(y \mid x)}{\mathbb{P}(Y = y)}. \tag{1}$$
>
> When $p(y \mid x) = 0$, set $i(x; y) \stackrel{\text{def}}{=}-\infty$.
>
> The information density compares how likely the output $y$ is after the input $x$ with how likely it is overall. Its value depends on the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $X$ through $\mathbb{P}(Y = y)$.

> **NOTE:**
>
> **Example 1 (Information density of one digit through a noisy channel)**  
>
> Send a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digit $X$ through the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$. The output is uniform too. So the [information density](#def-information-density) takes two values:
>
> $$i(x; y) =
> \begin{cases}
> \log_2 \dfrac{0.9}{0.5} \approx 0.848 & \text{if } y = x, \\[1.5ex]
> \log_2 \dfrac{0.1}{0.5} \approx -2.322 & \text{if } y \ne x.
> \end{cases}
> \tag{2}$$
>
> The [information density](#def-information-density) is positive for an output that matches the [input](channel-capacity.llms.md#def-channel). It is negative, and larger in size, for an output that differs.

> **NOTE:**
>
> **Proposition 1 (The mean information density is the mutual information)**  
>
> Let $X$ be an [input](channel-capacity.llms.md#def-channel) of a [discrete memoryless channel](channel-capacity.llms.md#def-channel) and $Y$ its output. Then the [expectation of](https://morrison-lab.github.io/pds/expectation.html#def-expectation) their [information density](#def-information-density) $i(X; Y)$ is their [mutual information](mutual-information.llms.md#def-mutual-information) in [bits](entropy.llms.md#def-bit):
>
> $${\mathbb{E}\mathopen{}\left[i(X; Y)\right]\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{3}$$

> **NOTE:**
>
> *Proof*. The [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X, Y)$ takes each value $(x, y)$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X = x) \, p(y \mid x)$, so only pairs with $p(y \mid x) > 0$ count:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[i(X; Y)\right]\mathclose{}}
> &= \sum_{x, y} \mathbb{P}(X = x) \, p(y \mid x) \log_2 \frac{p(y \mid x)}{\mathbb{P}(Y = y)} \\
> &= \sum_{x, y} \mathbb{P}(X = x) \, p(y \mid x) \log_2 \frac{\mathbb{P}(X = x) \, p(y \mid x)}{\mathbb{P}(X = x) \, \mathbb{P}(Y = y)} \\
> &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \end{aligned}
> \tag{4}$$
>
> The second line multiplies the top and the bottom of the fraction by $\mathbb{P}(X = x)$, and the last writes the [mutual information](mutual-information.llms.md#def-mutual-information) as a [KL divergence](mutual-information.llms.md#thm-mutual-information-kl).

> **NOTE:**
>
> **Example 2 (The mean density of one digit through a noisy channel)**  
>
> In [Example 1](#exm-information-density) the output matches the [input](channel-capacity.llms.md#def-channel) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. So the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [information density](#def-information-density) is
>
> $$0.9 \cdot 0.848 + 0.1 \cdot (-2.322) \approx 0.531, \tag{5}$$
>
> which is the [capacity](channel-capacity.llms.md#def-channel-capacity) of this channel, from [its formula](channel-capacity.llms.md#exm-bsc-capacity).

> **NOTE:**
>
> **Lemma 1 (An unrelated input rarely has a high information density)**  
>
> Let $X$ be an [input](channel-capacity.llms.md#def-channel) of a [discrete memoryless channel](channel-capacity.llms.md#def-channel) and $Y$ its output, and let $X'$ have the same [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) as $X$ and be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $Y$. Then for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, the [information density](#def-information-density) has
>
> $${\mathbb{P}\mathopen{}\left(i(X'; Y) > t\right)\mathclose{}} \le 2^{-t}. \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $A$ hold the [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(x, y)$ with $\mathbb{P}(Y = y) > 0$ and $i(x; y) > t$. By [Definition 1](#def-information-density), each of them has $p(y \mid x) > 2^t \, \mathbb{P}(Y = y)$, so $\mathbb{P}(Y = y) < 2^{-t} \, p(y \mid x)$, and
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(i(X'; Y) > t\right)\mathclose{}}
> &= \sum_{(x, y) \in A} \mathbb{P}(X = x) \, \mathbb{P}(Y = y) && \text{(independence)} \\
> &\le 2^{-t} \sum_{(x, y) \in A} \mathbb{P}(X = x) \, p(y \mid x) && \text{(the pair is in } A \text{)} \\
> &\le 2^{-t}. && \text{(probabilities add up to at most 1)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Example 3 (A digit that was not sent)**  
>
> In [Example 1](#exm-information-density), let $X'$ be a second [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) digit, [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the output. Its [information density](#def-information-density) with the output exceeds $t = 0.8$ exactly when the two match, which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$. [Lemma 1](#lem-unrelated-input-density) allows up to $2^{-0.8} \approx 0.574$.

> **NOTE:**
>
> **Exercise 1 (Information density through an erasure channel)**  
>
> Send a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digit $X$ through the [binary erasure channel](channel-capacity.llms.md#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$.
>
> Compute the [information density](#def-information-density) of the digit with each output that can follow it.

> **NOTE:**
>
> *Solution 1*.
>
> A digit $x$ arrives unchanged with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$, and it is erased with probability $0.2$. The output equals a given digit with probability $0.5 \cdot 0.8 = 0.4$ overall. The output is the erasure symbol $\mathrm{e}$ with probability $0.2$. The [information density](#def-information-density) is therefore
>
> $$i(x; y) =
> \begin{cases}
> \log_2 \dfrac{0.8}{0.4} = 1 & \text{if } y = x, \\[1.5ex]
> \log_2 \dfrac{0.2}{0.2} = 0 & \text{if } y = \mathrm{e}.
> \end{cases}
> \tag{8}$$
>
> A digit that arrives is worth one whole [bit](entropy.llms.md#def-bit). An erasure is worth nothing, because it is equally likely after either digit. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) information density is $0.8 \cdot 1 + 0.2 \cdot 0 = 0.8$ bits. [The solved exercise on this channel](channel-capacity.llms.md#exr-bec-capacity) finds the same number for its [capacity](channel-capacity.llms.md#def-channel-capacity).

# 2 Drawing a code at random

> **NOTE:**
>
> **Definition 2 (Average probability of error)**  
>
> For an $(M, n)$ [channel code](channel-capacity.llms.md#def-channel-code), let $\lambda_{w}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the decoder is wrong when message $w$ is sent. The **average probability of error** ${\bar{\lambda}}$ of the [code](channel-capacity.llms.md#def-channel-code) is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of these $M$ probabilities:
>
> $${\bar{\lambda}}\stackrel{\text{def}}{=}\frac{1}{M}\sum_{w=1}^{M} \lambda_{w}. \tag{9}$$

> **NOTE:**
>
> **Example 4 (Four messages, one of them hard to decode)**  
>
> A [channel code](channel-capacity.llms.md#def-channel-code) has four messages, and its decoder is wrong with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.01$, $0.02$, $0.05$, and $0.40$. Its [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) is the largest of the four, $0.40$, and its [average probability of error](#def-average-probability-of-error) is
>
> $$\frac{0.01 + 0.02 + 0.05 + 0.40}{4} = 0.12. \tag{10}$$

> **NOTE:**
>
> **Theorem 1 (Some code does at least as well as a random one)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [inputs](channel-capacity.llms.md#def-channel) of a [discrete memoryless channel](channel-capacity.llms.md#def-channel), and let $Y_1, \ldots, Y_n$ be the outputs. For every [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) $M$ and every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, some $(M, n)$ [channel code](channel-capacity.llms.md#def-channel-code) has [average probability of error](#def-average-probability-of-error) at most
>
> $${\mathbb{P}\mathopen{}\left(\sum_{j=1}^ni(X_j; Y_j) \le t\right)\mathclose{}} + (M - 1) \, 2^{-t}. \tag{11}$$

> **NOTE:**
>
> *Proof*. **The [code](channel-capacity.llms.md#def-channel-code).** Draw the $M$ codewords of a code [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt), each with the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) as $(X_1, \ldots, X_n)$. Let the score of a codeword be the sum of its $n$ [information densities](#def-information-density) with the $n$ outputs. The decoder’s [guess](fano-inequality.llms.md#def-guess) is the message whose codeword has a score above $t$, if there is exactly one, and message $1$ otherwise.
>
> **The score is an information density.** Treat the $n$ uses as one use of a channel that takes a list of $n$ [inputs](channel-capacity.llms.md#def-channel). The inputs are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of each other and the channel is memoryless, so the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a list of outputs is a product over the uses, both overall and after a given list of inputs. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a product is a sum, so the information density of the two lists is $\sum_{j=1}^ni(x_j; y_j)$, which is the score.
>
> **One message.** Suppose that message $w$ is sent. The decoder can be wrong only if the score of the codeword of $w$ is at most $t$, or if the score of some other codeword is above $t$. The first [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) has probability ${\mathbb{P}\mathopen{}\left(\sum_{j=1}^ni(X_j; Y_j) \le t\right)\mathclose{}}$. The outputs depend on the codeword of $w$ and on no other codeword, so [Lemma 1](#lem-unrelated-input-density) applies to each of the $M - 1$ others, and each has a score above $t$ with probability at most $2^{-t}$. The probability that at least one of these events happens is at most the sum of their probabilities, which is [Equation 11](#eq-random-coding-bound).
>
> **One code.** The [bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) holds for every message, so it holds for the [average probability of error](#def-average-probability-of-error) too, averaged over the [random](https://morrison-lab.github.io/pds/notation.html#def-random) codes. If every code had a larger average probability of error than the bound, the average over the codes would be larger as well. So at least one code meets the bound.

> **NOTE:**
>
> **Example 5 (The bound for a noisy channel at two rates)**  
>
> Take the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, with [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) [inputs](channel-capacity.llms.md#def-channel). Its [capacity](channel-capacity.llms.md#def-channel-capacity) is about $0.531$ [bits](entropy.llms.md#def-bit) per use. When $k$ of the $n$ digits are flipped, the [information densities](#def-information-density) of [Example 1](#exm-information-density) add up to $(n - k) \log_2 1.8 + k \log_2 0.2$, and $k$ is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial). [Figure 1](#fig-random-coding-bound) draws the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 1](#thm-random-coding-bound) for [codes](channel-capacity.llms.md#def-channel-code) with $M = 2^{nR}$ messages, at the [rates](channel-capacity.llms.md#def-code-rate) $R = 0.25$ and $R = 0.4$. The threshold $t$ is $n$ times the number halfway between $R$ and the capacity.
>
> Show code
>
> ``` downlit
> flip_prob <- 0.1
> match_density <- log2(2 * (1 - flip_prob))
> flip_density <- log2(2 * flip_prob)
> capacity <- (1 - flip_prob) * match_density + flip_prob * flip_density
> n_uses <- seq(20, 1000, by = 20)
> error_bound <- function(rate) {
>   threshold <- n_uses * (rate + capacity) / 2
>   excess <- n_uses * match_density - threshold
>   most_flips <- ceiling(excess / (match_density - flip_density)) - 1
>   too_low <- pbinom(most_flips, n_uses, flip_prob, lower.tail = FALSE)
>   pmin(1, too_low + (2^(n_uses * rate) - 1) * 2^(-threshold))
> }
> low_rate <- error_bound(0.25)
> high_rate <- error_bound(0.4)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = n_uses,
>   y = high_rate,
>   type = "l",
>   lwd = 2.5,
>   col = "#D55E00",
>   ylim = c(0, 0.8),
>   bty = "l",
>   xlab = "Number of channel uses",
>   ylab = "Bound on the average error"
> )
> lines(x = n_uses, y = low_rate, lwd = 2.5, lty = 2, col = "#0072B2")
> legend(
>   x = "topright",
>   bty = "n",
>   lwd = 2.5,
>   lty = 1:2,
>   col = c("#D55E00", "#0072B2"),
>   legend = c("rate 0.4", "rate 0.25")
> )
> par(old_par)
> ```
>
> [![Line chart of an upper bound on the error against the number of channel uses, from 20 to 1000, for two rates. Both curves fall toward 0, with small rises on the way. The curve for rate 0.25 is below 0.05 by about 150 uses. The curve for rate 0.4 starts near 0.73, falls more slowly, and is still near 0.02 at 1000 uses.](random-codes_files/figure-html/random-coding-bound-1.svg)](random-codes_files/figure-html/random-coding-bound-1.svg "Figure 1: The bound of Theorem 1 at two rates below the capacity of the channel.")
>
> Figure 1: The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 1](#thm-random-coding-bound) at two [rates](channel-capacity.llms.md#def-code-rate) below the [capacity](channel-capacity.llms.md#def-channel-capacity) of the channel.
>
> Both [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) fall toward $0$ as $n$ grows. The [rate](channel-capacity.llms.md#def-code-rate) closer to the [capacity](channel-capacity.llms.md#def-channel-capacity) needs more uses for the same error. Each curve also rises a little between its falls, because $k$ is a whole number.

> **NOTE:**
>
> **Exercise 2 (Four messages in ten uses of an erasure channel)**  
>
> Use the [binary erasure channel](channel-capacity.llms.md#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$ ten times, with [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) [inputs](channel-capacity.llms.md#def-channel).
>
> Compute the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 1](#thm-random-coding-bound) for $M = 4$ messages and the threshold $t = 5$ on the [information density](#def-information-density).

> **NOTE:**
>
> *Solution 2*.
>
> By [Solution 1](#sol-erasure-information-density), each digit that arrives adds $1$ to the sum of the [information densities](#def-information-density), and each erased digit adds $0$. The sum is therefore the number of digits that arrive. That number is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial) with $10$ trials and success [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$.
>
> Show code
>
> ``` downlit
> low_score <- pbinom(5, size = 10, prob = 0.8)
> other_codewords <- (4 - 1) * 2^(-5)
> c(low_score, other_codewords, low_score + other_codewords)
> #> [1] 0.0327935 0.0937500 0.1265435
> ```
>
> The first number is the probability that at most $5$ digits arrive. The second is the term for the three other [codewords](channel-capacity.llms.md#def-channel-code). Their sum is the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound). Some [channel code](channel-capacity.llms.md#def-channel-code) with four messages and ten uses is therefore wrong at most about 13% of the time. That percentage is an [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) over its messages.

# 3 The better half of a code

> **NOTE:**
>
> **Lemma 2 (The better half of a code has a small maximal error)**  
>
> Let a $(2M, n)$ [channel code](channel-capacity.llms.md#def-channel-code) have [average probability of error](#def-average-probability-of-error) ${\bar{\lambda}}$. Then the better half of its messages gives an $(M, n)$ channel code whose [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) is at most twice as large as ${\bar{\lambda}}$:
>
> $$\lambda^{\mathopen{}\left(n\right)\mathclose{}} \le 2{\bar{\lambda}}. \tag{12}$$

> **NOTE:**
>
> *Proof*. Let $\lambda_{w}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the decoder is wrong when message $w$ is sent. Suppose that more than $M$ of the $2M$ messages had $\lambda_{w} > 2{\bar{\lambda}}$. Then
>
> $$\sum_{w=1}^{2M} \lambda_{w} > M \cdot 2{\bar{\lambda}}= 2M{\bar{\lambda}}, \tag{13}$$
>
> but the sum is exactly $2M{\bar{\lambda}}$, because ${\bar{\lambda}}$ is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of its $2M$ terms. So at least $M$ messages have $\lambda_{w} \le 2{\bar{\lambda}}$.
>
> Keep $M$ of those messages with their codewords, and keep the decoder, except that its [guess](fano-inequality.llms.md#def-guess) is some kept message whenever it used to be a dropped one. No kept message is decoded wrongly more often than before.

> **NOTE:**
>
> **Example 6 (Two of four messages)**  
>
> The [channel code](channel-capacity.llms.md#def-channel-code) of [Example 4](#exm-average-probability-of-error) has [average probability of error](#def-average-probability-of-error) $0.12$. On its two best messages the decoder is wrong with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.01$ and $0.02$. So the [code](channel-capacity.llms.md#def-channel-code) with those two messages has [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) at most $0.02$, well under the $0.24$ that [Lemma 2](#lem-better-half-of-a-code) allows.

> **NOTE:**
>
> **Exercise 3 (The best three quarters of a code)**  
>
> A $(4M, n)$ [channel code](channel-capacity.llms.md#def-channel-code) has [average probability of error](#def-average-probability-of-error) ${\bar{\lambda}}$. Drop the $M$ messages that its decoder gets wrong most often, as [Lemma 2](#lem-better-half-of-a-code) drops half of them.
>
> Find an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) of the remaining [channel code](channel-capacity.llms.md#def-channel-code).

> **NOTE:**
>
> *Solution 3*.
>
> An [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) is $4{\bar{\lambda}}$. Let $\lambda_{w}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the decoder is wrong when message $w$ is sent. Suppose that more than $M$ of the $4M$ messages had $\lambda_{w} > 4{\bar{\lambda}}$. Then
>
> $$\sum_{w=1}^{4M} \lambda_{w} > M \cdot 4{\bar{\lambda}}= 4M{\bar{\lambda}}, \tag{14}$$
>
> but the sum is exactly $4M{\bar{\lambda}}$. So no more than $M$ messages have $\lambda_{w} > 4{\bar{\lambda}}$. The $M$ dropped messages include all of them.
>
> Keeping more messages weakens the guarantee: the [lemma about the better half of a code](#lem-better-half-of-a-code) has the upper bound $2{\bar{\lambda}}$.

# 4 Codes below capacity

Three results combine into a proof of part 1 of the [noisy-channel coding theorem](channel-capacity.llms.md#thm-channel-coding): [Proposition 1](#prp-mean-information-density), [Theorem 1](#thm-random-coding-bound), and [Lemma 2](#lem-better-half-of-a-code).

> **NOTE:**
>
> *Proof*.
>
> Let $R < C$, where $C$ is the [capacity](channel-capacity.llms.md#def-channel-capacity), and let $M_n = {\mathopen{}\left\lceil 2^{nR}\right\rceil\mathclose{}}$. When $R$ is not positive, $M_n$ is $1$, and a [code](channel-capacity.llms.md#def-channel-code) with one message is never wrong. So let $R$ be positive.
>
> Choose an [input](channel-capacity.llms.md#def-channel) $X$ whose [mutual information](mutual-information.llms.md#def-mutual-information) with the output $Y$ is $C$, and choose $\gamma \in (R, C)$. Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) copies of $X$, with outputs $Y_1, \ldots, Y_n$. Take $2 M_n$ messages and $t = n\gamma$ in [Theorem 1](#thm-random-coding-bound). The [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) gives a code whose [average probability of error](#def-average-probability-of-error) is at most
>
> $$\delta_n \stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(\frac{1}{n} \sum_{j=1}^ni(X_j; Y_j) \le \gamma\right)\mathclose{}} + 2 M_n \, 2^{-n\gamma}. \tag{15}$$
>
> **The first term tends to** $0$. The [information densities](#def-information-density) $i(X_j; Y_j)$ are IID with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and their [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $C$ by [Proposition 1](#prp-mean-information-density). By the [weak law of large numbers](https://morrison-lab.github.io/pds/limit-theorems.html#thm-wlln), their average [converges in probability](https://morrison-lab.github.io/pds/limit-theorems.html#def-convergence-in-probability) to $C$, which is above $\gamma$. (If their [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is $0$, the average equals $C$.)
>
> **The second term tends to** $0$. Rounding up adds less than $1$, and $2^{nR}$ is at least $1$:
>
> $$\begin{aligned}
> 2 M_n \, 2^{-n\gamma}
> &\le 2 \cdot 2^{-n\gamma} \mathopen{}\left(1 + 2^{nR}\right)\mathclose{} \\
> &\le 4 \cdot 2^{nR} \, 2^{-n\gamma} \\
> &= 4 \cdot 2^{-n(\gamma - R)}.
> \end{aligned}
> \tag{16}$$
>
> The [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is negative, so this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) tends to $0$.
>
> So $\delta_n$ tends to $0$. [Lemma 2](#lem-better-half-of-a-code) turns each code into an $(M_n, n)$ code with [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) at most $2 \delta_n$, which tends to $0$ too.

> **NOTE:**
>
> *Remark 1* (Source and other proofs). The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 1](#thm-random-coding-bound) is close to one that Shannon ([1957](#ref-shannon1957certain)) proved. Cover and Thomas ([2006, sec. 7.7](#ref-cover2006elements)) use a different decoder, which looks for a codeword that is typical together with the outputs.
>
> A [random](https://morrison-lab.github.io/pds/notation.html#def-random) [code](channel-capacity.llms.md#def-channel-code) shows that good codes exist, and it does not give a practical one: its decoder compares the outputs with every codeword, and the number of codewords grows exponentially with $n$. [LDPC codes](ldpc-codes.llms.md#def-ldpc-code) have decoders that take far fewer steps.

> **NOTE:**
>
> **Exercise 4 (The rate of the better half)**  
>
> The proof of part 1 of the [noisy-channel coding theorem](channel-capacity.llms.md#thm-channel-coding) draws a [channel code](channel-capacity.llms.md#def-channel-code) with $2M_n$ messages. It keeps the better $M_n$ of them.
>
> By how much does dropping the other half lower the [rate](channel-capacity.llms.md#def-code-rate)?

> **NOTE:**
>
> *Solution 4*.
>
> Both [codes](channel-capacity.llms.md#def-channel-code) use the [channel](channel-capacity.llms.md#def-channel) $n$ times, so the [rate](channel-capacity.llms.md#def-code-rate) falls by
>
> $$\begin{aligned}
> \frac{\log_2 (2 M_n)}{n} - \frac{\log_2 M_n}{n}
> &= \frac{1 + \log_2 M_n - \log_2 M_n}{n}
> && \text{(} \log_2 2 = 1 \text{)} \\
> &= \frac{1}{n}
> && \text{(subtract)}
> \end{aligned}
> \tag{17}$$
>
> [bits](entropy.llms.md#def-bit) per channel use. This drop in rate [tends to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $n$ grows, so long codes can reach the same rates as before.

# Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 7](#ref-cover2006elements)): a proof of the [channel coding theorem](channel-capacity.llms.md#thm-channel-coding) that draws the [code](source-coding.llms.md#def-code) [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
> - MacKay ([2003, chap. 10](#ref-mackay2003information)): a proof of the [channel coding theorem](channel-capacity.llms.md#thm-channel-coding) by the same method.

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Shannon, Claude E. 1957. “Certain Results in Coding Theory for Noisy Channels.” *Information and Control* 1 (1): 6–25. <https://doi.org/10.1016/S0019-9958(57)90039-6>.

Back to top
