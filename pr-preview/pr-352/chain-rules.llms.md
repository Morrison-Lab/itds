# Chain rules and stationary sequences

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 13:15:52 (PST)

The [chain rule for entropy](entropy.llms.md#thm-entropy-chain-rule) splits the entropy of a pair of [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable). The same [argument](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-logical-argument) extends to longer lists of variables and to [mutual information](mutual-information.llms.md#def-mutual-information).

# 1 Chain rules

> **NOTE:**
>
> **Theorem 1 (Chain rule for surprisal, many variables)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X_1, \ldots, X_n$ and [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x_1, \ldots, x_n$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathbb{P}(X_1=x_1, \ldots, X_n=x_n)$, the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of all the values together is the sum of the surprisal of each value given the ones before it:
>
> $${\mathbb{s}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}} = \sum_{i=1}^{n} {\mathbb{s}\mathopen{}\left(x_i \mid x_1, \ldots, x_{i-1}\right)\mathclose{}}, \tag{1}$$
>
> where the term for $i = 1$ is ${\mathbb{s}\mathopen{}\left(x_1\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. The proof is by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $n$. The claim for $n = 1$ is ${\mathbb{s}\mathopen{}\left(x_1\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x_1\right)\mathclose{}}$.
>
> Let $n \ge 2$. Suppose the claim holds for $n - 1$ variables. Treat $(X_1, \ldots, X_{n-1})$ as a single variable, with value $(x_1, \ldots, x_{n-1})$. That value has positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), since $\mathbb{P}(X_1=x_1, \ldots, X_{n-1}=x_{n-1}) \ge \mathbb{P}(X_1=x_1, \ldots, X_n=x_n) > 0$. The [chain rule for the surprisal of two variables](entropy.llms.md#thm-surprisal-chain-rule) gives
>
> $${\mathbb{s}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(x_1, \ldots, x_{n-1}\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(x_n \mid x_1, \ldots, x_{n-1}\right)\mathclose{}}. \tag{2}$$
>
> The induction hypothesis expands the first summand on the right:
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x_1, \ldots, x_n\right)\mathclose{}}
> &= \sum_{i=1}^{n-1} {\mathbb{s}\mathopen{}\left(x_i \mid x_1, \ldots, x_{i-1}\right)\mathclose{}} + {\mathbb{s}\mathopen{}\left(x_n \mid x_1, \ldots, x_{n-1}\right)\mathclose{}} && \text{(claim for $n - 1$)} \\
> &= \sum_{i=1}^{n} {\mathbb{s}\mathopen{}\left(x_i \mid x_1, \ldots, x_{i-1}\right)\mathclose{}}. && \text{(last term joins the sum)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Example 1 (Chain rule for surprisal along a chain of noisy copies)**  
>
> Let $X_1$ be a fair coin toss, coded $0$ or $1$. Let $X_2$ be a noisy copy of $X_1$ that flips it with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, and let $X_3$ be a noisy copy of $X_2$ that flips it with probability $0.2$, independently of $X_1$ given $X_2$. The chunk computes the [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of the values $(x_1, x_2, x_3) = (0, 0, 1)$, in [bits](entropy.llms.md#def-bit), and compares the [joint surprisal](entropy.llms.md#def-joint-surprisal) with the sum in [Theorem 1](#thm-surprisal-chain-rule-n).
>
> Show code
>
> ``` downlit
> s_x1 <- -log2(0.5)
> s_x2_given_x1 <- -log2(0.8)
> s_x3_given_x12 <- -log2(0.2)
> s_joint <- -log2(0.5 * 0.8 * 0.2)
> c(sum = s_x1 + s_x2_given_x1 + s_x3_given_x12, joint = s_joint)
> #>      sum    joint 
> #> 3.643856 3.643856
> ```
>
> The first term of the sum is ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit). The second is the [conditional surprisal](entropy.llms.md#def-conditional-surprisal) of $x_2 = 0$ given $x_1 = 0$, a copy that keeps its value, so ${\mathbb{s}\mathopen{}\left(0 \mid 0\right)\mathclose{}} = 0.322$ bits. The third is the conditional surprisal of $x_3 = 1$ given $(x_1, x_2) = (0, 0)$, a copy that flips, so ${\mathbb{s}\mathopen{}\left(1 \mid 0, 0\right)\mathclose{}} = 2.322$ bits. The sum is $3.644$ bits, which equals ${\mathbb{s}\mathopen{}\left(0, 0, 1\right)\mathclose{}} = 3.644$ bits. The rare flip from $X_2$ to $X_3$ carries most of the surprisal.

> **NOTE:**
>
> **Theorem 2 (Chain rule for entropy, many variables)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X_1, \ldots, X_n$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the [joint entropy](entropy.llms.md#def-joint-entropy) is the sum of the entropy of each variable given the ones before it:
>
> $${\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}} = \sum_{i=1}^{n} {\mathbb{H}\mathopen{}\left(X_i \mid X_1, \ldots, X_{i-1}\right)\mathclose{}}, \tag{4}$$
>
> where the term for $i = 1$ is ${\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. With [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, the tuple $(X_1, \ldots, X_n)$ takes a value $(x_1, \ldots, x_n)$ with $\mathbb{P}(X_1=x_1, \ldots, X_n=x_n) > 0$, so [Theorem 1](#thm-surprisal-chain-rule-n) applies at $(x_1, \ldots, x_n) = (X_1, \ldots, X_n)$:
>
> $${\mathbb{s}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}} = \sum_{i=1}^{n} {\mathbb{s}\mathopen{}\left(X_i \mid X_1, \ldots, X_{i-1}\right)\mathclose{}}. \tag{5}$$
>
> Every term on the right is nonnegative, since [no surprisal of a discrete value is negative](https://morrison-lab.github.io/pds/entropy.html#cor-surprisal-discrete-nonnegative), so the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the sum is the sum of the expectation of each term:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}\right]\mathclose{}} && \text{(joint entropy)} \\
> &= \sum_{i=1}^{n} {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X_i \mid X_1, \ldots, X_{i-1}\right)\mathclose{}}\right]\mathclose{}} && \text{(expectation of a sum)} \\
> &= \sum_{i=1}^{n} {\mathbb{H}\mathopen{}\left(X_i \mid X_1, \ldots, X_{i-1}\right)\mathclose{}}. && \text{(conditional entropy)}
> \end{aligned}
> \tag{6}$$
>
> The first line is the [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [joint entropy](entropy.llms.md#def-joint-entropy), with $(X_1, \ldots, X_{n-1})$ as its first variable and $X_n$ as its second. The last line is the definition of [conditional entropy](entropy.llms.md#def-conditional-entropy), with $(X_1, \ldots, X_{i-1})$ as its first variable and $X_i$ as its second, and the remark that [the entropy is an expected surprisal](entropy.llms.md#rem-entropy-expected-surprisal) for the term $i = 1$.

> **NOTE:**
>
> **Example 2 (Chain rule for entropy along a chain of noisy copies)**  
>
> Let $X_1$ be a fair coin toss, coded $0$ or $1$. Let $X_2$ be a noisy copy of $X_1$ that flips it with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, and let $X_3$ be a noisy copy of $X_2$ that flips it with probability $0.2$, independently of $X_1$ given $X_2$. The chunk builds the [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) of $(X_1, X_2, X_3)$ and compares their [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), in [bits](entropy.llms.md#def-bit), with the sum in [Theorem 2](#thm-entropy-chain-rule-n).
>
> Show code
>
> ``` downlit
> flip <- 0.2
> channel <- matrix(
>   data = c(1 - flip, flip, flip, 1 - flip),
>   nrow = 2,
>   byrow = TRUE
> )
> joint <- array(data = 0, dim = c(2, 2, 2))
> for (x1 in 1:2) {
>   for (x2 in 1:2) {
>     for (x3 in 1:2) {
>       joint[x1, x2, x3] <- 0.5 * channel[x1, x2] * channel[x2, x3]
>     }
>   }
> }
> h_joint <- -sum(joint * log2(joint))
> h_coin <- -flip * log2(flip) - (1 - flip) * log2(1 - flip)
> h_sum <- 1 + h_coin + h_coin
> c(h_joint = h_joint, h_sum = h_sum)
> #>  h_joint    h_sum 
> #> 2.443856 2.443856
> ```
>
> The first term of the sum is ${\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit). Given $X_1$, the variable $X_2$ is a coin with flip probability $0.2$, and given $(X_1, X_2)$ the variable $X_3$ is the same kind of coin, so each of the other two terms is $0.722$ bits. The sum is $2.444$ bits, which equals ${\mathbb{H}\mathopen{}\left(X_1, X_2, X_3\right)\mathclose{}} = 2.444$ bits.

> **NOTE:**
>
> **Definition 1 (Conditional mutual information)** The **conditional mutual information** of [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ given a third one, $Z$, with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), is the reduction in the [conditional entropy](entropy.llms.md#def-conditional-entropy) of $Y$ given $Z$ from also learning $X$:
>
> $${\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(Y \mid Z\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z\right)\mathclose{}}. \tag{7}$$

> **NOTE:**
>
> **Example 3 (Conditional mutual information along a chain of noisy copies)**  
>
> Take the chain of noisy copies $X_1$, $X_2$, $X_3$ from [Example 2](#exm-entropy-chain-rule-n-copies). Once $X_2$ is known, $X_1$ adds nothing to the [prediction](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) of $X_3$, so ${\mathbb{H}\mathopen{}\left(X_3 \mid X_1, X_2\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X_3 \mid X_2\right)\mathclose{}}$, which is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $h$ of a coin with flip [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$. The chunk computes the [conditional mutual information](#def-conditional-mutual-information).
>
> Show code
>
> ``` downlit
> flip <- 0.2
> h_coin <- -flip * log2(flip) - (1 - flip) * log2(1 - flip)
> h_x3_given_x2 <- h_coin
> h_x3_given_x1_x2 <- h_coin
> h_x3_given_x2 - h_x3_given_x1_x2
> #> [1] 0
> ```
>
> So ${\mathbb{I}\mathopen{}\left(X_1 ; X_3 \mid X_2\right)\mathclose{}} = 0$ [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> **Theorem 3 (Chain rule for mutual information)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, $Y$ and $Z$ whose [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$ and ${\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}}$ are finite,
>
> $${\mathbb{I}\mathopen{}\left(X, Z ; Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(Z ; Y\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}}. \tag{8}$$

> **NOTE:**
>
> *Proof*. By the formula for [mutual information as a drop in entropy](mutual-information.llms.md#thm-mutual-information-reduction), applied to the pair $(X, Z)$ and to $Z$,
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X, Z ; Y\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z\right)\mathclose{}} \\
> {\mathbb{I}\mathopen{}\left(Z ; Y\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid Z\right)\mathclose{}}.
> \end{aligned}
> \tag{9}$$
>
> Subtracting the second display from the first gives
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X, Z ; Y\right)\mathclose{}} - {\mathbb{I}\mathopen{}\left(Z ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y \mid Z\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z\right)\mathclose{}} \\
> &= {\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}},
> \end{aligned}
> \tag{10}$$
>
> where the last line is [Definition 1](#def-conditional-mutual-information).

> **NOTE:**
>
> **Example 4 (Chain rule for mutual information along a chain of noisy copies)**  
>
> For the chain in [Example 2](#exm-entropy-chain-rule-n-copies), the [marginal distribution](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) of $X_3$ is a fair coin, so ${\mathbb{H}\mathopen{}\left(X_3\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit). The chunk computes the [mutual information](mutual-information.llms.md#def-mutual-information) of $X_3$ with $X_2$, and with the pair $(X_1, X_2)$.
>
> Show code
>
> ``` downlit
> flip <- 0.2
> h_coin <- -flip * log2(flip) - (1 - flip) * log2(1 - flip)
> h_x3_given_x1_x2 <- h_coin
> i_x2_x3 <- 1 - h_coin
> i_pair_x3 <- 1 - h_x3_given_x1_x2
> c(i_x2_x3 = i_x2_x3, i_pair_x3 = i_pair_x3)
> #>   i_x2_x3 i_pair_x3 
> #> 0.2780719 0.2780719
> ```
>
> Here ${\mathbb{I}\mathopen{}\left(X_2 ; X_3\right)\mathclose{}} = 0.278$ [bits](entropy.llms.md#def-bit) and ${\mathbb{I}\mathopen{}\left(X_1, X_2 ; X_3\right)\mathclose{}} = 0.278$ bits. The difference is ${\mathbb{I}\mathopen{}\left(X_1 ; X_3 \mid X_2\right)\mathclose{}} = 0$ ([Theorem 3](#thm-mutual-information-chain-rule)), as in [Example 3](#exm-conditional-mutual-information).

> **NOTE:**
>
> **Theorem 4 (Conditional mutual information is nonnegative)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, $Y$ and $Z$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy),
>
> $${\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}} \ge 0. \tag{11}$$

> **NOTE:**
>
> *Proof*. For each value $z$ with $\mathbb{P}(Z=z) > 0$, let ${\mathbb{I}_{z}\mathopen{}\left(X ; Y\right)\mathclose{}}$ be the [mutual information](mutual-information.llms.md#def-mutual-information) of $X$ and $Y$ computed from their joint [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) given $Z=z$, so that ${\mathbb{I}_{z}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y \mid Z=z\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z=z\right)\mathclose{}}$. Applying the [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [conditional entropy](entropy.llms.md#def-conditional-entropy) to ${\mathbb{H}\mathopen{}\left(Y \mid Z\right)\mathclose{}}$ and to ${\mathbb{H}\mathopen{}\left(Y \mid X, Z\right)\mathclose{}}$ expands each over the values $z$ of $Z$:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y \mid Z\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z\right)\mathclose{}} \\
> &= \sum_z \mathbb{P}(Z=z) \mathopen{}\left[{\mathbb{H}\mathopen{}\left(Y \mid Z=z\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X, Z=z\right)\mathclose{}}\right]\mathclose{} \\
> &= \sum_z \mathbb{P}(Z=z) \, {\mathbb{I}_{z}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \end{aligned}
> \tag{12}$$
>
> Each ${\mathbb{I}_{z}\mathopen{}\left(X ; Y\right)\mathclose{}}$ is nonnegative, since [mutual information is nonnegative](mutual-information.llms.md#thm-mutual-information-nonnegative). Since $\mathbb{P}(Z=z) \ge 0$ as well, every summand $\mathbb{P}(Z=z) \, {\mathbb{I}_{z}\mathopen{}\left(X ; Y\right)\mathclose{}}$ is nonnegative, so ${\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 5 (Learning a third variable can create information)**  
>
> Let $X$ and $Y$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) fair coins, coded $0$ or $1$, and let $Z = X + Y \bmod 2$ record whether they differ. The two coins are independent, so ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0$, by the [equality case for independent variables](mutual-information.llms.md#thm-mutual-information-nonnegative). Given $Z$, each of $X$ and $Y$ determines the other. The chunk computes the [conditional mutual information](#def-conditional-mutual-information) from the [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf), in [bits](entropy.llms.md#def-bit).
>
> Show code
>
> ``` downlit
> entropy <- function(p) -sum(p[p > 0] * log2(p[p > 0]))
> joint <- array(data = 0, dim = c(2, 2, 2))
> for (x in 0:1) {
>   for (y in 0:1) {
>     z <- (x + y) %% 2
>     joint[x + 1, y + 1, z + 1] <- 0.25
>   }
> }
> h_xyz <- entropy(joint)
> h_xz <- entropy(apply(X = joint, MARGIN = c(1, 3), FUN = sum))
> h_yz <- entropy(apply(X = joint, MARGIN = c(2, 3), FUN = sum))
> h_z <- entropy(apply(X = joint, MARGIN = 3, FUN = sum))
> h_y_given_z <- h_yz - h_z
> h_y_given_xz <- h_xyz - h_xz
> h_y_given_z - h_y_given_xz
> #> [1] 1
> ```
>
> So ${\mathbb{I}\mathopen{}\left(X ; Y \mid Z\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit), which is nonnegative ([Theorem 4](#thm-conditional-mutual-information-nonnegative)), although ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0$.

> **NOTE:**
>
> **Definition 2 (Markov chain of three random variables)** [Discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$, $Y$ and $Z$ form a **Markov chain** $X \to Y \to Z$ ([Cover and Thomas 2006, sec. 2.8](#ref-cover2006elements)) if $X$ and $Z$ are [conditionally independent](https://morrison-lab.github.io/pds/independence.html#def-cind) given $Y$: for every value $y$ with $\mathbb{P}(Y=y) > 0$ and all values $x$ and $z$,
>
> $$\mathbb{P}(X=x, Z=z \mid Y=y) = \mathbb{P}(X=x \mid Y=y) \, \mathbb{P}(Z=z \mid Y=y). \tag{13}$$

> **NOTE:**
>
> **Example 6 (A chain of noisy copies is a Markov chain)**  
>
> In [Example 2](#exm-entropy-chain-rule-n-copies), each of $X_2$ and $X_3$ is a noisy copy of the variable before it. So $X_3$ depends on $X_1$ only through $X_2$. The chunk builds the [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) of $(X_1, X_2, X_3)$ and checks the defining equation of the chain $X_1 \to X_2 \to X_3$ for each value of $X_2$.
>
> Show code
>
> ``` downlit
> flip <- 0.2
> copy <- matrix(
>   data = c(1 - flip, flip, flip, 1 - flip),
>   nrow = 2
> )
> joint <- array(data = 0, dim = c(2, 2, 2))
> for (x1 in 1:2) {
>   for (x2 in 1:2) {
>     for (x3 in 1:2) {
>       joint[x1, x2, x3] <- 0.5 * copy[x1, x2] * copy[x2, x3]
>     }
>   }
> }
> gaps <- numeric(2)
> for (x2 in 1:2) {
>   slice <- joint[, x2, ]
>   given_x2 <- slice / sum(slice)
>   product <- outer(rowSums(given_x2), colSums(given_x2))
>   gaps[x2] <- max(abs(given_x2 - product))
> }
> gaps
> #> [1] 1.110223e-16 1.110223e-16
> ```
>
> Both gaps are zero up to rounding, so $X_1$ and $X_3$ are [conditionally independent](https://morrison-lab.github.io/pds/independence.html#def-cind) given $X_2$.

> **NOTE:**
>
> **Lemma 1 (Conditional mutual information along a Markov chain)** If $X \to Y \to Z$ is a [Markov chain](#def-markov-chain) and the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$, $Y$ and $Z$ are finite, then
>
> $${\mathbb{I}\mathopen{}\left(Z ; X \mid Y\right)\mathclose{}} = 0. \tag{14}$$

> **NOTE:**
>
> *Proof*. Fix values $y$ and $z$ with $\mathbb{P}(Y=y, Z=z) > 0$. Dividing the defining equation of the chain by $\mathbb{P}(Z=z \mid Y=y)$ gives
>
> $$\mathbb{P}(X=x \mid Y=y, Z=z) = \mathbb{P}(X=x \mid Y=y) \tag{15}$$
>
> for every $x$. So the [entropy given](entropy.llms.md#def-entropy-given-value) $(Y, Z) = (y, z)$ is the entropy given $Y = y$. Averaging over $(Y, Z)$ and over $Y$ gives
>
> $${\mathbb{H}\mathopen{}\left(X \mid Y, Z\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}. \tag{16}$$
>
> By [Definition 1](#def-conditional-mutual-information),
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(Z ; X \mid Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Z, Y\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y, Z\right)\mathclose{}} \\
> &= 0.
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 7 (A later copy adds nothing once the middle one is known)**  
>
> In the chain $X_1 \to X_2 \to X_3$ of [Example 6](#exm-markov-chain-noisy-copies), suppose that $X_2 = 1$. Then $X_1$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$, whether $X_3$ is $0$ or $1$. The same holds for $X_2 = 0$ with the two values exchanged. So the [conditional entropy](entropy.llms.md#def-conditional-entropy) of $X_1$ is about $0.722$ [bits](entropy.llms.md#def-bit) with or without $X_3$. The [conditional mutual information](#def-conditional-mutual-information) is
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X_3 ; X_1 \mid X_2\right)\mathclose{}}
> &\approx 0.722 - 0.722 \\
> &= 0.
> \end{aligned}
> \tag{18}$$
>
> Alone, $X_3$ does tell something about $X_1$: the two are equal with probability $0.68$.

> **NOTE:**
>
> **Theorem 5 (Data processing inequality)** If $X \to Y \to Z$ is a [Markov chain](#def-markov-chain) and the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$, $Y$ and $Z$ are finite, then
>
> $${\mathbb{I}\mathopen{}\left(X ; Z\right)\mathclose{}} \le {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{19}$$

> **NOTE:**
>
> *Proof*. The [chain rule](#thm-mutual-information-chain-rule) for the pair $(Z, Y)$ and the pair $(Y, Z)$ gives
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(Z, Y ; X\right)\mathclose{}} &= {\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Z ; X \mid Y\right)\mathclose{}} \\
> {\mathbb{I}\mathopen{}\left(Y, Z ; X\right)\mathclose{}} &= {\mathbb{I}\mathopen{}\left(Z ; X\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Y ; X \mid Z\right)\mathclose{}}.
> \end{aligned}
> \tag{20}$$
>
> The pairs $(Z, Y)$ and $(Y, Z)$ contain the same two variables, so ${\mathbb{I}\mathopen{}\left(Z, Y ; X\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(Y, Z ; X\right)\mathclose{}}$. By [Lemma 1](#lem-markov-chain-conditional-mutual-information), ${\mathbb{I}\mathopen{}\left(Z ; X \mid Y\right)\mathclose{}} = 0$. By [Theorem 4](#thm-conditional-mutual-information-nonnegative), ${\mathbb{I}\mathopen{}\left(Y ; X \mid Z\right)\mathclose{}} \ge 0$. Therefore
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}}
> &= {\mathbb{I}\mathopen{}\left(Z ; X\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Y ; X \mid Z\right)\mathclose{}} \\
> &\ge {\mathbb{I}\mathopen{}\left(Z ; X\right)\mathclose{}}.
> \end{aligned}
> \tag{21}$$
>
> Since [mutual information is symmetric](mutual-information.llms.md#thm-mutual-information-symmetric), ${\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ and ${\mathbb{I}\mathopen{}\left(Z ; X\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Z\right)\mathclose{}}$, so ${\mathbb{I}\mathopen{}\left(X ; Z\right)\mathclose{}} \le {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 8 (Each extra noisy copy loses information)** For the chain $X_1 \to X_2 \to X_3$ in [Example 6](#exm-markov-chain-noisy-copies), the chunk computes the [mutual information](mutual-information.llms.md#def-mutual-information) of $X_1$ with $X_2$ and with $X_3$, in [bits](entropy.llms.md#def-bit). Each variable is a fair coin. The variable $X_3$ differs from $X_1$ when exactly one of the two copies flips, which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2 \times 0.2 \times 0.8 = 0.32$.
>
> Show code
>
> ``` downlit
> h_coin <- function(flip) -flip * log2(flip) - (1 - flip) * log2(1 - flip)
> i_x1_x2 <- 1 - h_coin(flip = 0.2)
> i_x1_x3 <- 1 - h_coin(flip = 0.32)
> c(i_x1_x2 = i_x1_x2, i_x1_x3 = i_x1_x3)
> #>    i_x1_x2    i_x1_x3 
> #> 0.27807191 0.09561854
> ```
>
> Here ${\mathbb{I}\mathopen{}\left(X_1 ; X_3\right)\mathclose{}} = 0.096$ bits is below ${\mathbb{I}\mathopen{}\left(X_1 ; X_2\right)\mathclose{}} = 0.278$ bits ([Theorem 5](#thm-data-processing-inequality)).
>
> [Figure 1](#fig-data-processing-inequality-noisy-copies) continues the chain to ten copies.
>
> Show code
>
> ``` downlit
> n_copies <- 0:10
> differs_prob <- (1 - (1 - 2 * 0.2)^n_copies) / 2
> bits_left <- c(1, 1 - h_coin(flip = differs_prob[-1]))
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> barplot(
>   height = bits_left,
>   names.arg = n_copies,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Number of noisy copies in a row",
>   ylab = "Bits about the first variable"
> )
> par(old_par)
> ```
>
> [![Bar chart of bits about the first variable against the number of noisy copies, from 0 to 10. The bars fall quickly: 1 bit with no copy, 0.278 after one, 0.096 after two, 0.034 after three, and almost nothing after five.](chain-rules_files/figure-html/data-processing-inequality-noisy-copies-figure-1.svg)](chain-rules_files/figure-html/data-processing-inequality-noisy-copies-figure-1.svg "Figure 1: The mutual information of the first variable with the last one in a chain of noisy copies.")
>
> Figure 1: The [mutual information](mutual-information.llms.md#def-mutual-information) of the first variable with the last one in a chain of noisy copies.
>
> Each copy keeps less than half of the [bits](entropy.llms.md#def-bit) before it. By [Theorem 5](#thm-data-processing-inequality), no later copy can have more.

# 2 Stationary sequences

> **NOTE:**
>
> **Definition 3 (Stationary sequence)** A **stationary sequence** is a [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) $X_1, X_2, \ldots$ of [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) whose [joint probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) do not change when the sequence is shifted in time: for every length $k \ge 1$, every shift $s \ge 0$ and all values $x_1, \ldots, x_k$,
>
> $$\mathbb{P}(X_{1+s} = x_1, \ldots, X_{k+s} = x_k) = \mathbb{P}(X_1 = x_1, \ldots, X_k = x_k). \tag{22}$$

> **NOTE:**
>
> **Example 9 (A sticky coin)**  
>
> Let $X_1$ be a fair coin toss, coded $0$ or $1$. For each $t \ge 2$, let $X_t$ equal $X_{t-1}$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$ and $1 - X_{t-1}$ with probability $0.1$, independently of $X_1, \ldots, X_{t-2}$ given $X_{t-1}$. If $X_{t-1}$ is fair, then so is $X_t$, because
>
> $$\mathbb{P}(X_t = 1) = 0.9 \cdot \tfrac{1}{2} + 0.1 \cdot \tfrac{1}{2}, \tag{23}$$
>
> which is $1/2$. So, by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $t$, every $X_t$ is $0$ or $1$ with probability $1/2$. The probability that $k$ consecutive tosses take given values is then $1/2$ times $0.9$ for each repeat and $0.1$ for each switch. That product does not depend on which toss the run starts at, so the sticky coin is a [stationary sequence](#def-stationary-sequence).

> **NOTE:**
>
> **Example 10 (An alternating sequence that starts at zero)**  
>
> Let $X_1 = 0$, and let $X_t = 1 - X_{t-1}$ for each $t \ge 2$, so the [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) is $0, 1, 0, 1, \ldots$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$. The sequence is not a [stationary sequence](#def-stationary-sequence): with length $k = 1$ and shift $s = 1$,
>
> $$\mathbb{P}(X_2 = 0) = 0, \tag{24}$$
>
> but
>
> $$\mathbb{P}(X_1 = 0) = 1. \tag{25}$$

> **NOTE:**
>
> **Definition 4 (**$N$-gram model) An $N$-gram model, for an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $N \ge 1$, is a [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) $X_1, X_2, \ldots$ of [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) in which each variable depends on the earlier ones only through the $N - 1$ variables just before it: for every $t > N$ and all values $x_1, \ldots, x_t$ with $\mathbb{P}(X_1 = x_1, \ldots, X_{t-1} = x_{t-1}) > 0$,
>
> $$\mathbb{P}(X_t = x_t \mid X_1 = x_1, \ldots, X_{t-1} = x_{t-1})
> = \mathbb{P}(X_t = x_t \mid X_{t-N+1} = x_{t-N+1}, \ldots, X_{t-1} = x_{t-1}).
> \tag{26}$$

> **NOTE:**
>
> **Example 11 (The sticky coin is a 2-gram model)**  
>
> In the [sticky coin](#exm-stationary-sequence), given all the earlier tosses, $X_t$ repeats $X_{t-1}$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. That [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) involves only the one toss just before $X_t$, so the sticky coin is a 2-gram model ([Definition 4](#def-n-gram-model)).

> **NOTE:**
>
> **Example 12 (A sequence that repeats every second value)**  
>
> Let $X_1$ and $X_2$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) fair coin tosses, coded $0$ or $1$, and let $X_t = X_{t-2}$ for each $t \ge 3$. The [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) is not a 2-gram model ([Definition 4](#def-n-gram-model)). Given both earlier tosses, $X_3$ is fixed:
>
> $$\mathbb{P}(X_3 = 0 \mid X_1 = 0, X_2 = 0) = 1. \tag{27}$$
>
> Given $X_2$ alone, $X_3 = X_1$ is still a fair coin, because $X_1$ is independent of $X_2$:
>
> $$\mathbb{P}(X_3 = 0 \mid X_2 = 0) = \frac{1}{2}. \tag{28}$$
>
> The sequence is a 3-gram model, because $X_t$ is fixed by $X_{t-2}$, one of the two variables just before it.

> **NOTE:**
>
> *Remark 1* (Guessing a text backward). A reader can guess a text one character at a time from its start, guessing each character from the characters already read. The reader can also guess it from its end, guessing each character from the characters that follow it. Most people find the backward game harder. That raises a question: does a reversed text carry more information per character than the text read forward ([MacKay 2003](#ref-mackay2003information), exercise 8.11)?

> **NOTE:**
>
> **Exercise 1 (The whole text has the same entropy in both orders)** Let $X_1, \ldots, X_n$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv). Read the variables forward, and add up the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of each one given those before it. Then read them backward and do the same:
>
> $$\sum_{t=1}^{n} {\mathbb{H}\mathopen{}\left(X_t \mid X_1, \ldots, X_{t-1}\right)\mathclose{}}
> = \sum_{t=1}^{n} {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_n\right)\mathclose{}}.
> \tag{29}$$
>
> The term for $t = 1$ on the left and the term for $t = n$ on the right have no condition.
>
> Show that the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) are equal, using the [chain rule for entropy](#thm-entropy-chain-rule-n).

> **NOTE:**
>
> *Solution 1*.
>
> Listing the same variables in another order does not change their [joint entropy](entropy.llms.md#def-joint-entropy), because the reordered vector takes each reordered value with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), as in the proof of the [chain rule in the other order](entropy.llms.md#cor-entropy-chain-rule-reversed). For the same reason, reordering the variables in a condition does not change a [conditional entropy](entropy.llms.md#def-conditional-entropy). The [chain rule](#thm-entropy-chain-rule-n), with the variables in their usual order, gives
>
> $${\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}} = \sum_{t=1}^{n} {\mathbb{H}\mathopen{}\left(X_t \mid X_1, \ldots, X_{t-1}\right)\mathclose{}}. \tag{30}$$
>
> With the variables listed as $X_n, X_{n-1}, \ldots, X_1$, the $i$th variable is $X_{n+1-i}$, and the variables before it are $X_n, \ldots, X_{n+2-i}$. So
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X_n, \ldots, X_1\right)\mathclose{}} && \text{(same variables)} \\
> &= \sum_{i=1}^{n} {\mathbb{H}\mathopen{}\left(X_{n+1-i} \mid X_n, \ldots, X_{n+2-i}\right)\mathclose{}} && \text{(chain rule)} \\
> &= \sum_{t=1}^{n} {\mathbb{H}\mathopen{}\left(X_t \mid X_n, \ldots, X_{t+1}\right)\mathclose{}} && \text{($t = n + 1 - i$)} \\
> &= \sum_{t=1}^{n} {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_n\right)\mathclose{}}. && \text{(same condition)}
> \end{aligned}
> \tag{31}$$
>
> Both [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) equal ${\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}$, so they equal each other.

> **NOTE:**
>
> **Exercise 2 (Conditional entropy of an** $N$-gram model read forward) Let $X_1, X_2, \ldots$ be a [stationary sequence](#def-stationary-sequence) that is also an $N$-gram model with $N \ge 2$. For every $t > N$, show that the forward [conditional entropy](entropy.llms.md#def-conditional-entropy) of $X_t$ is
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_1, \ldots, X_{t-1}\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_N\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_{N-1}\right)\mathclose{}}.
> \tag{32}$$

> **NOTE:**
>
> *Solution 2*. To shorten the displays, write $p(x_a, \ldots, x_b)$ for $\mathbb{P}(X_a = x_a, \ldots, X_b = x_b)$, and $p(x_a \mid x_c, \ldots, x_d)$ for $\mathbb{P}(X_a = x_a \mid X_c = x_c, \ldots, X_d = x_d)$. Each value’s subscript says which variable takes it.
>
> For values $x_1, \ldots, x_{t-1}$ with $p(x_1, \ldots, x_{t-1}) > 0$, The [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [entropy given one value](entropy.llms.md#def-entropy-given-value) makes ${\mathbb{H}\mathopen{}\left(X_t \mid X_1 = x_1, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}}$ a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the [conditional probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) $p(\cdot \mid x_1, \ldots, x_{t-1})$ alone. The $N$-gram model makes that conditional probability mass function equal to $p(\cdot \mid x_{t-N+1}, \ldots, x_{t-1})$, so
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_1 = x_1, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1} = x_{t-N+1}, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}}.
> \tag{33}$$
>
> Then
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_t \mid X_1, \ldots, X_{t-1}\right)\mathclose{}}
> &= \sum_{x_1, \ldots, x_{t-1}} p(x_1, \ldots, x_{t-1}) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_1 = x_1, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}} \\
> &= \sum_{x_1, \ldots, x_{t-1}} p(x_1, \ldots, x_{t-1}) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1} = x_{t-N+1}, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}} \\
> &= \sum_{x_{t-N+1}, \ldots, x_{t-1}} p(x_{t-N+1}, \ldots, x_{t-1}) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1} = x_{t-N+1}, \ldots, X_{t-1} = x_{t-1}\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}}.
> \end{aligned}
> \tag{34}$$
>
> The first line writes the [conditional entropy as an average](entropy.llms.md#thm-conditional-entropy-average), with $(X_1, \ldots, X_{t-1})$ as the conditioning variable. The second line uses the display above. The third line sums over $x_1, \ldots, x_{t-N}$ first: the second factor of each term does not depend on them, and summing $p(x_1, \ldots, x_{t-1})$ over them gives the [marginal](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) $p(x_{t-N+1}, \ldots, x_{t-1})$. The fourth line is the [average over conditions](entropy.llms.md#thm-conditional-entropy-average) again.
>
> The two-variable [chain rule](entropy.llms.md#thm-entropy-chain-rule), with $(X_{t-N+1}, \ldots, X_{t-1})$ as its first variable and $X_t$ as its second, gives
>
> $${\mathbb{H}\mathopen{}\left(X_{t-N+1}, \ldots, X_t\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}}.
> \tag{35}$$
>
> Subtracting ${\mathbb{H}\mathopen{}\left(X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}}$ from both sides gives
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_{t-N+1}, \ldots, X_t\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_{t-N+1}, \ldots, X_{t-1}\right)\mathclose{}}.
> \tag{36}$$
>
> An [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) depends only on the [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf). The [stationary sequence](#def-stationary-sequence) with shift $s = t - N$ gives $(X_{t-N+1}, \ldots, X_t)$ the same joint probability mass function as $(X_1, \ldots, X_N)$, and $(X_{t-N+1}, \ldots, X_{t-1})$ the same one as $(X_1, \ldots, X_{N-1})$. So
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_1, \ldots, X_{t-1}\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_N\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_{N-1}\right)\mathclose{}}.
> \tag{37}$$

> **NOTE:**
>
> **Exercise 3 (An** $N$-gram model read backward) Let $X_1, X_2, \ldots$ be an $N$-gram model with $N \ge 2$, let $n \ge N$, and let $1 \le t \le n - N + 1$. Show that given all the later variables, $X_t$ depends only on the $N - 1$ variables just after it: for every choice of values $x_t, \ldots, x_n$ with $\mathbb{P}(X_{t+1} = x_{t+1}, \ldots, X_n = x_n) > 0$,
>
> $$\mathbb{P}(X_t = x_t \mid X_{t+1} = x_{t+1}, \ldots, X_n = x_n)
> = \mathbb{P}(X_t = x_t \mid X_{t+1} = x_{t+1}, \ldots, X_{t+N-1} = x_{t+N-1}).
> \tag{38}$$

> **NOTE:**
>
> *Solution 3*. To shorten the displays, write $p(x_a, \ldots, x_b)$ for $\mathbb{P}(X_a = x_a, \ldots, X_b = x_b)$, and $p(x_a \mid x_c, \ldots, x_d)$ for $\mathbb{P}(X_a = x_a \mid X_c = x_c, \ldots, X_d = x_d)$. Each value’s subscript says which variable takes it.
>
> First, for each $s$ with $t + N \le s \le n$, the condition on $X_t, \ldots, X_{s-1}$ can be cut to the $N - 1$ variables just before $X_s$: for values with $p(x_t, \ldots, x_{s-1}) > 0$,
>
> $$\begin{aligned}
> p(x_s \mid x_t, \ldots, x_{s-1})
> &= \sum_{x_1, \ldots, x_{t-1}} p(x_1, \ldots, x_{t-1} \mid x_t, \ldots, x_{s-1}) \, p(x_s \mid x_1, \ldots, x_{s-1}) \\
> &= \sum_{x_1, \ldots, x_{t-1}} p(x_1, \ldots, x_{t-1} \mid x_t, \ldots, x_{s-1}) \, p(x_s \mid x_{s-N+1}, \ldots, x_{s-1}) \\
> &= p(x_s \mid x_{s-N+1}, \ldots, x_{s-1}) \sum_{x_1, \ldots, x_{t-1}} p(x_1, \ldots, x_{t-1} \mid x_t, \ldots, x_{s-1}) \\
> &= p(x_s \mid x_{s-N+1}, \ldots, x_{s-1}).
> \end{aligned}
> \tag{39}$$
>
> The first line is the [law of total probability](https://morrison-lab.github.io/pds/probability-basics.html#thm-total-prob-conditional), given $X_t, \ldots, X_{s-1}$. The second line is the $N$-gram model, which applies because $s > N$. The third line takes the factor that does not depend on $x_1, \ldots, x_{t-1}$ out of the sum. The fourth line uses that a [conditional probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) sums to $1$. Because $s - N + 1 \ge t + 1$, the same holds with $t + 1$ in place of $t$.
>
> Write $R$ for the product of these factors:
>
> $$R = \prod_{s=t+N}^{n} p(x_s \mid x_{s-N+1}, \ldots, x_{s-1}). \tag{40}$$
>
> The product is empty, and $R$ is $1$, when $n = t + N - 1$. No factor involves $x_t$, because each starts at $x_{s-N+1}$ with $s - N + 1 \ge t + 1$. Applying the [multiplication rule](https://morrison-lab.github.io/pds/probability-basics.html#thm-law-conditional-prob) once for each $s$ from $t + N$ to $n$, and then the cut above to each factor, gives
>
> $$\begin{aligned}
> p(x_t, \ldots, x_n)
> &= p(x_t, \ldots, x_{t+N-1}) \prod_{s=t+N}^{n} p(x_s \mid x_t, \ldots, x_{s-1}) \\
> &= p(x_t, \ldots, x_{t+N-1}) \, R.
> \end{aligned}
> \tag{41}$$
>
> The same two steps, starting from $x_{t+1}$, give
>
> $$\begin{aligned}
> p(x_{t+1}, \ldots, x_n)
> &= p(x_{t+1}, \ldots, x_{t+N-1}) \prod_{s=t+N}^{n} p(x_s \mid x_{t+1}, \ldots, x_{s-1}) \\
> &= p(x_{t+1}, \ldots, x_{t+N-1}) \, R.
> \end{aligned}
> \tag{42}$$
>
> The left side of the second display is positive by assumption, so $R > 0$ and $p(x_{t+1}, \ldots, x_{t+N-1}) > 0$. By the definition of [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob),
>
> $$\begin{aligned}
> p(x_t \mid x_{t+1}, \ldots, x_n)
> &= \frac{p(x_t, \ldots, x_n)}{p(x_{t+1}, \ldots, x_n)} \\
> &= \frac{p(x_t, \ldots, x_{t+N-1}) \, R}{p(x_{t+1}, \ldots, x_{t+N-1}) \, R} \\
> &= \frac{p(x_t, \ldots, x_{t+N-1})}{p(x_{t+1}, \ldots, x_{t+N-1})} \\
> &= p(x_t \mid x_{t+1}, \ldots, x_{t+N-1}).
> \end{aligned}
> \tag{43}$$
>
> The second line substitutes the two displays above, the third cancels $R$, and the fourth is the definition of conditional probability again.

> **NOTE:**
>
> **Exercise 4 (Conditional entropy of an** $N$-gram model read backward) Let $X_1, X_2, \ldots$ be a [stationary sequence](#def-stationary-sequence) that is also an $N$-gram model with $N \ge 2$, let $n \ge N$, and let $1 \le t \le n - N + 1$. Use [Exercise 3](#exr-reversed-n-gram-model) to show that the backward [conditional entropy](entropy.llms.md#def-conditional-entropy) of $X_t$ is
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_n\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_N\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_{N-1}\right)\mathclose{}}.
> \tag{44}$$

> **NOTE:**
>
> *Solution 4*. To shorten the displays, write $p(x_a, \ldots, x_b)$ for $\mathbb{P}(X_a = x_a, \ldots, X_b = x_b)$. Each value’s subscript says which variable takes it.
>
> The reasoning of [Solution 2](#sol-forward-n-gram-conditional-entropy) carries over, with the later variables in place of the earlier ones and [Exercise 3](#exr-reversed-n-gram-model) in place of the $N$-gram model:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_n\right)\mathclose{}}
> &= \sum_{x_{t+1}, \ldots, x_n} p(x_{t+1}, \ldots, x_n) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1} = x_{t+1}, \ldots, X_n = x_n\right)\mathclose{}} \\
> &= \sum_{x_{t+1}, \ldots, x_n} p(x_{t+1}, \ldots, x_n) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1} = x_{t+1}, \ldots, X_{t+N-1} = x_{t+N-1}\right)\mathclose{}} \\
> &= \sum_{x_{t+1}, \ldots, x_{t+N-1}} p(x_{t+1}, \ldots, x_{t+N-1}) \, {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1} = x_{t+1}, \ldots, X_{t+N-1} = x_{t+N-1}\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_{t+N-1}\right)\mathclose{}}.
> \end{aligned}
> \tag{45}$$
>
> The first and fourth lines write the [conditional entropy as an average](entropy.llms.md#thm-conditional-entropy-average). The second line uses [Exercise 3](#exr-reversed-n-gram-model) and the [definition of](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) [entropy given one value](entropy.llms.md#def-entropy-given-value). The third line sums over $x_{t+N}, \ldots, x_n$ first, which gives the [marginal](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) $p(x_{t+1}, \ldots, x_{t+N-1})$.
>
> The [chain rule](entropy.llms.md#thm-entropy-chain-rule), with $(X_{t+1}, \ldots, X_{t+N-1})$ as its first variable, then gives
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_{t+N-1}\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_t, \ldots, X_{t+N-1}\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_{t+1}, \ldots, X_{t+N-1}\right)\mathclose{}}.
> \tag{46}$$
>
> The [stationary sequence](#def-stationary-sequence) with shift $s = t - 1$ gives $(X_t, \ldots, X_{t+N-1})$ the same [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) as $(X_1, \ldots, X_N)$, and with shift $s = t$ it gives $(X_{t+1}, \ldots, X_{t+N-1})$ the same one as $(X_1, \ldots, X_{N-1})$. So
>
> $${\mathbb{H}\mathopen{}\left(X_t \mid X_{t+1}, \ldots, X_n\right)\mathclose{}}
> = {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_N\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_{N-1}\right)\mathclose{}}.
> \tag{47}$$

> **NOTE:**
>
> **Exercise 5 (Which guessing game is harder?)** Use [Exercise 1](#exr-reversed-text-total-entropy), [Exercise 2](#exr-forward-n-gram-conditional-entropy) and [Exercise 4](#exr-backward-n-gram-conditional-entropy) to compare the information per character in a reversed text and in the text read forward, and use that comparison to explain the difference in difficulty described in [Remark 1](#rem-reversed-text-guessing).

> **NOTE:**
>
> *Solution 5*. [Exercise 2](#exr-forward-n-gram-conditional-entropy) and [Exercise 4](#exr-backward-n-gram-conditional-entropy) give each character away from the ends of the text the same [conditional entropy](entropy.llms.md#def-conditional-entropy) forward and backward, and [Exercise 1](#exr-reversed-text-total-entropy) gives the whole text the same sum of conditional entropies forward and backward. So the reversed text carries no more information per character than the text read forward. The two games tie only on average: in English, “q” is almost always followed by “u”, but “u” is rarely preceded by “q”, so a single guess can be easy one way and hard the other.
>
> People find the backward game harder because their guesses are worse, not because the text holds more information. A reader who guesses with a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $g$ in place of the true [conditional probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) $f$ spends ${\mathbb{H}\mathopen{}\left(f, g\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit) per character on average, which exceeds ${\mathbb{H}\mathopen{}\left(f\right)\mathclose{}}$ by ${{D_{\mathrm{KL}}}\mathopen{}\left(f \,\Vert\, g\right)\mathclose{}}$, by the [decomposition of cross-entropy](source-coding.llms.md#thm-cross-entropy-decomposition). Years of reading forward make $g$ close to $f$ for forward guessing, and no such practice makes it close backward.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 2.1.2 and 2.1.3](#ref-duchi2026information)): chain rules for [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [mutual information](mutual-information.llms.md#def-mutual-information), and the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, chap. 2](#ref-cover2006elements)): the chain rules and the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality).
> - MacKay ([2003, chap. 8](#ref-mackay2003information)): the chain rules, and the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality) as an exercise with a solution.

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
