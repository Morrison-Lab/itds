# Min-entropy

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:47:32 (PST)

The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal). Other summaries of its [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) answer other questions. This page adds the smallest of them, the [min-entropy](#def-min-entropy), to the [collision entropy](entropy.llms.md#def-renyi-entropy).

## 1 Min-entropy

> **NOTE:**
>
> **Definition 1 (Min-entropy)** The **min-entropy** of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the reciprocal of the largest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $X$ takes any one value:
>
> $${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} = -\log \max_x {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}. \tag{1}$$
>
> It is the limiting case of the [Rényi entropy](entropy.llms.md#def-renyi-entropy) of order $\alpha$ ([Rényi 1961](#ref-renyi1961measures)), which approaches it as $\alpha \to \infty$.

> **NOTE:**
>
> **Example 1 (Min-entropy of a three-valued random variable)**  
>
> Let $X$ take three values with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, $1/4$ and $1/4$. The R chunk below finds the largest probability and the [min-entropy](#def-min-entropy), with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).
>
> Show code
>
> ``` downlit
> p <- c(1 / 2, 1 / 4, 1 / 4)
> max_prob <- max(p)
> min_entropy <- -log2(max_prob)
> c(max_prob = max_prob, min_entropy = min_entropy)
> #>    max_prob min_entropy 
> #>         0.5         1.0
> ```
>
> The largest probability is $0.5$, so the min-entropy is ${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit).

> **NOTE:**
>
> **Theorem 1 (The min-entropy is at most the collision entropy)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv). Then the [min-entropy](#def-min-entropy) is at most the [collision entropy](entropy.llms.md#def-renyi-entropy):
>
> $${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} \le {\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}}. \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $p_{\max} = \max_x {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}$. Each [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}$ is at most $p_{\max}$, so ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}^2 \le p_{\max} \, {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}$. Sum over the values $x$:
>
> $$\sum_x {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}^2 \le p_{\max} \sum_x {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}. \tag{3}$$
>
> The probabilities sum to $1$, so the [collision probability](entropy.llms.md#def-collision-probability) is at most $p_{\max}$:
>
> $$\mathbb{P}(X = X') = \sum_x {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}^2 \le p_{\max}. \tag{4}$$
>
> The function $-\log$ is decreasing, so taking it of both sides flips the comparison:
>
> $$-\log \mathbb{P}(X = X') \ge -\log p_{\max}. \tag{5}$$
>
> The left side is ${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}}$ and the right side is ${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 2 (Three entropies of one random variable)** The R chunk below computes the [min-entropy](#def-min-entropy), the [collision entropy](entropy.llms.md#def-renyi-entropy) and the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) of [Example 1](#exm-min-entropy).
>
> Show code
>
> ``` downlit
> p <- c(1 / 2, 1 / 4, 1 / 4)
> min_entropy <- -log2(max(p))
> collision_entropy <- -log2(sum(p^2))
> shannon_entropy <- -sum(p * log2(p))
> c(
>   min_entropy = min_entropy,
>   collision_entropy = collision_entropy,
>   shannon_entropy = shannon_entropy
> )
> #>       min_entropy collision_entropy   shannon_entropy 
> #>          1.000000          1.415037          1.500000
> ```
>
> The values rise from $1$ to $1.415$ to $1.5$ [bits](entropy.llms.md#def-bit), as [Theorem 1](#thm-min-entropy-at-most-collision-entropy) and the [collision entropy bound](entropy.llms.md#thm-collision-entropy-at-most-entropy) say.
>
> [Figure 1](#fig-three-entropies) changes the largest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). One value has the probability on the horizontal axis, and the other two values share the rest equally. By the same two results, the three entropies keep their order everywhere. The figure also shows them equal at its two ends: when all three values are equally probable, and when one value is certain.
>
> Show code
>
> ``` downlit
> largest_prob <- seq(1 / 3, 0.999, length.out = 300)
> other_prob <- (1 - largest_prob) / 2
> largest_part <- largest_prob * log2(largest_prob)
> other_part <- 2 * other_prob * log2(other_prob)
> square_sum <- largest_prob^2 + 2 * other_prob^2
> entropy_curves <- cbind(
>   -(largest_part + other_part),
>   -log2(square_sum),
>   -log2(largest_prob)
> )
> curve_colors <- c("#0072B2", "#E69F00", "#009E73")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = largest_prob,
>   y = entropy_curves,
>   type = "l",
>   lty = 1:3,
>   lwd = 2.5,
>   col = curve_colors,
>   ylim = c(0, 1.6),
>   bty = "l",
>   xlab = "Largest probability",
>   ylab = "Entropy (bits)"
> )
> points(
>   x = rep(max(p), 3),
>   y = c(shannon_entropy, collision_entropy, min_entropy),
>   pch = 19,
>   col = curve_colors
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lty = 1:3,
>   lwd = 2.5,
>   col = curve_colors,
>   legend = c("entropy", "collision entropy", "min-entropy")
> )
> par(old_par)
> ```
>
> [![Line chart of three entropies in bits against the largest probability of a three-valued random variable, from one third to 1. All three curves start at about 1.58 bits and end at 0. In between, the entropy is the highest curve, the collision entropy is in the middle, and the min-entropy is the lowest. Points at a largest probability of 0.5 mark 1.5, about 1.42, and 1 bit.](min-entropy_files/figure-html/three-entropies-1.svg)](min-entropy_files/figure-html/three-entropies-1.svg "Figure 1: Three entropies of a three-valued random variable, with a dot on each curve for the one in Example 1.")
>
> Figure 1: Three [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a three-valued [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable), with a dot on each curve for the one in [Example 1](#exm-min-entropy).

> **NOTE:**
>
> *Remark 1* (Min-entropy measures the chance of a single guess). Anyone with one try at the value of $X$ should pick its most probable value, and that pick is right with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-{\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}}}$. So a [min-entropy](#def-min-entropy) of $k$ [bits](entropy.llms.md#def-bit) says that no guess succeeds with probability above $2^{-k}$. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) gives no such guarantee, because it can be large while one value is very likely. This one-guess guarantee is why min-entropy is the measure of a secret’s unpredictability.

## 2 Exercises

> **NOTE:**
>
> **Exercise 1 (Entropy and min-entropy of a password)** Half of the users of a system keep the default password. Each of the other users has a password chosen from $2^{20}$ further passwords, all with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $X$ be the password of a user [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
>
> Find the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and the [min-entropy](#def-min-entropy) of $X$ in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Solution 1*. The default password has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$. Each of the others has probability $\frac{1}{2} \cdot 2^{-20} = 2^{-21}$. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) the [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of these values:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= \frac{1}{2} \log_2 2 + 2^{20} \cdot 2^{-21} \log_2 2^{21} && \text{(one default, } 2^{20} \text{ others)} \\
> &= \frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 21 && \text{(evaluate the logarithms)} \\
> &= 11. && \text{(add)}
> \end{aligned}
> \tag{6}$$
>
> The [min-entropy](#def-min-entropy) uses only the largest probability:
>
> $${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} = -\log_2 \frac{1}{2} = 1. \tag{7}$$
>
> So $X$ has $11$ [bits](entropy.llms.md#def-bit) of entropy and only $1$ bit of min-entropy.

> **NOTE:**
>
> **Exercise 2 (One guess at the password)** An attacker gets a single [guess](fano-inequality.llms.md#def-guess) at the password $X$ of [Exercise 1](#exr-min-entropy-common-password).
>
> Which tells the attacker their best chance of success, the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ or its [min-entropy](#def-min-entropy)?

> **NOTE:**
>
> *Solution 2*. The [min-entropy](#def-min-entropy) does. By [Remark 1](#rem-min-entropy-guessing), the best [guess](fano-inequality.llms.md#def-guess) succeeds with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-1} = 1/2$: the attacker tries the default password.
>
> Someone who read the $11$ [bits](entropy.llms.md#def-bit) of [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in the same way would expect a chance of $2^{-11}$, about one in two thousand.

> **NOTE:**
>
> **Exercise 3 (Min-entropies of independent variables add)** Let $X$ and $Y$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv).
>
> Show that the [min-entropy](#def-min-entropy) of the pair is the sum of their min-entropies:
>
> $${\mathbb{H}_{\infty}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}_{\infty}\mathopen{}\left(Y\right)\mathclose{}}. \tag{8}$$

> **NOTE:**
>
> *Solution 3*. Let $x^*$ be a most probable value of $X$, and let $y^*$ be a most probable value of $Y$. [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) values $x$ and $y$,
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(X= x, Y= y\right)\mathclose{}}
> &= {\mathbb{P}\mathopen{}\left(X= x\right)\mathclose{}} \, {\mathbb{P}\mathopen{}\left(Y= y\right)\mathclose{}} && \text{(independence)} \\
> &\le {\mathbb{P}\mathopen{}\left(X= x^*\right)\mathclose{}} \, {\mathbb{P}\mathopen{}\left(Y= y^*\right)\mathclose{}}. && \text{(largest of each factor)}
> \end{aligned}
> \tag{9}$$
>
> The values $x= x^*$ and $y= y^*$ give equality, so the right side is the largest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of any pair. Put it into the [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [min-entropy](#def-min-entropy):
>
> $$\begin{aligned}
> {\mathbb{H}_{\infty}\mathopen{}\left(X, Y\right)\mathclose{}}
> &= -\log \mathopen{}\left[{\mathbb{P}\mathopen{}\left(X= x^*\right)\mathclose{}} \, {\mathbb{P}\mathopen{}\left(Y= y^*\right)\mathclose{}}\right]\mathclose{} && \text{(largest probability of a pair)} \\
> &= -\log {\mathbb{P}\mathopen{}\left(X= x^*\right)\mathclose{}} - \log {\mathbb{P}\mathopen{}\left(Y= y^*\right)\mathclose{}} && \text{(logarithm of a product)} \\
> &= {\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}_{\infty}\mathopen{}\left(Y\right)\mathclose{}}. && \text{(definition of min-entropy)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Proposition 1 (The min-entropies of independent variables add)** If $X$ and $Y$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), then the [min-entropy](#def-min-entropy) of the pair is the sum of their min-entropies:
>
> $${\mathbb{H}_{\infty}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}_{\infty}\mathopen{}\left(Y\right)\mathclose{}}. \tag{11}$$

> **NOTE:**
>
> *Proof*. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a pair is a product of two factors that are at least zero, one that depends only on $x$ and one that depends only on $y$, so each factor can be made as large as possible separately:
>
> $$\begin{aligned}
> \max_{x, y} {\mathbb{P}\mathopen{}\left(X= x, Y= y\right)\mathclose{}}
> &= \max_{x, y} \mathopen{}\left[{\mathbb{P}\mathopen{}\left(X= x\right)\mathclose{}} \, {\mathbb{P}\mathopen{}\left(Y= y\right)\mathclose{}}\right]\mathclose{} && \text{(independence)} \\
> &= \mathopen{}\left[\max_x{\mathbb{P}\mathopen{}\left(X= x\right)\mathclose{}}\right]\mathclose{} \mathopen{}\left[\max_y{\mathbb{P}\mathopen{}\left(Y= y\right)\mathclose{}}\right]\mathclose{}. && \text{(separate factors)}
> \end{aligned}
> \tag{12}$$
>
> Take $-\log$ of both sides. The left side becomes ${\mathbb{H}_{\infty}\mathopen{}\left(X, Y\right)\mathclose{}}$, and the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the product on the right is a sum of two logarithms, which gives ${\mathbb{H}_{\infty}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}_{\infty}\mathopen{}\left(Y\right)\mathclose{}}$. [Solution 3](#sol-min-entropy-independent) reaches the same result from a most probable value of each variable.

> **NOTE:**
>
> **Example 3 (Guessing two passwords)**  
>
> Two users of the system in [Exercise 1](#exr-min-entropy-common-password) choose their passwords [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt). Each password has a [min-entropy](#def-min-entropy) of $1$ [bit](entropy.llms.md#def-bit), so by [Proposition 1](#prp-min-entropy-independent) the pair has a min-entropy of $1 + 1 = 2$ bits. An attacker who [guesses](fano-inequality.llms.md#def-guess) both passwords at once is right with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2^{-2} = 1/4$. Guessing the default password for both users reaches that limit.

## Further reading

> **NOTE:**
>
> - Leinster ([2021, sec. 4.3](#ref-leinster2021entropy)): [Rényi entropies](entropy.llms.md#def-renyi-entropy), and what each one measures about a community of species. A free copy is on [arXiv](https://arxiv.org/abs/2012.02113).

## References

Leinster, Tom. 2021. *Entropy and Diversity: The Axiomatic Approach*. Cambridge University Press. <https://doi.org/10.1017/9781108963558>.

Rényi, Alfréd. 1961. “On Measures of Entropy and Information.” In *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, Volume 1: Contributions to the Theory of Statistics*, edited by Jerzy Neyman. University of California Press. <https://projecteuclid.org/euclid.bsmsp/1200512181>.

Back to top
