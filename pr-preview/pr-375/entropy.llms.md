# Surprisal and conditional entropy

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 13:54:47 (PST)

This page builds on the definitions of [entropy, cross-entropy and Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#sec-entropy) in *[Probability for Data Science](https://morrison-lab.github.io/pds/)*.

## 1 Surprisal

> **NOTE:**
>
> **Definition 1 (Rarity)** The **rarity** of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of its [probability mass](https://morrison-lab.github.io/pds/random-variables.html#def-pmf):
>
> $${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{\mathbb{P}(X=x)}. \tag{1}$$
>
> For a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) $X$ with [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{p}$, the rarity of a value $x$ is the reciprocal of the density:
>
> $${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{\mathbb{p}(x)}. \tag{2}$$
>
> When the mass or the density is $0$, the rarity is $\infty$.

> **NOTE:**
>
> **Example 1 (Rarity of the outcomes of a die)**  
>
> Let $X$ be the roll of a fair six-sided die. Each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/6$.
>
> Show code
>
> ``` downlit
> rarity <- function(p) 1 / p
> p_fair <- 1 / 6
> p_loaded_six <- 1 / 2
> p_loaded_other <- (1 - p_loaded_six) / 5
> rarity_fair <- rarity(p_fair)
> rarity_loaded_six <- rarity(p_loaded_six)
> rarity_loaded_other <- rarity(p_loaded_other)
> rarities <- c(
>   fair = rarity_fair,
>   loaded_six = rarity_loaded_six,
>   loaded_other = rarity_loaded_other
> )
> rarities
> #>         fair   loaded_six loaded_other 
> #>            6            2           10
> ```
>
> So each face of the fair die has [rarity](#def-rarity) ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} = 6$: one roll in six.
>
> Suppose the die is loaded so that a six has probability $1/2$. Then ${\mathbb{r}\mathopen{}\left(6\right)\mathclose{}} = 2$. If the other five faces share the rest equally, each has ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} = 10$. The more probable an outcome, the lower its rarity.

> **NOTE:**
>
> *Remark 1* (Source of the name). Leinster writes that, for a community whose $i$th species has relative abundance $p_i$, “$1/p_i$ is a measure of its rarity or specialness” ([Leinster 2021, sec. 2.4](#ref-leinster2021entropy), p. 52). The name “rarity” for the reciprocal of a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is borrowed from there.

> **NOTE:**
>
> *Remark 2* (Rarity and odds). Let $x$ be a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, and let $A$ be the [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $X = x$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p = \mathbb{P}(X=x)$. The [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) in favour of $A$ are $p / (1 - p)$, and the odds against $A$ are $(1 - p) / p$ ([Grinstead and Snell 1997](#ref-grinstead1997introduction), Definition 1.4). The [rarity](#def-rarity) of $x$ is ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} = 1/p$, so the odds against $A$ are ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} - 1$.
>
> Show code
>
> ``` downlit
> p_value <- c(1 / 4, 1 / 100, 1)
> rarity_value <- 1 / p_value
> odds_against <- (1 - p_value) / p_value
> rarity_value - odds_against
> #> [1] 1 1 1
> rarity_value
> #> [1]   4 100   1
> odds_against
> #> [1]  3 99  0
> ```
>
> The first printed line shows that, for each $p$, the rarity of the value exceeds the odds against its event by exactly $1$. A value with probability $1/4$ has rarity $4$, and its event has odds of $3$ to $1$ against. The two differ by exactly $1$, so they are relatively close when the rarity is large. At $p = 1$ the rarity is $1$ and the odds against are $0$, but the odds in favour divide by zero.
>
> The odds compare an event with its [complement](https://morrison-lab.github.io/pds/probability-basics.html#def-complement), and the odds against take values in $[0, \infty)$ when $p$ is above $0$. At $p = 0$, the odds against and the rarity divide by zero, and both tend to $\infty$ as $p$ decreases to $0$. For a value of a discrete random variable with $p$ above $0$, the rarity takes values in $[1, \infty)$. For a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv), the event $X = x$ for a single value has probability $0$, so its odds against and $1/\mathbb{P}(X=x)$ are not defined, but the rarity of the value is defined from the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf). An event such as $X \le c$ can have a probability above $0$, so it can have odds.

> **NOTE:**
>
> **Theorem 1 (Surprisal of a discrete value is the logarithm of the rarity)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $x$ be a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of $X$ with $\mathbb{P}(X=x) > 0$. Then the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of its [rarity](#def-rarity):
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = {\operatorname{log}\mathopen{}\left\{{\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}. \tag{3}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{P}(X=x)\right\}\mathclose{}} && \text{(definition of surprisal)} \\
> &= {\operatorname{log}\mathopen{}\left\{\frac{1}{\mathbb{P}(X=x)}\right\}\mathclose{}} && \text{(logarithm of a reciprocal)} \\
> &= {\operatorname{log}\mathopen{}\left\{{\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}. && \text{(definition of rarity)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (Surprisal of two faces of a loaded die)**  
>
> In the loaded die of [Example 1](#exm-rarity-die), a six has [rarity](#def-rarity) $2$ and a one has rarity $10$. Their [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) are the logarithms of these two numbers ([Equation 3](#eq-surprisal)):
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(6\right)\mathclose{}} &= \log_2 2, \\
> {\mathbb{s}\mathopen{}\left(1\right)\mathclose{}} &= \log_2 10.
> \end{aligned}
> \tag{5}$$
>
> The first is $1$. The second is about $3.32$. The one is five times as rare as the six, and its surprisal is larger by $\log_2 5 \approx 2.32$.

> **NOTE:**
>
> **Proposition 1 (Surprisal is 1 exactly when the probability is one over the base)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $x$ be a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of $X$ with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X= x)$. Let the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) have a base $b$ greater than $1$. Then the surprisal of $x$ is $1$ exactly when $x$ has probability $1/b$:
>
> $$\mathopen{}\left({\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = 1\right)\mathclose{} \iff \mathopen{}\left(\mathbb{P}(X= x) = \frac{1}{b}\right)\mathclose{}. \tag{6}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \mathopen{}\left({\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = 1\right)\mathclose{}
> &\iff \mathopen{}\left(\log_b {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} = 1\right)\mathclose{} && \text{(surprisal is the logarithm of the rarity)} \\
> &\iff \mathopen{}\left({\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} = b\right)\mathclose{} && \text{(definition of the logarithm)} \\
> &\iff \mathopen{}\left(\mathbb{P}(X= x) = \frac{1}{b}\right)\mathclose{}. && \text{(definition of rarity)}
> \end{aligned}
> \tag{7}$$
>
> The first line is [Theorem 1](#thm-surprisal-log-rarity), and the last holds because [rarity](#def-rarity) is one over the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).

> **NOTE:**
>
> **Example 3 (Three bases for the logarithm)** One toss of a fair coin gives each side [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, one roll of a fair die gives each face probability $1/6$, and one decimal digit drawn [uniformly at random](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) takes each value with probability $1/10$. By [Proposition 1](#prp-surprisal-one-unit), each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) of the coin, the die, and the digit has [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) $1$ when the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) has base $2$, $6$, and $10$, in that order. [Figure 1](#fig-surprisal-one-unit) marks the three probabilities, each on the curve for its base.
>
> Show code
>
> ``` downlit
> bases <- c(2, 6, 10)
> value_prob <- seq(0.01, 1, length.out = 400)
> surprisal_curves <- vapply(
>   X = bases,
>   FUN = function(base) -log(x = value_prob, base = base),
>   FUN.VALUE = numeric(length(value_prob))
> )
> base_colors <- c("#0072B2", "#E69F00", "#009E73")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = value_prob,
>   y = surprisal_curves,
>   type = "l",
>   lty = 1:3,
>   lwd = 2.5,
>   col = base_colors,
>   ylim = c(0, 5),
>   bty = "l",
>   xlab = "Probability of the value",
>   ylab = "Surprisal"
> )
> abline(h = 1, lty = 2, col = "gray50")
> points(x = 1 / bases, y = rep(1, 3), pch = 19, col = base_colors)
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lty = 1:3,
>   lwd = 2.5,
>   col = base_colors,
>   legend = paste("base", bases)
> )
> par(old_par)
> ```
>
> [![Line chart of surprisal against probability for logarithms with base 2, 6 and 10. Each curve falls steeply near probability 0 and reaches 0 at probability 1. The base 2 curve is the highest and the base 10 curve is the lowest. A dashed horizontal line at surprisal 1 meets the curves at probabilities one half, one sixth and one tenth.](entropy_files/figure-html/surprisal-one-unit-1.svg)](entropy_files/figure-html/surprisal-one-unit-1.svg "Figure 1: Surprisal of a value for three bases, with a dot where each curve reaches 1.")
>
> Figure 1: [Surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) for three bases, with a dot where each curve reaches $1$.

> **NOTE:**
>
> **Definition 2 (Bit (shannon))** A **bit**, also called a **shannon** (symbol Sh) ([International Electrotechnical Commission 2008](#ref-iec80000132008)), is the unit of information when the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), and in every quantity built from it, has base $2$.
>
> For a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X= x)$, the surprisal in bits is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log_2 \mathbb{P}(X= x). \tag{8}$$
>
> By [Proposition 1](#prp-surprisal-one-unit), one bit is the surprisal of a value with probability $1/2$.
>
> In words, a bit is the surprisal of the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) of one trial whose two [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) are equally likely, such as one toss of a fair coin.

> **NOTE:**
>
> **Example 4 (Surprisal and rarity of a value with probability one quarter)** Take a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$:
>
> Show code
>
> ``` downlit
> p_four <- 1 / 4
> rarity_four <- 1 / p_four
> surprisal_four <- log2(rarity_four)
> surprisal_four
> #> [1] 2
> ```
>
> It has [rarity](#def-rarity) $4$ by definition. By [Theorem 1](#thm-surprisal-log-rarity), its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) is the base-2 [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of that rarity, $2$ [bits](#def-bit).

> **NOTE:**
>
> **Corollary 1 (The rarity of a discrete value with positive probability is at least one)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $x$ be a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of $X$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), $\mathbb{P}(X=x) > 0$. Then the [rarity](#def-rarity) of $x$ is at least $1$:
>
> $${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}} \ge 1. \tag{9}$$
>
> Equality holds exactly when $\mathbb{P}(X=x) = 1$.

> **NOTE:**
>
> *Proof*. By [Definition 1](#def-rarity), and since a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is at most $1$:
>
> $$\begin{aligned}
> {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}
> &= \frac{1}{\mathbb{P}(X=x)}
> && \text{(definition of the rarity)} \\
> &\ge \frac{1}{1}
> && \text{(} \mathbb{P}(X=x) \in (0, 1] \text{, and } 1/p \text{ is decreasing for } p > 0 \text{)} \\
> &= 1.
> &&
> \end{aligned}
> \tag{10}$$
>
> Since $1/p$ is strictly decreasing for $p > 0$, the middle step is an equality exactly when $\mathbb{P}(X=x) = 1$. By [Theorem 1](#thm-surprisal-log-rarity), the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of its [rarity](#def-rarity). When the base of that logarithm is greater than 1, such as 2 or $\text{e}$, the logarithm function with that base is increasing and equals 0 at 1, so the [lower bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of 1 on the rarity in [Equation 9](#eq-rarity-discrete-at-least-one) gives
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \ge 0. \tag{11}$$
>
> [*Probability for Data Science*](https://morrison-lab.github.io/pds/) proves this [nonnegativity of surprisal](https://morrison-lab.github.io/pds/entropy.html#cor-surprisal-discrete-nonnegative) directly from the [definition of the surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal).

> **NOTE:**
>
> **Example 5 (Rarities of a loaded coin)**  
>
> Let $X$ record one toss of a coin that lands heads ($X = 1$) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X=1) = 3/4$ and tails ($X = 0$) with probability $\mathbb{P}(X=0) = 1/4$. By [Definition 1](#def-rarity), the [rarity](#def-rarity) of heads is
>
> $${\mathbb{r}\mathopen{}\left(1\right)\mathclose{}} = \frac{1}{3/4} = \frac{4}{3}, \tag{12}$$
>
> and the rarity of tails is
>
> $${\mathbb{r}\mathopen{}\left(0\right)\mathclose{}} = \frac{1}{1/4} = 4. \tag{13}$$
>
> Both rarities are greater than $1$, as [Corollary 1](#cor-rarity-discrete-at-least-one) says, since neither value has probability $1$.
>
> If the coin instead always lands heads, then $\mathbb{P}(X=1) = 1$, and the rarity of heads is ${\mathbb{r}\mathopen{}\left(1\right)\mathclose{}} = 1$, the case of equality.

> **NOTE:**
>
> **Example 6 (Counting bits with fair coins)** One toss of a fair coin has $2$ equally likely [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and one binary digit is enough to record which one happened. Two tosses have $4$ outcomes, and two binary digits record them. In general, $k$ tosses have $n = 2^k$ equally likely outcomes, and $k = \log_2 n$ binary digits record them.
>
> Each of those $n$ outcomes has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p = 1/n$, so
>
> $$\begin{aligned}
> k
> &= \log_2 n \\
> &= \log_2 \frac{1}{p} \\
> &= -\log_2 p,
> \end{aligned}
> \tag{14}$$
>
> which, by the [definition of surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of any one of them, in [bits](#def-bit).
>
> Ten tosses that all land heads have probability $2^{-10}$, so
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(\text{ten heads}\right)\mathclose{}}
> &= -\log_2 2^{-10} \\
> &= 10 \text{ bits}.
> \end{aligned}
> \tag{15}$$
>
> [Figure 2](#fig-surprisal-coins) draws the case of three tosses, with one binary digit for each toss.
>
> Show code
>
> ``` downlit
> # every sequence of three tosses, as a path through a tree
> n_tosses <- 3
> node_height <- function(depth, index) {
>   (index + 0.5) * 2^(n_tosses - depth)
> }
> old_par <- par(mar = c(3, 0.5, 0.5, 0.5))
> plot(
>   x = NULL,
>   xlim = c(0, n_tosses + 0.4),
>   ylim = c(2^n_tosses, 0),
>   axes = FALSE,
>   ann = FALSE
> )
> for (depth in seq_len(n_tosses)) {
>   index <- seq_len(2^depth) - 1
>   parent_height <- node_height(depth - 1, index %/% 2)
>   child_height <- node_height(depth, index)
>   segments(
>     x0 = depth - 1,
>     y0 = parent_height,
>     x1 = depth,
>     y1 = child_height,
>     lwd = 2,
>     col = ifelse(index %% 2 == 0, yes = "#0072B2", no = "#D55E00")
>   )
>   text(
>     x = depth - 0.5,
>     y = (parent_height + child_height) / 2,
>     labels = index %% 2,
>     pos = ifelse(index %% 2 == 0, yes = 3, no = 1)
>   )
> }
> digits <- sapply(
>   X = 2^((n_tosses:1) - 1),
>   FUN = function(place) index %/% place %% 2
> )
> codes <- apply(X = digits, MARGIN = 1, FUN = paste0, collapse = "")
> text(x = n_tosses, y = child_height, labels = codes, pos = 4)
> axis(
>   side = 1,
>   at = seq_len(n_tosses) - 0.5,
>   labels = paste("toss", seq_len(n_tosses)),
>   tick = FALSE
> )
> par(old_par)
> ```
>
> [![A tree that grows from left to right. The start splits into two branches, each branch splits in two again, and each of the four new branches splits in two once more. The eight ends are labeled with the binary numbers from 000 to 111. Each upper branch is a head, labeled 0, and each lower branch is a tail, labeled 1.](entropy_files/figure-html/surprisal-coins-1.svg)](entropy_files/figure-html/surprisal-coins-1.svg "Figure 2: The eight equally likely results of three tosses of a fair coin. A head adds the digit 0 and a tail adds the digit 1, so three digits name each result.")
>
> Figure 2: The eight equally likely results of three tosses of a fair coin. A head adds the digit $0$ and a tail adds the digit $1$, so three digits name each result.

> **NOTE:**
>
> **Theorem 2 (Surprisal as a logarithm to base one half)** For a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ with $\mathbb{P}(X=x) > 0$, the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) in [bits](#def-bit) is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = \log_{1/2} \mathbb{P}(X=x). \tag{16}$$

> **NOTE:**
>
> *Proof*. Write $p = \mathbb{P}(X=x)$. The [change of base formula](https://morrison-lab.github.io/mds/algebra-exponentials.html#rem-logarithm-formula) gives
>
> $$\log_b y = \frac{{\operatorname{log}\mathopen{}\left\{y\right\}\mathclose{}}}{{\operatorname{log}\mathopen{}\left\{b\right\}\mathclose{}}} \tag{17}$$
>
> for $y > 0$ and $b > 0$ with $b \ne 1$. With $b = 1/2$ and $y = p$,
>
> $$\begin{aligned}
> \log_{1/2} p
> &= \frac{{\operatorname{log}\mathopen{}\left\{p\right\}\mathclose{}}}{{\operatorname{log}\mathopen{}\left\{1/2\right\}\mathclose{}}} \\
> &= \frac{{\operatorname{log}\mathopen{}\left\{p\right\}\mathclose{}}}{-{\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}}} \\
> &= -\frac{{\operatorname{log}\mathopen{}\left\{p\right\}\mathclose{}}}{{\operatorname{log}\mathopen{}\left\{2\right\}\mathclose{}}} \\
> &= -\log_2 p \\
> &= {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}.
> \end{aligned}
> \tag{18}$$
>
> The step from the third to the fourth line is the change of base formula with $b = 2$, and the last step is the [definition of surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal).

> **NOTE:**
>
> **Example 7 (Halvings of certainty for a loaded coin)**  
>
> A coin lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$. The chunk computes the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of heads in two ways: as $-\log_2 0.2$, and as $\log_{1/2} 0.2$.
>
> Show code
>
> ``` downlit
> p_heads <- 0.2
> from_base_two <- -log(x = p_heads, base = 2)
> from_base_half <- log(x = p_heads, base = 0.5)
> c(from_base_two, from_base_half)
> #> [1] 2.321928 2.321928
> ```
>
> Both give $2.322$ [bits](#def-bit) ([Theorem 2](#thm-surprisal-log-half)). Halving $1$ that many times gives $0.5^{2.322} = 0.2$, the probability of heads.

> **NOTE:**
>
> *Remark 3* (Surprisal as halvings of certainty). Start from certainty, [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$. Each halving multiplies the probability by $1/2$. After $s$ halvings the probability is $(1/2)^s$, and solving $(1/2)^s = p$ for $s$ gives $s = \log_{1/2} p$. This count is only motivation. [Theorem 2](#thm-surprisal-log-half) proves that this $s$ is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) in [bits](#def-bit). So the surprisal of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) is the number of times certainty must be halved to reach the probability of that value. When $p$ is not $(1/2)^k$ for a whole number $k$, the number of halvings is not a whole number.

> **NOTE:**
>
> **Definition 3 (Nat)** A **nat** is the unit of information when the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), and in every quantity built from it, is the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).
>
> For a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X= x)$, the surprisal in nats is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\ln \mathbb{P}(X= x). \tag{19}$$
>
> By [Proposition 1](#prp-surprisal-one-unit), one nat is the surprisal of a value with probability $1/\text{e}$, about $0.368$.

> **NOTE:**
>
> **Example 8 (One fair coin toss in nats)** By [Example 6](#exm-surprisal-coins) with $k = 1$, one toss of a fair coin landing heads has a [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $1$ [bit](#def-bit). In [nats](#def-nat), the same [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) has a surprisal of
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(\text{heads}\right)\mathclose{}}
> &= -\ln \tfrac{1}{2} \\
> &= \ln 2 \\
> &\approx 0.693 \text{ nats}.
> \end{aligned}
> \tag{20}$$
>
> [Figure 3](#fig-coin-nats) shows the surprisal of every [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), with bits on the left axis and nats on the right.
>
> Show code
>
> ``` downlit
> # one surprisal curve, read in two units
> probs <- seq(from = 1 / 32, to = 1, by = 0.001)
> old_par <- par(mar = c(4, 4, 1, 4.5), las = 1)
> plot(
>   x = probs,
>   y = -log2(probs),
>   type = "l",
>   lwd = 2.5,
>   col = "#0072B2",
>   xlim = c(0, 1),
>   ylim = c(0, 5),
>   xlab = "Probability of the outcome",
>   ylab = "Surprisal (bits)"
> )
> nats_ticks <- seq(from = 0, to = 3, by = 0.5)
> axis(side = 4, at = nats_ticks / log(2), labels = nats_ticks)
> mtext(text = "Surprisal (nats)", side = 4, line = 3, las = 0)
> abline(h = 1, lty = 3)
> segments(x0 = 0.5, y0 = 0, x1 = 0.5, y1 = 1, lty = 3)
> points(x = 0.5, y = 1, pch = 19, cex = 1.3)
> text(x = 0.5, y = 1, labels = "one toss lands heads", adj = c(-0.08, -0.8))
> par(old_par)
> ```
>
> [![A curve that falls from 5 bits at probability 1/32 to 0 at probability 1. The left axis counts bits from 0 to 5, and the right axis counts nats from 0 to 3. A point on the curve at probability 0.5 has dotted lines to both axes, at 1 bit and at about 0.69 nats.](entropy_files/figure-html/coin-nats-1.svg)](entropy_files/figure-html/coin-nats-1.svg "Figure 3: The surprisal of an outcome, in bits and in nats.")
>
> Figure 3: The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), in [bits](#def-bit) and in [nats](#def-nat).

> **NOTE:**
>
> **Definition 4 (Hartley (ban, dit))** A **hartley** (symbol Hart) ([International Electrotechnical Commission 2008](#ref-iec80000132008)), also called a **ban** or a **dit** (decimal digit), is the unit of information when the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), and in every quantity built from it, has base $10$.
>
> For a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X= x)$, the surprisal in hartleys is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log_{10} \mathbb{P}(X= x). \tag{21}$$
>
> By [Proposition 1](#prp-surprisal-one-unit), one hartley is the surprisal of a value with probability $1/10$.
>
> In words, a hartley is the surprisal of the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) of one trial whose ten [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) are equally likely, such as one decimal digit drawn [uniformly at random](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set).

> **NOTE:**
>
> **Example 9 (One random decimal digit in hartleys, bits and nats)** Draw one decimal digit [uniformly at random](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set), so each of $0, 1, \ldots, 9$ has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/10$. The digit $7$ has a [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of
>
> $$\begin{aligned}
> -\log_{10} \tfrac{1}{10} &= 1 \text{ hartley},\\
> -\log_2 \tfrac{1}{10} &= \log_2 10 \approx 3.322 \text{ bits},\\
> -\ln \tfrac{1}{10} &= \ln 10 \approx 2.303 \text{ nats}.
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> *Remark 4* (Converting between bits, nats and hartleys). For any [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p \in (0, 1]$, the [change-of-base rule](https://morrison-lab.github.io/mds/algebra-exponentials.html#rem-logarithm-formula) for [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) gives
>
> $$\begin{aligned}
> -\log_2 p
> &= \frac{-\ln p}{\ln 2}\\
> &\approx 1.443 \times (-\ln p).
> \end{aligned}
> \tag{23}$$
>
> So a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with a [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $1$ [nat](#def-nat) has a surprisal of $1 / \ln 2 \approx 1.443$ [bits](#def-bit), and the $\ln 2 \approx 0.693$ [nats](#def-nat) of [Example 8](#exm-coin-nats) are exactly $\ln 2 / \ln 2 = 1$ [bit](#def-bit).
>
> The same rule converts to and from [hartleys](#def-hartley): a surprisal of $s$ nats is $s / \ln 10$ hartleys, and a surprisal of $s$ bits is $s \cdot\log_{10} 2$ hartleys. So
>
> - $1$ hartley $= \ln 10 \approx 2.303$ nats $= \log_2 10 \approx 3.322$ bits,
> - $1$ nat $= 1 / \ln 2 \approx 1.443$ bits $= 1 / \ln 10 \approx 0.434$ hartleys,
> - $1$ bit $= \ln 2 \approx 0.693$ nats $= \log_{10} 2 \approx 0.301$ hartleys,
>
> as [Example 9](#exm-digit-hartleys) shows for one decimal digit.
>
> A bit as a unit of information is not the same thing as a bit as a binary digit. The name [shannon](#def-bit) refers only to the unit of information, so it avoids this ambiguity. A binary digit whose two values are equally likely has a surprisal of exactly $1$ bit, whichever value it takes. A binary digit that is $0$ nine times in ten does not: the value $0$ has a surprisal of $-\log_2 0.9 \approx 0.152$ bits, and the value $1$ has a surprisal of $-\log_2 0.1 \approx 3.322$ bits.

> **NOTE:**
>
> *Remark 5* (Unlikely outcomes carry more information). The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) is large when the value was unlikely, and it falls to $0$ as the value becomes certain. Correctly guessing heads on one toss of a fair coin is worth $1$ [bit](#def-bit); correctly guessing ten heads in a row is worth $10$ [bits](#def-bit).

> **NOTE:**
>
> **Theorem 3 (Surprisal of a continuous value is the logarithm of the rarity)** Let $X$ be a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) with [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{p}$, and let $x$ be a value with $\mathbb{p}(x) > 0$. Then the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of its [rarity](#def-rarity):
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = {\operatorname{log}\mathopen{}\left\{{\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}. \tag{24}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{p}(x)\right\}\mathclose{}} && \text{(definition of surprisal)} \\
> &= {\operatorname{log}\mathopen{}\left\{\frac{1}{\mathbb{p}(x)}\right\}\mathclose{}} && \text{(logarithm of a reciprocal)} \\
> &= {\operatorname{log}\mathopen{}\left\{{\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}\right\}\mathclose{}}. && \text{(definition of rarity)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Example 10 (Surprisal of a value from a short interval and from a long one)**  
>
> Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of length $1/4$. Its [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) on the interval is $4$, so each value $x$ there has [rarity](#def-rarity) $1/4$. Its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal-continuous) is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the rarity ([Equation 24](#eq-surprisal-log-rarity-continuous)):
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= \log_2 \tfrac{1}{4} \\
> &= -2 \text{ bits}.
> \end{aligned}
> \tag{26}$$
>
> On an interval of length $8$ the density is $1/8$ and the rarity is $8$, so the surprisal is $\log_2 8 = 3$ [bits](#def-bit). For a [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform), the rarity is the length of the interval, and the surprisal is negative when that length is below $1$.

> **NOTE:**
>
> *Remark 6* (Reading the rarity of a value). A [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) can exceed $1$, so for a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) the [rarity](#def-rarity) can be below $1$, and then the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) is negative ([Theorem 3](#thm-surprisal-log-rarity-continuous)). For a mass, a rarity of $r$ reads “one in $r$”, and the surprisal is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $r$ ([Theorem 1](#thm-surprisal-log-rarity)).

> **NOTE:**
>
> *Remark 7* (Values of the probability, the rarity and the surprisal). For a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), the mass $\mathbb{P}(X=x)$ of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with a mass above $0$, its [rarity](#def-rarity) ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}$ and its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ take the values in the middle column. For a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv), the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{p}(x)$ takes the place of the mass. At a value $x$ with a density above $0$, the rarity ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}$ is the reciprocal of $\mathbb{p}(x)$, and the surprisal ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ is the [surprisal of a continuous value](https://morrison-lab.github.io/pds/entropy.html#def-surprisal-continuous). Their values are in the right column.
>
> |  | Mass $\mathbb{P}(X=x)$ | Density $\mathbb{p}(x)$ |
> |----|----|----|
> | Mass or density | $(0, 1]$ | $(0, \infty)$ |
> | Rarity ${\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}$ | $[1, \infty)$ | $(0, \infty)$ |
> | Surprisal ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ | $[0, \infty)$ | $(-\infty, \infty)$ |
>
> - **Mass.** A mass of $1$ gives the smallest rarity, $1$, and the smallest surprisal, $0$. No mass exceeds $1$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a value that is certain. So no mass gives a rarity below $1$ or a surprisal below $0$.
> - **Density.** A density can be arbitrarily large, as in the [uniform example](https://morrison-lab.github.io/pds/entropy.html#exm-entropy-uniform), so the rarity can fall below $1$ and the surprisal can fall below $0$.
> - **Zero.** A mass or density of $0$ gives a rarity and a surprisal of $\infty$.
> - **Units.** A mass has no units. A density has the units of $1/x$, so its rarity has the units of $x$. Rescaling $x$ by a nonzero $c$ shifts its surprisal by ${\operatorname{log}\mathopen{}\left\{\mathopen{}\left|c\right|\mathclose{}\right\}\mathclose{}}$.

> **NOTE:**
>
> *Remark 8* (Entropy is expected surprisal). The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[-\log \mathbb{P}(X)\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{log}\mathopen{}\left\{{\mathbb{r}\mathopen{}\left(X\right)\mathclose{}}\right\}\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{27}$$
>
> The second line is the [definition of surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), and the third is [Theorem 1](#thm-surprisal-log-rarity), so the entropy is also the expectation of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [rarity](#def-rarity).
>
> So ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ is the average number of [bits](entropy.llms.md#def-bit) (with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm)) needed to record a value of $X$ when each value $x$ costs ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ bits. The [source coding theorem](source-coding.llms.md#thm-source-coding), on a later page of these notes, makes that average precise: no [uniquely decodable code](source-coding.llms.md#def-uniquely-decodable) does better.

> **NOTE:**
>
> **Definition 5 (Perplexity)** The **perplexity** of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), with the same base as the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in the entropy:
>
> $${\mathrm{PP}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}b^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}. \tag{28}$$
>
> With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), ${\mathrm{PP}\mathopen{}\left(X\right)\mathclose{}} = 2^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}$ with ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](#def-bit). With [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), ${\mathrm{PP}\mathopen{}\left(X\right)\mathclose{}} = \text{e}^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}$ with ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [nats](#def-nat). The two give the same value.

> **NOTE:**
>
> **Example 11 (Perplexity of a fair coin, in two units)**  
>
> One toss of a fair coin has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $\log_2 2 = 1$ [bit](#def-bit), or $\ln 2 \approx 0.693$ [nats](#def-nat). Its [perplexity](#def-perplexity) is $2$ in either unit:
>
> $$\begin{aligned}
> 2^{1} &= 2, \\
> \text{e}^{\ln 2} &= 2.
> \end{aligned}
> \tag{29}$$
>
> The two units give the two entropies, and the perplexity counts the $2$ equally likely sides.

> **NOTE:**
>
> **Theorem 4 (Perplexity is the probability-weighted geometric mean of the rarities)** For a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, the [perplexity](#def-perplexity) is a weighted geometric mean of the [rarities](#def-rarity), each raised to its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Take $x$ over the values with $\mathbb{P}(X=x) > 0$. Then
>
> $${\mathrm{PP}\mathopen{}\left(X\right)\mathclose{}} = \prod_x {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}^{\mathbb{P}(X=x)}. \tag{30}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathrm{PP}\mathopen{}\left(X\right)\mathclose{}}
> &= b^{{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}}
> && \text{(definition of perplexity)} \\
> &= b^{{\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}}
> && \text{(entropy is expected surprisal)} \\
> &= b^{\sum_x \mathbb{P}(X=x) \log_b {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}}
> && \text{(definition of surprisal)} \\
> &= \prod_x b^{\mathbb{P}(X=x) \log_b {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}}
> && \text{(a sum in the exponent is a product)} \\
> &= \prod_x {\mathbb{r}\mathopen{}\left(x\right)\mathclose{}}^{\mathbb{P}(X=x)}
> && \text{(} b^{\log_b y} = y \text{)}
> \end{aligned}
> \tag{31}$$

> **NOTE:**
>
> **Example 12 (Perplexity of a uniform distribution)**  
>
> If $X$ is uniform on $k$ [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), then every value has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/k$ and [rarity](#def-rarity) $k$, so by [Theorem 4](#thm-perplexity-geometric-mean) the [perplexity](#def-perplexity) of $X$ is $k$. In general, the perplexity is the count of equally likely values that would give the same [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) as $X$.

> **NOTE:**
>
> **Example 13 (Perplexity of a loaded die)**  
>
> Let $X$ be the roll of the loaded die from [Example 1](#exm-rarity-die), where a six has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ and each other face has probability $1/10$. The chunk computes the [perplexity](#def-perplexity) from the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in [bits](#def-bit), and then from the [rarities](#def-rarity) by [Theorem 4](#thm-perplexity-geometric-mean).
>
> Show code
>
> ``` downlit
> p_other_faces <- rep(1 / 10, 5)
> p <- c(1 / 2, p_other_faces)
> surprisal <- -log2(p)
> entropy <- sum(p * surprisal)
> perplexity_from_entropy <- 2^entropy
> rarity <- 1 / p
> perplexity_from_rarities <- prod(rarity^p)
> c(perplexity_from_entropy, perplexity_from_rarities)
> #> [1] 4.472136 4.472136
> ```
>
> Both routes give a perplexity of about $4.47$. The loaded die has the same entropy as a fair die with about that many faces, fewer than the $6$ faces it has.

> **NOTE:**
>
> *Remark 9* (Source of the name). The name [*perplexity*](#def-perplexity) comes from speech recognition ([Jelinek et al. 1977](#ref-jelinek1977perplexity)). Leinster defines the “diversity of order 1” as the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ([Leinster 2021](#ref-leinster2021entropy), Definition 2.4.1). He calls a diversity index an “effective number” when it is $k$ for $k$ species with the same abundance ([Leinster 2021](#ref-leinster2021entropy), Definition 2.4.5).

> **NOTE:**
>
> *Remark 10* (Differential entropy differs from entropy). A [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) value is not a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so the [surprisal of a continuous value](https://morrison-lab.github.io/pds/entropy.html#def-surprisal-continuous) and the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) (the [differential entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)) behave differently from their counterparts for a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv):
>
> - **Sign.** A density can exceed $1$, so the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ and the differential entropy can fall below $0$, as in the [uniform example](https://morrison-lab.github.io/pds/entropy.html#exm-entropy-uniform) ([Cover and Thomas 2006, sec. 8.1](#ref-cover2006elements)). The entropy of a discrete random variable is never negative.
> - **Units.** Rescaling changes the differential entropy: ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log |a|$ for a constant $a \ne 0$ ([Cover and Thomas 2006](#ref-cover2006elements), Theorem 8.6.4). Measuring the same quantity in metres rather than centimetres therefore changes it. Adding a constant does not: ${\mathbb{H}\mathopen{}\left(X + c\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ ([Cover and Thomas 2006](#ref-cover2006elements), Theorem 8.6.3).
> - **Not what the entropy approaches.** Round $X$ down to a multiple of $\Delta$, which gives a discrete random variable $X^\Delta$. Then ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ as $\Delta \to 0$ ([Cover and Thomas 2006](#ref-cover2006elements), Theorem 8.3.1). The entropy ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}$ itself grows indefinitely as $\Delta \to 0$, so the differential entropy is not what it approaches.

> **NOTE:**
>
> **Definition 6 (Collision probability)** The **collision probability** of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the chance that $X$ and a second variable $X'$ take the same value, where $X$ and $X'$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid):
>
> $$\mathbb{P}(X = X'). \tag{32}$$

> **NOTE:**
>
> **Definition 7 (Rényi entropy of order 2 (collision entropy))** The **Rényi entropy of order 2**, also called the **collision entropy** ([Wikipedia contributors 2026](#ref-wikipedia_renyi_entropy)), of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the negative [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), where ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) evaluated at the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $X$ itself:
>
> $${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}} = -\log {\mathbb{E}\mathopen{}\left[{\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}. \tag{33}$$
>
> Rényi introduced this case of a family of [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ([Rényi 1961](#ref-renyi1961measures)).

> **NOTE:**
>
> **Example 14 (Two rolls of a fair die)**  
>
> Roll a fair six-sided die twice. Whatever the first roll shows, the second roll matches it with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/6$. So the [collision probability](#def-collision-probability) of one roll $X$ is $1/6$.
>
> Every value of $X$ has probability $1/6$, so ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is always $1/6$, and so is its [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation). The [collision entropy](#def-renyi-entropy) of the roll is
>
> $$\begin{aligned}
> {\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}}
> &= -\log_2 \tfrac{1}{6} \\
> &\approx 2.585 \text{ bits}.
> \end{aligned}
> \tag{34}$$

> **NOTE:**
>
> **Theorem 5 (The expected probability is the collision probability)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $X'$ be a variable such that $X$ and $X'$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid). Then
>
> $${\mathbb{E}\mathopen{}\left[\mathbb{P}(X)\right]\mathclose{}} = \sum_x \mathbb{P}(X=x)^2 = \mathbb{P}(X = X'). \tag{35}$$

> **NOTE:**
>
> *Proof*. The [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $\mathbb{P}(X)$ adds, over the values $x$, the value $\mathbb{P}(X=x)$ times its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X=x)$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{P}(X)\right]\mathclose{}}
> &= \sum_x \mathbb{P}(X=x) \, \mathbb{P}(X=x) \\
> &= \sum_x \mathbb{P}(X=x)^2.
> \end{aligned}
> \tag{36}$$
>
> The variables $X$ and $X'$ take the same value exactly when both equal some value $x$. Because $X$ and $X'$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that both equal $x$ is $\mathbb{P}(X=x) \, \mathbb{P}(X'=x) = \mathbb{P}(X=x)^2$. Adding over the values $x$ gives
>
> $$\begin{aligned}
> \mathbb{P}(X = X')
> &= \sum_x \mathbb{P}(X=x, X'=x) \\
> &= \sum_x \mathbb{P}(X=x)^2.
> \end{aligned}
> \tag{37}$$
>
> The expectation ${\mathbb{E}\mathopen{}\left[\mathbb{P}(X)\right]\mathclose{}}$ and the [collision probability](#def-collision-probability) $\mathbb{P}(X = X')$ both equal $\sum_x \mathbb{P}(X=x)^2$, so they are equal.

> **NOTE:**
>
> **Example 15 (Two tosses of a loaded coin)** A coin lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. Let $X$ be the result of one toss. The value of ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is $3/4$ for heads and $1/4$ for tails, so its [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}
> &= \tfrac{3}{4} \cdot \tfrac{3}{4} + \tfrac{1}{4} \cdot \tfrac{1}{4} \\
> &= \tfrac{5}{8}.
> \end{aligned}
> \tag{38}$$
>
> [Figure 4](#fig-collision-coin) draws two tosses of the coin as a box with area $1$. The two tosses match in the shaded parts, whose areas are $9/16$ and $1/16$. Added together, these areas give the [collision probability](#def-collision-probability) $5/8$, as in [Theorem 5](#thm-expected-probability-collision).
>
> Show code
>
> ``` downlit
> coin_pairs <- data.frame(
>   left = c(0, 0.75, 0, 0.75),
>   bottom = c(0, 0, 0.75, 0.75),
>   right = c(0.75, 1, 0.75, 1),
>   top = c(0.75, 0.75, 1, 1),
>   area = c("9/16", "3/16", "3/16", "1/16"),
>   fill = c("#A6CEE3", "white", "white", "#A6CEE3")
> )
> old_par <- par(mar = c(4, 4.5, 1, 1), las = 1)
> plot.new()
> plot.window(xlim = c(0, 1), ylim = c(0, 1), asp = 1)
> rect(
>   xleft = coin_pairs$left,
>   ybottom = coin_pairs$bottom,
>   xright = coin_pairs$right,
>   ytop = coin_pairs$top,
>   col = coin_pairs$fill,
>   border = "black"
> )
> text(
>   x = (coin_pairs$left + coin_pairs$right) / 2,
>   y = (coin_pairs$bottom + coin_pairs$top) / 2,
>   labels = coin_pairs$area,
>   col = "black"
> )
> side_centers <- c(0.375, 0.875)
> side_names <- c("heads", "tails")
> axis(side = 1, at = side_centers, labels = side_names, tick = FALSE, pos = 0)
> axis(side = 2, at = side_centers, labels = side_names, tick = FALSE, pos = 0)
> title(xlab = "First toss", ylab = "Second toss")
> par(old_par)
> ```
>
> [![A square split by a vertical line and a horizontal line, each three quarters of the way along. The large lower left part, heads then heads, and the small upper right part, tails then tails, are shaded and labeled 9/16 and 1/16. The other two parts are unshaded and labeled 3/16.](entropy_files/figure-html/collision-coin-1.svg)](entropy_files/figure-html/collision-coin-1.svg "Figure 4: Two tosses of a coin that lands heads with probability 3/4. Each part’s area is its probability, and the shaded parts are the matches.")
>
> Figure 4: Two tosses of a coin that lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. Each part’s area is its probability, and the shaded parts are the matches.

> **NOTE:**
>
> **Theorem 6 (The collision entropy is at most the Shannon entropy)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with values $x_1, \ldots, x_n$. Then the [collision entropy](#def-renyi-entropy) is at most the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy):
>
> $${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. \tag{39}$$
>
> The two coincide exactly when each value that $X$ takes with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) has the same probability.

> **NOTE:**
>
> *Proof*. As in [Definition 7](#def-renyi-entropy), ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) evaluated at $X$. Leave out each value of $X$ that has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0$, so that ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is always positive. The function $-\log$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex) on the positive numbers, so [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) gives
>
> $${\mathbb{E}\mathopen{}\left[-\log {\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge -\log {\mathbb{E}\mathopen{}\left[{\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}. \tag{40}$$
>
> For a [strictly convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex), the two sides are [equal exactly when](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-equality) the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is constant. The left side is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$. The right side is ${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}}$ by its definition. The random variable ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ is constant exactly when every value that $X$ takes with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) has that same probability.

> **NOTE:**
>
> **Example 16 (Collision entropy and entropy of a three-valued random variable)**  
>
> Let $X$ take three values with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, $1/4$ and $1/4$. The code below computes the expected [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), the [collision entropy](#def-renyi-entropy) and the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).
>
> Show code
>
> ``` downlit
> p <- c(1 / 2, 1 / 4, 1 / 4)
> expected_prob <- sum(p^2)
> collision_entropy <- -log2(expected_prob)
> shannon_entropy <- -sum(p * log2(p))
> c(
>   expected_prob = expected_prob,
>   collision_entropy = collision_entropy,
>   shannon_entropy = shannon_entropy
> )
> #>     expected_prob collision_entropy   shannon_entropy 
> #>          0.375000          1.415037          1.500000
> ```
>
> By [Theorem 5](#thm-expected-probability-collision), the expected probability ${\mathbb{E}\mathopen{}\left[{\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} = 0.375$ is the [collision probability](#def-collision-probability). The collision entropy is ${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}} = 1.415$ [bits](#def-bit). The entropy is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 1.5$ bits. As [Theorem 6](#thm-collision-entropy-at-most-entropy) states, ${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and the two differ because the three values are not equally likely.

> **NOTE:**
>
> *Remark 11* (Two ways to summarize a random variable by its probabilities). [Entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is the [expectation of](https://morrison-lab.github.io/pds/expectation.html#def-expectation) the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) $-\log {\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$. Taking the expectation of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathbb{P}\mathopen{}\left(X\right)\mathclose{}}$ itself summarizes $X$ differently. For a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), [Theorem 5](#thm-expected-probability-collision) identifies that expectation with the [collision probability](#def-collision-probability), so the [collision entropy](#def-renyi-entropy) is ${\mathbb{H}_{2}\mathopen{}\left(X\right)\mathclose{}} = -\log {\mathbb{P}\mathopen{}\left(X = X'\right)\mathclose{}}$.
>
> For a [continuous random variable](https://morrison-lab.github.io/pds/random-variables.html#def-continuous-rv) with [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $\mathbb{p}$, the analogue is ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X)\right]\mathclose{}} = \int \mathbb{p}(x)^2\,dx$. The [expected-density exercises](https://morrison-lab.github.io/pds/expectation.html#exr-expected-density) derive this quantity, then compute it in the [uniform case](https://morrison-lab.github.io/pds/expectation.html#exr-expected-density-uniform) and the [normal case](https://morrison-lab.github.io/pds/expectation.html#exr-expected-density-normal).
>
> [Theorem 6](#thm-collision-entropy-at-most-entropy) compares the collision entropy with the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

> **NOTE:**
>
> *Remark 12* (Surprisal and the Fisher information).
>
> When the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) depend on a parameter $\theta$, the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ is minus the [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik):
>
> $$\begin{aligned}
> \mathbb{s}_{\theta}(x)
> &= -\log \mathbb{p}(x \mid\theta) \\
> &= -\ell(\theta).
> \end{aligned}
> \tag{41}$$
>
> Its [derivative with respect to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\theta$ is minus the [score](https://morrison-lab.github.io/sds/intro-MLEs.html#def-score):
>
> $$\frac{\partial}{\partial \theta} \mathbb{s}_{\theta}(x) = -{\ell'\mathopen{}\left(\theta\right)\mathclose{}}. \tag{42}$$
>
> The expected squared score is the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf), also called the Fisher information. It is also the expected [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of the surprisal, when $X$ is drawn from the model at the true parameter value $\theta_0$, and the score is evaluated at that same $X$:
>
> $$\mathcal{I}(\theta_0)
> = \mathbb{E}_{\theta_0}\mathopen{}\left[{\ell'\mathopen{}\left(\theta_0\right)\mathclose{}}^2\right]\mathclose{}
> = \mathbb{E}_{\theta_0}\mathopen{}\left[\left.{\frac{\partial^2}{\partial \theta^2} \mathbb{s}_{\theta}(X)}\right|_{\theta= \theta_0}\right]\mathclose{}.
> \tag{43}$$
>
> It is also the second derivative, at the true parameter value, of the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the model at that value and the model at the varying value ([proved in the sds notes](https://morrison-lab.github.io/sds/intro-MLEs.html#thm-fisher-kl-curvature)):
>
> $$\left.{\frac{\partial^2}{\partial \theta^2} {{D_{\mathrm{KL}}}\mathopen{}\left(\theta_0 \,\Vert\, \theta\right)\mathclose{}}}\right|_{\theta= \theta_0} = \mathcal{I}(\theta_0). \tag{44}$$

## 2 Joint and conditional surprisal and entropy

> **NOTE:**
>
> **Definition 8 (Joint surprisal)** Let $X$ and $Y$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) $p(x, y) \stackrel{\text{def}}{=}\mathbb{P}(X=x, Y=y)$. The **joint surprisal** of a pair of [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $(x, y)$ with $p(x, y) > 0$ is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of that pair:
>
> $${\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}} \stackrel{\text{def}}{=}-\log p(x, y). \tag{45}$$

> **NOTE:**
>
> **Definition 9 (Conditional surprisal)** For $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), the **conditional surprisal** of a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $y$ given a value $x$ with $\mathbb{P}(X=x) > 0$ and $\mathbb{P}(Y=y \mid X=x) > 0$ is
>
> $${\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{P}(Y=y \mid X=x). \tag{46}$$

> **NOTE:**
>
> **Example 17 (Joint and conditional surprisal of a noisy copy)**  
>
> Let $X$ be a fair coin toss, coded $0$ or $1$. Let $Y$ be a noisy copy of $X$: it equals $X$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ and the other value with probability $0.2$. Take the pair of values $x = 0$ and $y = 1$. The joint [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is $\mathbb{P}(X=0, Y=1) = 0.1$, the probability of $X=0$ is $0.5$, and the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) is $\mathbb{P}(Y=1 \mid X=0) = 0.2$. The chunk computes the three [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> s_xy <- -log2(0.1)
> s_x <- -log2(0.5)
> s_y_given_x <- -log2(0.2)
> c(s_xy = s_xy, s_x = s_x, s_y_given_x = s_y_given_x)
> #>        s_xy         s_x s_y_given_x 
> #>    3.321928    1.000000    2.321928
> ```
>
> The [joint surprisal](#def-joint-surprisal) is ${\mathbb{s}\mathopen{}\left(0, 1\right)\mathclose{}} = 3.322$ bits, the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x = 0$ alone is ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = 1$ [bit](#def-bit), and the [conditional surprisal](#def-conditional-surprisal) is ${\mathbb{s}\mathopen{}\left(1 \mid 0\right)\mathclose{}} = 2.322$ bits.

> **NOTE:**
>
> **Theorem 7 (Chain rule for surprisal)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ and [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ and $y$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X=x, Y=y)$, the [joint surprisal](#def-joint-surprisal) is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x$ plus the [conditional surprisal](#def-conditional-surprisal) of $y$ given $x$:
>
> $${\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}}. \tag{47}$$

> **NOTE:**
>
> *Proof*. The [joint probability](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-pmf) of $x$ and $y$ factors by the [multiplication rule](https://morrison-lab.github.io/pds/probability-basics.html#thm-law-conditional-prob):
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}}
> &= -\log \mathbb{P}(X=x, Y=y) && \text{(joint surprisal)} \\
> &= -\log \mathopen{}\left[\mathbb{P}(X=x) \, \mathbb{P}(Y=y \mid X=x)\right]\mathclose{} && \text{(multiplication rule)} \\
> &= -\log \mathbb{P}(X=x) - \log \mathbb{P}(Y=y \mid X=x) && \text{(log of a product)} \\
> &= {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}}. && \text{(both surprisals)}
> \end{aligned}
> \tag{48}$$

> **NOTE:**
>
> **Example 18 (Chain rule for surprisal with a noisy copy)**  
>
> For the pair of values in [Example 17](#exm-joint-conditional-surprisal), the chunk recomputes the three [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> s_xy <- -log2(0.1)
> s_x <- -log2(0.5)
> s_y_given_x <- -log2(0.2)
> c(sum = s_x + s_y_given_x, joint = s_xy)
> #>      sum    joint 
> #> 3.321928 3.321928
> ```
>
> The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x = 0$ plus the [conditional surprisal](#def-conditional-surprisal) of $y = 1$ given $x = 0$ is $3.322$ [bits](#def-bit). This sum is the [joint surprisal](#def-joint-surprisal) ${\mathbb{s}\mathopen{}\left(0, 1\right)\mathclose{}} = 3.322$ bits ([Theorem 7](#thm-surprisal-chain-rule)).

> **NOTE:**
>
> **Corollary 2 (Conditional surprisal as a difference)** For $X$, $Y$, $x$ and $y$ as in [Theorem 7](#thm-surprisal-chain-rule), the [conditional surprisal](#def-conditional-surprisal) of $y$ given $x$ is their [joint surprisal](#def-joint-surprisal) minus the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $x$:
>
> $${\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}} - {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}. \tag{49}$$

> **NOTE:**
>
> *Proof*. Subtract ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ from both sides of [Theorem 7](#thm-surprisal-chain-rule):
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}} - {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}} - {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \\
> &= {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}}.
> \end{aligned}
> \tag{50}$$

> **NOTE:**
>
> **Example 19 (Conditional surprisal of a noisy copy, by subtraction)**  
>
> Take the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values from [Example 18](#exm-surprisal-chain-rule-noisy-copy). Subtracting the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = 1$ [bit](#def-bit) from the [joint surprisal](#def-joint-surprisal) ${\mathbb{s}\mathopen{}\left(0, 1\right)\mathclose{}} = 3.322$ bits gives the [conditional surprisal](#def-conditional-surprisal), as [Corollary 2](#cor-conditional-surprisal-difference) states:
>
> $${\mathbb{s}\mathopen{}\left(1 \mid 0\right)\mathclose{}} = 2.322 \text{ bits}. \tag{51}$$
>
> It agrees with the value $-\log_2 0.2$ that [Example 17](#exm-joint-conditional-surprisal) computes from the definition.

> **NOTE:**
>
> **Lemma 1 (Chain rule for surprisal with the conditioning reversed)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ and [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $x$ and $y$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X=x, Y=y)$, the [joint surprisal](#def-joint-surprisal) is the [conditional surprisal](#def-conditional-surprisal) of $x$ given $y$ plus the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $y$:
>
> $${\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x \mid y\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(y\right)\mathclose{}}. \tag{52}$$

> **NOTE:**
>
> *Proof*. Applying [Theorem 7](#thm-surprisal-chain-rule) with the roles of $X$ and $Y$ swapped gives
>
> $${\mathbb{s}\mathopen{}\left(y, x\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(y\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(x \mid y\right)\mathclose{}}. \tag{53}$$
>
> Both $\mathbb{P}(Y=y, X=x)$ and $\mathbb{P}(X=x, Y=y)$ are the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the same pair of values, so ${\mathbb{s}\mathopen{}\left(y, x\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}}$. Substituting ${\mathbb{s}\mathopen{}\left(x, y\right)\mathclose{}}$ for ${\mathbb{s}\mathopen{}\left(y, x\right)\mathclose{}}$ in [Equation 53](#eq-surprisal-chain-rule-reversed-2), and swapping the two summands, gives the claim.

> **NOTE:**
>
> **Example 20 (Chain rule for surprisal with the conditioning reversed, for a noisy copy)**  
>
> For the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values in [Example 17](#exm-joint-conditional-surprisal), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) values are:
>
> - $\mathbb{P}(X=0, Y=1) = 0.1$
> - $\mathbb{P}(Y=1) = 0.5$
> - $\mathbb{P}(X=0 \mid Y=1) = 0.2$
>
> The chunk computes the three [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> s_xy <- -log2(0.1)
> s_y <- -log2(0.5)
> s_x_given_y <- -log2(0.2)
> c(sum = s_x_given_y + s_y, joint = s_xy)
> #>      sum    joint 
> #> 3.321928 3.321928
> ```
>
> The [conditional surprisal](#def-conditional-surprisal) of $x = 0$ given $y = 1$ plus the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $y = 1$ is $3.322$ bits. This sum is the [joint surprisal](#def-joint-surprisal) ${\mathbb{s}\mathopen{}\left(0, 1\right)\mathclose{}} = 3.322$ bits ([Lemma 1](#lem-surprisal-chain-rule-reversed)).

> **NOTE:**
>
> **Definition 10 (Joint entropy)** For $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), their **joint entropy** is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of their [joint surprisal](#def-joint-surprisal):
>
> $${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X, Y\right)\mathclose{}}\right]\mathclose{}}. \tag{54}$$

> **NOTE:**
>
> **Example 21 (A second toss only after heads)** Toss a fair coin, and toss it again only if it lands heads. Let $X$ be $1$ if the first toss is heads, and $0$ otherwise. Let $Y$ be $1$ if there is a second toss and it is heads, and $0$ otherwise. [Figure 5](#fig-joint-entropy-two-tosses) draws the three possible [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values with their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) and [joint surprisals](#def-joint-surprisal). The [joint entropy](#def-joint-entropy) is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the three [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), each weighted by its probability:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}
> &= \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 \\
> &= 1.5 \text{ bits}.
> \end{aligned}
> \tag{55}$$
>
> Show code
>
> ``` downlit
> toss_pairs <- data.frame(
>   left = c(0, 0.5, 0.5),
>   bottom = c(0, 0, 0.5),
>   right = c(0.5, 1, 1),
>   top = c(1, 0.5, 1),
>   pair = c("(0, 0)", "(1, 0)", "(1, 1)"),
>   prob = c("1/2", "1/4", "1/4"),
>   surprisal = c("1 bit", "2 bits", "2 bits"),
>   fill = c("#DEEBF7", "#9ECAE1", "#9ECAE1")
> )
> old_par <- par(mar = c(4, 4.5, 1, 1), las = 1)
> plot.new()
> plot.window(xlim = c(0, 1), ylim = c(0, 1), xaxs = "i", yaxs = "i")
> rect(
>   xleft = toss_pairs$left,
>   ybottom = toss_pairs$bottom,
>   xright = toss_pairs$right,
>   ytop = toss_pairs$top,
>   col = toss_pairs$fill,
>   border = "black"
> )
> text(
>   x = (toss_pairs$left + toss_pairs$right) / 2,
>   y = (toss_pairs$bottom + toss_pairs$top) / 2,
>   labels = paste0(
>     toss_pairs$pair,
>     "\nprobability ", toss_pairs$prob,
>     "\nsurprisal ", toss_pairs$surprisal
>   ),
>   col = "black"
> )
> axis(side = 1, at = c(0.25, 0.75), labels = c("0", "1"), tick = FALSE)
> axis(side = 2, at = c(0, 0.5, 1))
> title(xlab = "Value of X", ylab = "Probability of Y given X")
> par(old_par)
> ```
>
> [![A square of area 1 split into a left half and a right half, for the two values of X. The left half is one box, the pair 0, 0, with probability 1/2 and surprisal 1 bit. The right half is split into two boxes of equal height, the pairs 1, 0 and 1, 1, each with probability 1/4 and surprisal 2 bits.](entropy_files/figure-html/joint-entropy-two-tosses-1.svg)](entropy_files/figure-html/joint-entropy-two-tosses-1.svg "Figure 5: The three pairs of values (x, y). Each box’s area is the probability of its pair.")
>
> Figure 5: The three [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values $(x, y)$. Each box’s area is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of its pair.

> **NOTE:**
>
> **Definition 11 (Entropy given one value)** For $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), the **entropy of** $Y$ given $X=x$, for a value $x$ with $\mathbb{P}(X=x) > 0$, is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) given $X=x$ of ${\mathbb{s}\mathopen{}\left(Y \mid x\right)\mathclose{}}$, the [conditional surprisal](#def-conditional-surprisal) of $Y$ given $x$:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X=x\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{Y \mid X=x}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid x\right)\mathclose{}} \mid X=x\right]\mathclose{}}. \tag{56}$$

> **NOTE:**
>
> **Example 22 (The second toss, given the first)**  
>
> In [Example 21](#exm-joint-entropy-two-tosses), suppose the first toss is tails. Then $Y$ is $0$ for certain, the [conditional surprisal](#def-conditional-surprisal) of that value is $\log_2 1 = 0$ [bits](#def-bit), and ${\mathbb{H}\mathopen{}\left(Y\mid X= 0\right)\mathclose{}} = 0$.
>
> Suppose the first toss is heads. Then $Y$ takes its two values with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ each, each with conditional surprisal $1$ bit, so
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\mid X= 1\right)\mathclose{}}
> &= \tfrac{1}{2} \cdot 1 + \tfrac{1}{2} \cdot 1 \\
> &= 1 \text{ bit}.
> \end{aligned}
> \tag{57}$$

> **NOTE:**
>
> **Definition 12 (Conditional entropy)** For $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), the **conditional entropy** of $Y$ given $X$ is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation), over the [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution) of $X$ and $Y$, of the [conditional surprisal](#def-conditional-surprisal) of $Y$ given $X$:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}}. \tag{58}$$

> **NOTE:**
>
> **Example 23 (Uncertainty left after the first toss)**  
>
> For the two tosses of [Example 21](#exm-joint-entropy-two-tosses), the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(0, 0)$ has [conditional surprisal](#def-conditional-surprisal) ${\mathbb{s}\mathopen{}\left(0 \mid 0\right)\mathclose{}} = 0$ [bits](#def-bit). The pairs $(1, 0)$ and $(1, 1)$ each have conditional surprisal $1$ bit. The [conditional entropy](#def-conditional-entropy) is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of these values, each weighted by the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of its pair:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}}
> &= \tfrac{1}{2} \cdot 0 + \tfrac{1}{4} \cdot 1 + \tfrac{1}{4} \cdot 1 \\
> &= 0.5 \text{ bits}.
> \end{aligned}
> \tag{59}$$

> **NOTE:**
>
> **Theorem 8 (Conditional entropy as an iterated expectation)** For $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), the [conditional entropy](#def-conditional-entropy) of $Y$ given $X$ is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over $X$ of the [conditional expectation](https://morrison-lab.github.io/pds/expectation.html#def-cond-expectation) of the [conditional surprisal](#def-conditional-surprisal) given $X$:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = {\mathbb{E}_{X}\mathopen{}\left[{\mathbb{E}_{Y \mid X}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}} \mid X\right]\mathclose{}}\right]\mathclose{}}. \tag{60}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &= {\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}_{X}\mathopen{}\left[{\mathbb{E}_{Y \mid X}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}} \mid X\right]\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{61}$$
>
> The first line is [Definition 12](#def-conditional-entropy), and the second is the [law of iterated expectations](https://morrison-lab.github.io/pds/expectation.html#thm-lie).
>
> For [discrete](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$, the second line regroups a double sum over the pairs $(x, y)$ with $\mathbb{P}(X=x, Y=y) > 0$:
>
> $$\sum_{x, y} \mathbb{P}(X=x, Y=y) \, {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}}
> = \sum_{x} \mathbb{P}(X=x) \sum_{y} \mathbb{P}(Y=y \mid X=x) \, {\mathbb{s}\mathopen{}\left(y \mid x\right)\mathclose{}}.
> \tag{62}$$
>
> Each [conditional surprisal](#def-conditional-surprisal) is nonnegative, because a [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) is at most $1$. So [Tonelli’s theorem](https://morrison-lab.github.io/pds/expectation.html#thm-fubini-tonelli-measure) allows the regrouping with no [integrability](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) condition, and the two sides are equal even when the [conditional entropy](#def-conditional-entropy) is infinite.

> **NOTE:**
>
> **Example 24 (One toss at a time)**  
>
> For the two tosses of [Example 21](#exm-joint-entropy-two-tosses), the inner [conditional expectation](https://morrison-lab.github.io/pds/expectation.html#def-cond-expectation) in [Theorem 8](#thm-conditional-entropy-iterated) is a function of $X$. It is $0$ [bits](#def-bit) when $X= 0$ and $1$ bit when $X= 1$, as [Example 22](#exm-entropy-given-value-two-tosses) computes. These values are the values of $X$ itself, so the outer [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \\
> &= 0.5 \text{ bits}.
> \end{aligned}
> \tag{63}$$
>
> It agrees with the [conditional entropy](#def-conditional-entropy) in [Example 23](#exm-conditional-entropy-two-tosses).

> **NOTE:**
>
> **Theorem 9 (Conditional entropy as an average of entropies given a value)** Take $X$ and $Y$ as in [Definition 8](#def-joint-surprisal), and let $p(x) \stackrel{\text{def}}{=}\mathbb{P}(X=x)$. The [conditional entropy](#def-conditional-entropy) of $Y$ given $X$ adds up the [entropy of](#def-entropy-given-value) $Y$ given each value of $X$, weighted by the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p(x)$ of that value:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = \sum_{x} p(x) \, {\mathbb{H}\mathopen{}\left(Y \mid X=x\right)\mathclose{}}, \tag{64}$$
>
> where the sum runs over the values $x$ whose probability $p(x)$ is positive.

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &= {\mathbb{E}_{X}\mathopen{}\left[{\mathbb{E}_{Y \mid X}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}} \mid X\right]\mathclose{}}\right]\mathclose{}} && \text{(iterated expectation)} \\
> &= \sum_{x} p(x) \, {\mathbb{E}_{Y \mid X=x}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid x\right)\mathclose{}} \mid X=x\right]\mathclose{}} && \text{(expectation over $x$)} \\
> &= \sum_{x} p(x) \, {\mathbb{H}\mathopen{}\left(Y \mid X=x\right)\mathclose{}}. && \text{(entropy given a value)}
> \end{aligned}
> \tag{65}$$
>
> The first line is [Theorem 8](#thm-conditional-entropy-iterated), the second line is the [definition of expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over the values $x$ of $X$, and the last line is [Definition 11](#def-entropy-given-value).

> **NOTE:**
>
> **Example 25 (A first toss that is rarely heads)**  
>
> Change the first toss of [Example 21](#exm-joint-entropy-two-tosses) so that it lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$, and keep the second toss fair. The two [entropies](#def-entropy-given-value) given a value are still $0$ and $1$ [bit](#def-bit), since they do not depend on how probable each value of $X$ is. Only the [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) in [Theorem 9](#thm-conditional-entropy-average) change, and the [conditional entropy](#def-conditional-entropy) falls from $0.5$ bits to
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}}
> &= \tfrac{3}{4} \cdot 0 + \tfrac{1}{4} \cdot 1 \\
> &= 0.25 \text{ bits}.
> \end{aligned}
> \tag{66}$$
>
> A second toss now happens less often, so $Y$ is less uncertain [on average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) once $X$ is known.

> **NOTE:**
>
> **Theorem 10 (Chain rule for entropy)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$, the [joint entropy](#def-joint-entropy) is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ plus the [conditional entropy](#def-conditional-entropy) of $Y$ given $X$:
>
> $${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{67}$$

> **NOTE:**
>
> *Proof*. With [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, the pair $(X, Y)$ takes a value $(x, y)$ with $\mathbb{P}(X=x, Y=y) > 0$, so [Theorem 7](#thm-surprisal-chain-rule) applies at $(x, y) = (X, Y)$:
>
> $${\mathbb{s}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{68}$$
>
> Both terms on the right are nonnegative, since [no surprisal of a discrete value is negative](https://morrison-lab.github.io/pds/entropy.html#cor-surprisal-discrete-nonnegative), so the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the sum is the sum of the expectation of each term:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}
> &= {\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X, Y\right)\mathclose{}}\right]\mathclose{}} && \text{(joint entropy)} \\
> &= {\mathbb{E}_{X}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} + {\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}} && \text{(expectation of a sum)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. && \text{(both entropies)}
> \end{aligned}
> \tag{69}$$
>
> The first line is [Definition 10](#def-joint-entropy), and the last line is [Remark 8](#rem-entropy-expected-surprisal) and [Definition 12](#def-conditional-entropy).

> **NOTE:**
>
> **Example 26 (Adding up the uncertainty of two tosses)**  
>
> For the two tosses of [Example 21](#exm-joint-entropy-two-tosses), the first toss has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 1$ [bit](#def-bit). [Example 23](#exm-conditional-entropy-two-tosses) finds the [conditional entropy](#def-conditional-entropy) ${\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} = 0.5$ bits. [Theorem 10](#thm-entropy-chain-rule) adds the two to give the [joint entropy](#def-joint-entropy):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}
> &= 1 + 0.5 \\
> &= 1.5 \text{ bits},
> \end{aligned}
> \tag{70}$$
>
> the value that [Example 21](#exm-joint-entropy-two-tosses) finds from the three [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair).

> **NOTE:**
>
> *Remark 13* (The chain rule for entropy is the chain rule for surprisal on average).
>
> [Theorem 7](#thm-surprisal-chain-rule) holds for each pair of [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $(x, y)$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Each [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in [Theorem 10](#thm-entropy-chain-rule) is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the matching [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), by [Definition 10](#def-joint-entropy), [Remark 8](#rem-entropy-expected-surprisal) and [Definition 12](#def-conditional-entropy):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} &= {\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X, Y\right)\mathclose{}}\right]\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} &= {\mathbb{E}_{X}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} &= {\mathbb{E}_{X, Y}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{71}$$
>
> So the chain rule for entropy is the chain rule for surprisal, averaged over the pair $(X, Y)$. The [joint surprisal](#def-joint-surprisal) is the surprisal of the pair $(X, Y)$, so the [joint entropy](#def-joint-entropy) is also the entropy of that pair.

> **NOTE:**
>
> **Corollary 3 (Chain rule for entropy, other order)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$, the [joint entropy](#def-joint-entropy) is the [conditional entropy](#def-conditional-entropy) of $X$ given $Y$ plus the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$:
>
> $${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}. \tag{72}$$

> **NOTE:**
>
> *Proof*. The pair $(Y, X)$ takes each value $(y, x)$ with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $(X, Y)$ takes $(x, y)$, so
>
> $${\mathbb{H}\mathopen{}\left(Y, X\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}. \tag{73}$$
>
> The [chain rule](#thm-entropy-chain-rule), applied with the roles of $X$ and $Y$ exchanged, gives
>
> $${\mathbb{H}\mathopen{}\left(Y, X\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}. \tag{74}$$
>
> Combining the two displays gives the claim.

> **NOTE:**
>
> **Example 27 (Learning the second toss first)**  
>
> Take the two tosses of [Example 21](#exm-joint-entropy-two-tosses) in the other order. $Y$ is $0$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. Given $Y= 1$, the first toss was heads for certain. Given $Y= 0$, it was tails with probability $2/3$. The chunk computes the two [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) terms in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> entropy_bits <- function(p) -sum(p * log2(p))
> p_second <- c(3 / 4, 1 / 4)
> p_first_given_zero <- c(2 / 3, 1 / 3)
> h_second <- entropy_bits(p_second)
> h_first_given_zero <- entropy_bits(p_first_given_zero)
> h_first_given_second <- 3 / 4 * h_first_given_zero + 1 / 4 * 0
> c(
>   h_second = h_second,
>   h_first_given_second = h_first_given_second,
>   sum = h_second + h_first_given_second
> )
> #>             h_second h_first_given_second                  sum 
> #>            0.8112781            0.6887219            1.5000000
> ```
>
> The sum in [Corollary 3](#cor-entropy-chain-rule-reversed) is
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
> &\approx 0.689 + 0.811 \\
> &= 1.5 \text{ bits}.
> \end{aligned}
> \tag{75}$$
>
> The split differs from the one in [Example 26](#exm-entropy-chain-rule-two-tosses), and the [joint entropy](#def-joint-entropy) is the same.

> **NOTE:**
>
> **Corollary 4 (Conditional entropy as a difference)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the [conditional entropy](#def-conditional-entropy) of $X$ given $Y$ is their [joint entropy](#def-joint-entropy) minus the entropy of $Y$:
>
> $${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}. \tag{76}$$

> **NOTE:**
>
> *Proof*. Subtract ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$ from both sides of [Corollary 3](#cor-entropy-chain-rule-reversed):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}.
> \end{aligned}
> \tag{77}$$

> **NOTE:**
>
> **Example 28 (Chain rule for entropy with a noisy copy)**  
>
> Let $X$ be a fair coin toss, coded $0$ or $1$. Let $Y$ be a noisy copy of $X$: it equals $X$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ and the other value with probability $0.2$. The [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution) gives probability $0.4$ to $(0, 0)$ and $(1, 1)$, and $0.1$ to $(0, 1)$ and $(1, 0)$. The chunk computes each [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) from its definition, in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> entropy <- function(p) -sum(p * log2(p))
> joint <- matrix(
>   data = c(0.4, 0.1, 0.1, 0.4),
>   nrow = 2,
>   dimnames = list(x = 0:1, y = 0:1)
> )
> p_y <- colSums(joint)
> cond_x_given_y <- sweep(x = joint, MARGIN = 2, STATS = p_y, FUN = "/")
> h_x_given_y_values <- apply(X = cond_x_given_y, MARGIN = 2, FUN = entropy)
> h_x_given_y <- sum(p_y * h_x_given_y_values)
> h_xy <- entropy(joint)
> h_y <- entropy(p_y)
> c(h_xy = h_xy, h_x_given_y = h_x_given_y, h_y = h_y)
> #>        h_xy h_x_given_y         h_y 
> #>   1.7219281   0.7219281   1.0000000
> ```
>
> The chunk computes ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$ as the average of the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) given each value of $Y$, as in [Theorem 9](#thm-conditional-entropy-average) with $X$ and $Y$ exchanged. Here ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} = 1.722$ bits, ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} = 0.722$ bits and ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1$ bits. The same numbers agree with two other results, again in bits:
>
> - ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1.722$, which is ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}$ by [Corollary 3](#cor-entropy-chain-rule-reversed).
> - ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 0.722$, which is ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$ by [Corollary 4](#cor-conditional-entropy-difference).

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (Two reports about one card)** A card is drawn [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from a full deck of $52$. You learn first that it is a heart, and then that it is the ace of hearts.
>
> How many [bits](#def-bit) of [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) does the second report carry, given the first?

> **NOTE:**
>
> *Solution 1*. One heart in thirteen is the ace. So in [bits](#def-bit) the second report carries the [conditional surprisal](#def-conditional-surprisal)
>
> $${\mathbb{s}\mathopen{}\left(\text{ace} \mid\text{heart}\right)\mathclose{}} = \log_2 13 \approx 3.70. \tag{78}$$
>
> One card in four is a heart, so the first report carries the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal)
>
> $${\mathbb{s}\mathopen{}\left(\text{heart}\right)\mathclose{}} = \log_2 4 = 2. \tag{79}$$
>
> By [Theorem 7](#thm-surprisal-chain-rule) the two add up to the surprisal of the whole card:
>
> $${\mathbb{s}\mathopen{}\left(\text{heart}, \text{ace}\right)\mathclose{}} = \log_2 4 + \log_2 13 = \log_2 52 \approx 5.70. \tag{80}$$

> **NOTE:**
>
> **Exercise 2 (Perplexity of a three-valued variable)** A [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ takes three [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, $1/4$, and $1/4$.
>
> What is the [perplexity](#def-perplexity) of $X$?

> **NOTE:**
>
> *Solution 2*. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in [bits](#def-bit) is
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= \tfrac{1}{2} \log_2 2 + \tfrac{1}{4} \log_2 4 + \tfrac{1}{4} \log_2 4 \\
> &= \tfrac{1}{2} + \tfrac{1}{2} + \tfrac{1}{2} \\
> &= 1.5,
> \end{aligned}
> \tag{81}$$
>
> so the [perplexity](#def-perplexity) is $2^{1.5} \approx 2.83$. It is a little under $3$, the perplexity of three equally likely [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) ([Example 12](#exm-perplexity-uniform)).

> **NOTE:**
>
> **Exercise 3 (A number and its parity)** Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$, and let $Y$ be $1$ if $X$ is odd and $0$ if it is even.
>
> Find the [conditional entropy](#def-conditional-entropy) ${\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}}$ in [bits](#def-bit).

> **NOTE:**
>
> *Solution 3*. Given $Y$, two values of $X$ are left, and they are equally likely. So ${\mathbb{H}\mathopen{}\left(X\mid Y= y\right)\mathclose{}} = \log_2 2 = 1$ for both values $y$, and by [Theorem 9](#thm-conditional-entropy-average) the [conditional entropy](#def-conditional-entropy) is their average:
>
> $${\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} = 1 \text{ bit}. \tag{82}$$
>
> The chain rule checks this number. Given $X$, the parity $Y$ is certain, so ${\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} = 0$. Then the two orders of the chain rule ([Theorem 10](#thm-entropy-chain-rule) and [Corollary 3](#cor-entropy-chain-rule-reversed)) agree on the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} &= 2 + 0 = 2, \\
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} &= 1 + 1 = 2.
> \end{aligned}
> \tag{83}$$

## 4 Further pages

The next page covers [mutual information](mutual-information.llms.md#def-mutual-information). The page after it covers [chain rules](chain-rules.llms.md#sec-chain-rules).

## Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.1.1](#ref-duchi2026information)): [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence), defined together. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, chap. 2](#ref-cover2006elements)): [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and its relatives, with proofs of their properties.
> - MacKay ([2003, secs. 2.4 and 4.1](#ref-mackay2003information)): [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal), with weighing puzzles.
> - Leinster ([2021, secs. 2.2 and 2.4](#ref-leinster2021entropy)): the properties of [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), and its use as a measure of diversity. A free copy is on [arXiv](https://arxiv.org/abs/2012.02113).

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Grinstead, Charles M., and J. Laurie Snell. 1997. *Introduction to Probability*. 2nd ed. American Mathematical Society.

International Electrotechnical Commission. 2008. *Quantities and Units — Part 13: Information Science and Technology*. IEC 80000-13:2008. International Electrotechnical Commission.

Jelinek, F., R. L. Mercer, L. R. Bahl, and J. K. Baker. 1977. “Perplexity—a Measure of the Difficulty of Speech Recognition Tasks.” *The Journal of the Acoustical Society of America* 62 (S1): S63. <https://doi.org/10.1121/1.2016299>.

Leinster, Tom. 2021. *Entropy and Diversity: The Axiomatic Approach*. Cambridge University Press. <https://doi.org/10.1017/9781108963558>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Rényi, Alfréd. 1961. “On Measures of Entropy and Information.” In *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, Volume 1: Contributions to the Theory of Statistics*, edited by Jerzy Neyman. University of California Press. <https://projecteuclid.org/euclid.bsmsp/1200512181>.

Wikipedia contributors. 2026. *Rényi Entropy — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/R%C3%A9nyi_entropy>.

Back to top
