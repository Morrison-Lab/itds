# Source coding

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 13:54:47 (PST)

A [binary code](#def-code) writes each value of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) in [bits](entropy.llms.md#def-bit). This page asks how few bits a [code](#def-code) can use [on average](https://morrison-lab.github.io/pds/expectation.html#def-expectation). The [source coding theorem](#thm-source-coding) shows that a code that can be read in only one way needs at least the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), and that some code comes within one bit of it. [Coding with the wrong distribution](#sec-wrong-code) counts the extra bits that a code costs when it was built for a different [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution).

## 1 Codes

> **NOTE:**
>
> **Definition 1 (Binary code)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv). A **binary code** for $X$ assigns each value $x$ a *codeword*, a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of ${\ell\mathopen{}\left(x\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> **Example 1 (A code for three drinks)**  
>
> A cafe sells tea, coffee, and cocoa. [Table 1](#tbl-code) gives a [binary code](#def-code) for the next order.
>
> | Drink | [Probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) | [Codeword](#def-code) | Length |
> |:---|---:|:---|---:|
> | tea | 0.7 | 0 | 1 |
> | coffee | 0.2 | 10 | 2 |
> | cocoa | 0.1 | 11 | 2 |
>
> Table 1: The three drinks and their [codewords](#def-code).

> **NOTE:**
>
> **Definition 2 (Uniquely decodable code)** A [binary code](#def-code) is **uniquely decodable** if every finite [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) of codewords, written one after another, can be split back into codewords in only one way.

> **NOTE:**
>
> **Example 2 (Reading three orders)**  
>
> The [code](#def-code) of [Example 1](#exm-code) is [uniquely decodable](#def-uniquely-decodable). A [codeword](#def-code) that starts with $0$ is $0$ itself, and one that starts with $1$ has two digits. So the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $10011$ can be split only as $10$, $0$, $11$: coffee, tea, cocoa.
>
> If the codewords of coffee and cocoa were $1$ and $11$, the string $11$ could mean two coffees or one cocoa.

> **NOTE:**
>
> **Definition 3 (Expected length)** The **expected length** of a [binary code](#def-code) for a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of its [codeword length](#def-code):
>
> $$L\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\ell\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}. \tag{1}$$

> **NOTE:**
>
> **Example 3 (The average length of an order)**  
>
> In [Example 1](#exm-code) the [codeword length](#def-code) is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.7$ and $2$ with probability $0.3$. The [expected length](#def-expected-length) is
>
> $$1 \cdot 0.7 + 2 \cdot 0.3 = 1.3 \text{ bits}. \tag{2}$$

> **NOTE:**
>
> **Theorem 1 (Expected length as a sum over values)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p(x) \stackrel{\text{def}}{=}\mathbb{P}(X=x)$. The [expected length](#def-expected-length) of a [binary code](#def-code) for $X$ is
>
> $$L= \sum_{x} p(x) \, {\ell\mathopen{}\left(x\right)\mathclose{}}. \tag{3}$$

> **NOTE:**
>
> *Proof*. The [codeword length](#def-code) ${\ell\mathopen{}\left(X\right)\mathclose{}}$ is a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) whose possible values are the [codeword lengths](#def-code) ${\ell\mathopen{}\left(x\right)\mathclose{}}$. By the [definition of expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation),
>
> $$L= \sum_{k} k \, \mathbb{P}({\ell\mathopen{}\left(X\right)\mathclose{}} = k). \tag{4}$$
>
> The [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) ${\ell\mathopen{}\left(X\right)\mathclose{}} = k$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the [disjoint](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive) [events](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $X = x$ over the values $x$ whose [codeword](#def-code) has length $k$. So its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over those values:
>
> $$\mathbb{P}({\ell\mathopen{}\left(X\right)\mathclose{}} = k) = \sum_{x : {\ell\mathopen{}\left(x\right)\mathclose{}} = k} p(x). \tag{5}$$
>
> With these probabilities, [Equation 4](#eq-thm-expected-length-sum-2) becomes
>
> $$L= \sum_{k} \sum_{x : {\ell\mathopen{}\left(x\right)\mathclose{}} = k} k \, p(x). \tag{6}$$
>
> On the inner sum $k = {\ell\mathopen{}\left(x\right)\mathclose{}}$. Every value $x$ lies in exactly one inner sum, so the double sum runs once over each value:
>
> $$L= \sum_{x} {\ell\mathopen{}\left(x\right)\mathclose{}} \, p(x). \tag{7}$$

> **NOTE:**
>
> **Example 4 (Expected length of a code for a three-valued variable)**  
>
> Let $X$ have [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p = (1/2, 1/4, 1/4)$, and let a [binary code](#def-code) for $X$ have [codeword lengths](#def-code) $\ell= (1, 2, 2)$. The code below computes the [expected length](#def-expected-length) from its definition, as the [expectation of](https://morrison-lab.github.io/pds/expectation.html#def-expectation) ${\ell\mathopen{}\left(X\right)\mathclose{}}$, and as the sum in [Theorem 1](#thm-expected-length-sum).
>
> Show code
>
> ``` downlit
> p <- c(1 / 2, 1 / 4, 1 / 4)
> len <- c(1, 2, 2)
> lengths_seen <- sort(unique(len))
> prob_of_length <- vapply(
>   lengths_seen,
>   function(k) sum(p[len == k]),
>   numeric(1)
> )
> from_definition <- sum(lengths_seen * prob_of_length)
> from_sum <- sum(p * len)
> c(from_definition = from_definition, from_sum = from_sum)
> #> from_definition        from_sum 
> #>             1.5             1.5
> ```
>
> Both give $L= 1.5$ [bits](entropy.llms.md#def-bit), as [Theorem 1](#thm-expected-length-sum) states.

> **NOTE:**
>
> *Remark 1* (Short codewords for common values). A code with a small [expected length](#def-expected-length) gives frequent values short codewords and rare values long ones, since each value’s ${\ell\mathopen{}\left(x\right)\mathclose{}}$ counts in $L$ weighted by its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).

## 2 The source coding theorem

> **NOTE:**
>
> **Theorem 2 (Source coding theorem)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes a finite number of values, at least two of them with nonzero [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ be its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).
>
> 1.  Every [uniquely decodable](#def-uniquely-decodable) [binary code](#def-code) for $X$ has an [expected length](#def-expected-length) no less than the entropy:
>
>     $$L\ge {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. \tag{8}$$
>
> 2.  Some uniquely decodable binary code for $X$ has an expected length less than $1$ above the entropy:
>
>     $$L< {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 1. \tag{9}$$
>
> 3.  Coding $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$ at a time, some uniquely decodable binary code spends, on average, fewer than ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 1/n$ [bits](entropy.llms.md#def-bit) per copy.

> **NOTE:**
>
> **Example 5 (The entropy and the average length for three drinks)**  
>
> The order of [Example 1](#exm-code) has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)
>
> $$-0.7 \log_2 0.7 - 0.2 \log_2 0.2 - 0.1 \log_2 0.1 \approx 1.157 \text{ bits}. \tag{10}$$
>
> By part 1 of [Theorem 2](#thm-source-coding), no [uniquely decodable code](#def-uniquely-decodable) has a smaller [expected length](#def-expected-length). The [code](#def-code) of [Example 1](#exm-code) has expected length $1.3$, which is less than the $1.157 + 1$ of part 2. Coding two [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) orders at a time can bring the average down to $1.17$ [bits](entropy.llms.md#def-bit) per order, with a [Huffman code](huffman-codes.llms.md#def-huffman-code) for the nine [pairs](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair) of drinks.

> **NOTE:**
>
> *Remark 2* (Where the theorem comes from). Shannon ([1948](#ref-shannon1948mathematical)) proved that no compression of the output of a source can beat its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Cover and Thomas ([2006, sec. 5.3](#ref-cover2006elements) to 5.5) prove each part of [Theorem 2](#thm-source-coding). For part 2, they give each value $x$ with $p(x) > 0$ the length ${\ell\mathopen{}\left(x\right)\mathclose{}} = \lceil -\log_2 p(x) \rceil$, its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) in [bits](entropy.llms.md#def-bit) rounded up. Kraft’s condition ([Cover and Thomas 2006, sec. 5.2](#ref-cover2006elements)) guarantees that there is a code with these lengths.

## 3 Coding with the wrong distribution

> **NOTE:**
>
> **Theorem 3 (A code built for the wrong distribution has an expected length near the cross-entropy)** Let $X$ take a finite number of values, with [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. Let $q$ be a probability mass function on the same values, possibly different from $p$, that is positive at every value where $p$ is positive. Suppose a [binary code](#def-code) gives each value $x$ with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p(x)$ the length ${\ell\mathopen{}\left(x\right)\mathclose{}} = \lceil -\log_2 q(x) \rceil$. Then its [expected length](#def-expected-length) $L$ under $p$ is at least the [cross-entropy](https://morrison-lab.github.io/pds/cross-entropy.html#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ of $q$ relative to $p$, and less than $1$ above it:
>
> $$L\in [{\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}, {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} + 1). \tag{11}$$
>
> The cross-entropy here uses base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) here runs over the values $x$ with $p(x) > 0$. Rounding a number up adds at least $0$ and less than $1$. So for each such $x$
>
> $${\ell\mathopen{}\left(x\right)\mathclose{}} \ge -\log_2 q(x) \quad \text{and} \quad {\ell\mathopen{}\left(x\right)\mathclose{}} < -\log_2 q(x) + 1. \tag{12}$$
>
> Take each of these [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) times $p(x)$, and add over $x$. The left sides add up to the [expected length](#thm-expected-length-sum) $L$. On the right sides, the terms with a [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) add up to the [cross-entropy](https://morrison-lab.github.io/pds/cross-entropy.html#def-cross-entropy):
>
> $$-\sum_{x} p(x) \log_2 q(x) = {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}. \tag{13}$$
>
> The term $1$ in the second inequality adds up to $1$, because the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p(x)$ do. So the two inequalities give
>
> $$L\ge {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \quad \text{and} \quad L< {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} + 1. \tag{14}$$

> **NOTE:**
>
> **Example 6 (A code for the wrong cafe)**  
>
> Another cafe sells the drinks of [Example 1](#exm-code) with the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) reversed: $0.1$ for tea, $0.2$ for coffee, and $0.7$ for cocoa. A [code](#def-code) built for that cafe gives them the lengths
>
> $$\begin{aligned}
> {\mathopen{}\left\lceil-\log_2 0.1\right\rceil\mathclose{}} &= 4, \\
> {\mathopen{}\left\lceil-\log_2 0.2\right\rceil\mathclose{}} &= 3, \\
> {\mathopen{}\left\lceil-\log_2 0.7\right\rceil\mathclose{}} &= 1.
> \end{aligned}
> \tag{15}$$
>
> In the first cafe the [expected length](#def-expected-length) of that code is
>
> $$0.7 \cdot 4 + 0.2 \cdot 3 + 0.1 \cdot 1 = 3.5 \text{ bits}. \tag{16}$$
>
> The [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) is about $2.841$ [bits](entropy.llms.md#def-bit), and $3.5$ is between it and $3.841$, as [Theorem 3](#thm-wrong-code) says.

> **NOTE:**
>
> **Theorem 4 (Cross-entropy is entropy plus divergence)** Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the values $x_1, \ldots, x_n$, with $q(x) > 0$ wherever $p(x) > 0$. Write ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$ for the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $p$, ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ for the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) of $q$ relative to $p$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ for the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from $p$, all with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm). Then
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. \tag{17}$$

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) here runs over the values $x$ with $p(x) > 0$. For every such $x$,
>
> $$-\log_2 q(x)
> = -\log_2 p(x) + \log_2 \frac{p(x)}{q(x)}.
> \tag{18}$$
>
> Multiply by $p(x)$ and add over $x$:
>
> $$-\sum_x p(x) \log_2 q(x)
> = -\sum_x p(x) \log_2 p(x) + \sum_x p(x) \log_2 \frac{p(x)}{q(x)}.
> \tag{19}$$
>
> From left to right, the three [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in [Equation 19](#eq-thm-cross-entropy-decomposition-3) are ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$, ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 7 (Cross-entropy, entropy and divergence for a uniform code)** Let $p = (1/2, 1/4, 1/4)$ be the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a three-valued [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable), and let $q = (1/3, 1/3, 1/3)$ assign $1/3$ to each of the three values. The chunk computes the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy), the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), and the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [bits](entropy.llms.md#def-bit).
>
> Show code
>
> ``` downlit
> p <- c(1 / 2, 1 / 4, 1 / 4)
> q <- rep(1 / 3, 3)
> cross_entropy <- -sum(p * log2(q))
> shannon_entropy <- -sum(p * log2(p))
> divergence <- sum(p * log2(p / q))
> c(
>   cross_entropy = cross_entropy,
>   shannon_entropy = shannon_entropy,
>   divergence = divergence
> )
> #>   cross_entropy shannon_entropy      divergence 
> #>       1.5849625       1.5000000       0.0849625
> ```
>
> The cross-entropy is ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = 1.585$ bits. The entropy is ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} = 1.5$ bits, and the divergence is ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0.085$ bits. They satisfy [Theorem 4](#thm-cross-entropy-decomposition): 1.5 + 0.085 = 1.585.
>
> In [Figure 1](#fig-cross-entropy-decomposition), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) assigned to the first value runs from 0.02 to 0.98. The rest is split equally between the other two values.
>
> Show code
>
> ``` downlit
> first_prob <- seq(0.02, 0.98, by = 0.005)
> mean_bits <- function(first) {
>   -p[1] * log2(first) - sum(p[2:3]) * log2((1 - first) / 2)
> }
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = first_prob,
>   y = mean_bits(first_prob),
>   type = "l",
>   lwd = 2.5,
>   col = "#0072B2",
>   ylim = c(0, 4),
>   bty = "l",
>   xlab = "Probability assigned to the first value",
>   ylab = "Bits per value"
> )
> abline(h = shannon_entropy, lty = 2, lwd = 2, col = "gray40")
> text(x = 0.02, y = shannon_entropy, labels = "entropy", adj = c(0, 1.6))
> points(x = 1 / 3, y = cross_entropy, pch = 19, cex = 1.3, col = "#D55E00")
> par(old_par)
> ```
>
> [![Line chart of cross-entropy in bits against the probability assigned to the first value, from 0.02 to 0.98. The curve is a valley. It touches a dashed horizontal line, the entropy of 1.5 bits, at one half. A dot at one third is a little above the line, at 1.585 bits.](source-coding_files/figure-html/cross-entropy-decomposition-figure-1.svg)](source-coding_files/figure-html/cross-entropy-decomposition-figure-1.svg "Figure 1: The cross-entropy for each choice of the first probability (solid), with a dot at the uniform choice.")
>
> Figure 1: The [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) for each choice of the first [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) (solid), with a dot at the uniform choice.
>
> The height of the curve above the dashed line is the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), which is $0$ only when the assigned [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) are the true ones.

> **NOTE:**
>
> *Remark 3* (Cross-entropy is the cost of the wrong code). [Theorem 4](#thm-cross-entropy-decomposition) splits the [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) into the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). By [Theorem 2](#thm-source-coding), no [uniquely decodable code](#def-uniquely-decodable) averages fewer than ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit). By [Theorem 3](#thm-wrong-code), a code built for $q$ costs about ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ bits per value more than the entropy. By the [divergence theorem](mutual-information.llms.md#thm-kl-divergence-nonnegative), the excess vanishes only when the code was built for $p$ ([Cover and Thomas 2006, sec. 2.6](#ref-cover2006elements); [Yeung 2008, sec. 2.5](#ref-yeung2008information)). Cover and Thomas ([2006, sec. 5.4](#ref-cover2006elements)) state [Theorem 3](#thm-wrong-code) in this form, with ${\mathbb{H}\mathopen{}\left(p\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in place of ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark 4* (Why models are fit by minimizing cross-entropy). Fitting a classifier by minimizing [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) chooses the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q$ the model assigns so that a code built for $q$ would spend as few [bits](entropy.llms.md#def-bit) as possible on the observed labels. By [Remark 3](#rem-cross-entropy-wrong-code), that pushes $q$ toward the probabilities the labels came from.
>
> For a single labeled example, let $e$ put all its mass on the observed label. Then ${\mathbb{H}\mathopen{}\left(e\right)\mathclose{}} = 0$ ([as for a coin that always lands heads](https://morrison-lab.github.io/pds/entropy.html#exm-entropy-coin)), so the example’s cross-entropy ${\mathbb{H}\mathopen{}\left(e, q\right)\mathclose{}}$ equals ${{D_{\mathrm{KL}}}\mathopen{}\left(e \,\Vert\, q\right)\mathclose{}}$: every [bit](entropy.llms.md#def-bit) it reports is a wasted one.

## 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Three codewords)** A [binary code](#def-code) gives three values the codewords $0$, $01$, and $10$.
>
> Is it [uniquely decodable](#def-uniquely-decodable)?

> **NOTE:**
>
> *Solution 1*. No, it is not [uniquely decodable](#def-uniquely-decodable). The [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $010$ splits into codewords in two ways: as $0$ then $10$, and as $01$ then $0$.

> **NOTE:**
>
> **Exercise 2 (Bits wasted by a code for another source)** Three [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) have [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(1/2, 1/4, 1/4)$. A [binary code](#def-code) built for the probabilities $(1/4, 1/4, 1/2)$ gives them codewords of lengths $(2, 2, 1)$.
>
> How many [bits](entropy.llms.md#def-bit) per value does this [code](#def-code) waste, compared with a code whose lengths are the [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of the true probabilities?

> **NOTE:**
>
> *Solution 2*. Under the true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) this [code](#def-code) has [expected length](#def-expected-length)
>
> $$\tfrac{1}{2} \cdot 2 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 1 = 1.75. \tag{20}$$
>
> The [surprisals](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of the true probabilities are $1$, $2$, and $2$ [bits](entropy.llms.md#def-bit), and a code with those lengths has expected length
>
> $$\tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 = 1.5. \tag{21}$$
>
> So the code wastes $0.25$ bits per value. [Theorem 4](#thm-cross-entropy-decomposition) says that the waste is a [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), from the true probabilities to the ones that fit the code:
>
> $$\tfrac{1}{2} \log_2 \frac{1/2}{1/4} + \tfrac{1}{4} \log_2 \frac{1/4}{1/4} + \tfrac{1}{4} \log_2 \frac{1/4}{1/2}
> = \tfrac{1}{2} + 0 - \tfrac{1}{4}
> = 0.25.
> \tag{22}$$

> **NOTE:**
>
> **Exercise 3 (A code built from the survivors of the Titanic)** R’s `Titanic` [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) count the people on board the *Titanic* by passenger class.
>
> Show code
>
> ``` downlit
> everyone <- apply(Titanic, "Class", sum)
> survivors <- apply(Titanic, c("Class", "Survived"), sum)[, "Yes"]
> rbind(everyone, survivors)
> #>           1st 2nd 3rd Crew
> #> everyone  325 285 706  885
> #> survivors 203 118 178  212
> ```
>
> A clerk builds a [binary code](#def-code) for the four passenger classes from the survivors alone. Each passenger class gets the length that [Theorem 3](#thm-wrong-code) uses, with $q$ as the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of the survivors in that passenger class. The clerk then uses the [code](#def-code) for the passenger class of every person on board.
>
> Between which two numbers of [bits](entropy.llms.md#def-bit) per person does [Theorem 3](#thm-wrong-code) put the [expected length](#def-expected-length) of this code?

> **NOTE:**
>
> *Solution 3*.
>
> Show code
>
> ``` downlit
> true_pmf <- everyone / sum(everyone)
> code_pmf <- survivors / sum(survivors)
> code_lengths <- ceiling(-log2(code_pmf))
> cross_entropy <- -sum(true_pmf * log2(code_pmf))
> mean_length <- sum(true_pmf * code_lengths)
> round(rbind(true_pmf, code_pmf, code_lengths), 3)
> #>                1st   2nd   3rd  Crew
> #> true_pmf     0.148 0.129 0.321 0.402
> #> code_pmf     0.286 0.166 0.250 0.298
> #> code_lengths 2.000 3.000 2.000 2.000
> ```
>
> The true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p$ are the [fractions](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of everyone on board, and $q$ holds the fractions of the survivors. The [cross-entropy](https://morrison-lab.github.io/pds/cross-entropy.html#def-cross-entropy) of $q$ relative to $p$ is
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\sum_{x} p(x) \log_2 q(x)
> \\ &\approx 1.945.
> \end{aligned}
> \tag{23}$$
>
> So [Theorem 3](#thm-wrong-code) puts the [expected length](#def-expected-length) at $1.945$ [bits](entropy.llms.md#def-bit) per person or more, and below $2.945$ bits.
>
> The [code](#def-code) gives second class 3 bits, and each other passenger class 2 bits. Its expected length is
>
> $$\begin{aligned}
> L
> &= \sum_{x} p(x) {\ell\mathopen{}\left(x\right)\mathclose{}}
> \\ &\approx 2.129,
> \end{aligned}
> \tag{24}$$
>
> which is between the two numbers.

## Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.4](#ref-duchi2026information)): the link from [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) to the length of a [code](source-coding.llms.md#def-code), for statisticians. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, chap. 5](#ref-cover2006elements)): how short a [code](source-coding.llms.md#def-code) can be.
> - MacKay ([2003, chap. 5](#ref-mackay2003information)): [codes](source-coding.llms.md#def-code) for single symbols.

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Shannon, C. E. 1948. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27 (3): 379–423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>.

Yeung, Raymond W. 2008. *Information Theory and Network Coding*. Springer. <https://doi.org/10.1007/978-0-387-79234-7>.

Back to top
