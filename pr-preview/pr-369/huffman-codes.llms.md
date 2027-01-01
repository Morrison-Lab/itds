# Huffman codes

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:47:32 (PST)

[Source coding](source-coding.llms.md) shows that the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a source is the least average length of a [code](source-coding.llms.md#def-code) for it, up to one [bit](entropy.llms.md#def-bit). This page asks which codes a decoder can read one codeword at a time, and how long such a code must be.

## 1 Prefix codes

> **NOTE:**
>
> **Definition 1 (Prefix code)** A [binary code](source-coding.llms.md#def-code) for a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ is a **prefix code**, also called a **prefix-free code** or an **instantaneous code**, if no codeword is the beginning of another codeword. Writing $c(x)$ for the codeword of the value $x$, the condition is that, for every two different values $x$ and $x'$, the string $c(x')$ does not start with the string $c(x)$.

> **NOTE:**
>
> **Example 1 (Three codewords)**  
>
> The [code for three drinks](source-coding.llms.md#exm-code) has the [codewords](source-coding.llms.md#def-code) $0$, $10$, and $11$. It is a [prefix code](#def-prefix-code): the two longer codewords do not start with $0$, and neither of them is the beginning of the other. A decoder that has read $10$ knows at once that the drink is coffee.

> **NOTE:**
>
> **Theorem 1 (Kraft’s inequality)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes a finite number of values, and let a [prefix code](#def-prefix-code) for $X$ have [codeword length](source-coding.llms.md#def-code)s ${\ell\mathopen{}\left(x\right)\mathclose{}}$. Then the numbers $2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}}$ add up to at most $1$:
>
> $${s_{x}} 2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}} \le 1. \tag{1}$$

> **NOTE:**
>
> *Proof*. Let $m$ be the largest [codeword length](source-coding.llms.md#def-code). It is finite because $X$ takes a finite number of values.
>
> For each value $x$, the strings of $m$ [bits](entropy.llms.md#def-bit) that start with the codeword $c(x)$ are those that choose the remaining $m - {\ell\mathopen{}\left(x\right)\mathclose{}}$ bits freely. So there are $2^{m - {\ell\mathopen{}\left(x\right)\mathclose{}}}$ of them.
>
> No string of $m$ bits starts with two different codewords. If it started with $c(x)$ and with $c(x')$, where ${\ell\mathopen{}\left(x\right)\mathclose{}} \le {\ell\mathopen{}\left(x'\right)\mathclose{}}$, then $c(x)$ would be the first ${\ell\mathopen{}\left(x\right)\mathclose{}}$ bits of $c(x')$, which the [prefix code](#def-prefix-code) forbids. So the strings that start with different codewords form groups with no string in two groups.
>
> There are $2^m$ strings of $m$ bits in all, so the groups together hold at most that many:
>
> $${s_{x}} 2^{m - {\ell\mathopen{}\left(x\right)\mathclose{}}} \le 2^m. \tag{2}$$
>
> Dividing both sides by $2^m$ gives the claim.

> **NOTE:**
>
> **Example 2 (No room for a fourth drink)**  
>
> The [codewords](source-coding.llms.md#def-code) of [Example 1](#exm-prefix-code-drinks) have lengths $1$, $2$, and $2$:
>
> $$\frac{1}{2} + \frac{1}{4} + \frac{1}{4} = 1. \tag{3}$$
>
> The sum is already the largest that [Theorem 1](#thm-kraft-inequality) allows. A codeword for a fourth drink would push it over $1$. So a [prefix code](#def-prefix-code) for four drinks needs a longer codeword for at least one of the first three.

> **NOTE:**
>
> **Theorem 2 (Prefix codes exist for lengths that satisfy Kraft’s inequality)** Let $\ell_i$, for $i = 1, 2, \ldots, n$, be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) in nondecreasing order for which the formula in [Kraft’s inequality](#thm-kraft-inequality) holds:
>
> $$\sum_{i=1}^{n} 2^{-\ell_i} \le 1. \tag{4}$$
>
> Then some [prefix code](#def-prefix-code) on $n$ values has these numbers as its [codeword lengths](source-coding.llms.md#def-code).

> **NOTE:**
>
> *Proof*. For each $i$, let
>
> $$a_i = {s_{j < i}} 2^{-\ell_j}, \tag{5}$$
>
> so that $a_1 = 0$. Let $N_i = 2^{\ell_i} a_i$. Let the [codeword](source-coding.llms.md#def-code) $c_i$ be the $\ell_i$ [bits](entropy.llms.md#def-bit) that spell $N_i$ as a base-2 number, with zeros added at the front to reach $\ell_i$ digits.
>
> This choice needs $N_i$ to be an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) that is at least $0$ and at most $2^{\ell_i} - 1$. It is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of positive terms,
>
> $$N_i = {s_{j < i}} 2^{\ell_i - \ell_j}, \tag{6}$$
>
> and each term is an integer because $\ell_j \le \ell_i$. The sum has no terms when $i = 1$, which makes $N_1 = 0$. By the assumption,
>
> $$a_i + 2^{-\ell_i} = {s_{j \le i}} 2^{-\ell_j} \le 1. \tag{7}$$
>
> Both sides times $2^{\ell_i}$, minus $1$, give
>
> $$N_i \le 2^{\ell_i} - 1. \tag{8}$$
>
> Suppose that $c_i$ were the beginning of $c_k$ for some $i < k$. The first $\ell_i$ digits of $c_k$ are the base-2 digits of the integer part of $N_k / 2^{\ell_k - \ell_i} = 2^{\ell_i} a_k$. Because $c_i$ is these digits, this integer part is $N_i$.
>
> But $a_k$ is the sum of $a_i$ and the terms from $j = i$ to $j = k - 1$. The term at $j = i$ is $2^{-\ell_i}$, so
>
> $$a_k \ge a_i + 2^{-\ell_i}. \tag{9}$$
>
> Both sides times $2^{\ell_i}$ give
>
> $$2^{\ell_i} a_k \ge N_i + 1. \tag{10}$$
>
> So the integer part of $2^{\ell_i} a_k$ is at least $N_i + 1$, not $N_i$. This [contradiction](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-contradiction) shows that no $c_i$ with $i < k$ begins $c_k$.
>
> Nor can $c_k$ be the beginning of $c_i$ with $i < k$. If it were, $c_k$ would be no longer than $c_i$. The lengths are in nondecreasing order, so the two codewords would have the same length and be equal, which the first case excludes.

> **NOTE:**
>
> **Example 3 (A prefix code and a code that is not)**  
>
> Take four values with the [codeword length](source-coding.llms.md#def-code)s $(1, 2, 3, 3)$. The code $0, 10, 110, 111$ is a [prefix code](#def-prefix-code). The code $0, 01, 011, 111$ has the same lengths, but the codeword $01$ starts with the codeword $0$, so it is not a prefix code. The code below tests the definition on every pair of codewords, and adds up $2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}}$ for each code, as in [Theorem 1](#thm-kraft-inequality).
>
> Show code
>
> ``` downlit
> is_prefix_code <- function(codewords) {
>   index <- seq_along(codewords)
>   pairs <- expand.grid(shorter = index, longer = index)
>   distinct_pairs <- pairs[pairs$shorter != pairs$longer, ]
>   shorter_words <- codewords[distinct_pairs$shorter]
>   longer_words <- codewords[distinct_pairs$longer]
>   begins <- startsWith(longer_words, shorter_words)
>   !any(begins)
> }
> kraft_sum <- function(codewords) {
>   lengths <- nchar(codewords)
>   sum(2^(-lengths))
> }
> prefix_code <- c("0", "10", "110", "111")
> other_code <- c("0", "01", "011", "111")
> codes <- list(prefix_code, other_code)
> data.frame(
>   code = c("0, 10, 110, 111", "0, 01, 011, 111"),
>   is_prefix_code = vapply(codes, is_prefix_code, logical(1)),
>   kraft_sum = vapply(codes, kraft_sum, numeric(1))
> )
> ```
>
> Both codes have ${s_{x}} 2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}} = 1$, the largest value [Theorem 1](#thm-kraft-inequality) allows. The sum depends on the lengths alone, so it is the same for the second code, which is not a prefix code. [Theorem 2](#thm-kraft-converse) gives a prefix code with these lengths, and the first code is one.

> **NOTE:**
>
> *Remark 1* (Where Kraft’s inequality comes from). Cover and Thomas ([2006, sec. 5.2](#ref-cover2006elements)) prove [Theorem 1](#thm-kraft-inequality) and [Theorem 2](#thm-kraft-converse). They show in section 5.5 that the lengths of every [uniquely decodable code](source-coding.llms.md#def-uniquely-decodable) have the same sum at most $1$, so restricting to [prefix codes](#def-prefix-code) costs nothing in [expected length](source-coding.llms.md#def-expected-length). MacKay ([2003, sec. 5.2](#ref-mackay2003information)) states the result for prefix codes as well.

## 2 The Huffman algorithm

> **NOTE:**
>
> **Definition 2 (Huffman code)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes $n \ge 2$ values, with [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$. A **Huffman code** for $X$ is a [binary code](source-coding.llms.md#def-code) built as follows:
>
> 1.  Start with $n$ nodes, one for each value $x$, each carrying the number $p(x)$.
> 2.  Repeat $n - 1$ times: take two nodes that carry the smallest numbers, make them the two children of a new node that carries the sum of theirs, and label the edge to one child $0$ and the edge to the other child $1$.
> 3.  Give each value $x$ the codeword made of the labels on the path from the last node down to the node for $x$.
>
> Ties between nodes that carry equal numbers may be broken in any way, so $X$ can have several Huffman codes.

> **NOTE:**
>
> **Example 4 (Two merges for three drinks)**  
>
> Tea, coffee, and cocoa have [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.7$, $0.2$, and $0.1$. The construction of a [Huffman code](#def-huffman-code) takes two steps:
>
> 1.  Coffee and cocoa carry the smallest numbers. Their new parent carries $0.2 + 0.1 = 0.3$.
> 2.  The parent and tea are the two nodes left. The last node carries $0.3 + 0.7 = 1$.
>
> Label the edges to tea and to coffee $0$, and the edges to the parent and to cocoa $1$. The [codewords](source-coding.llms.md#def-code) are $0$ for tea, $10$ for coffee, and $11$ for cocoa, as in the [code for three drinks](source-coding.llms.md#exm-code).

> **NOTE:**
>
> **Theorem 3 (Huffman codes are prefix codes)** Every [Huffman code](#def-huffman-code) is a [prefix code](#def-prefix-code).

> **NOTE:**
>
> *Proof*. The construction in [Definition 2](#def-huffman-code) builds a tree whose nodes for the values $x$ are leaves: each of them is made first, and only the new nodes get children. The codeword $c(x)$ is the list of edge labels on the path from the last node to the leaf for $x$.
>
> Suppose that $c(x)$ were the beginning of $c(x')$ for two different values $x$ and $x'$. Both paths start at the last node, and the same labels lead to the same child at every step, so the path to $x$ would be the first part of the path to $x'$. Then the leaf for $x$ would lie on the way to the leaf for $x'$, and the leaf for $x$ would have a child. No leaf has a child, so no codeword is the beginning of another.

> **NOTE:**
>
> **Example 5 (A Huffman code for a five-valued variable)** Let $X$ have five values with [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p = (0.4, 0.2, 0.2, 0.1, 0.1)$. The code below carries out the construction of [Definition 2](#def-huffman-code), breaking ties in favor of the node listed first. It then computes the [expected length](source-coding.llms.md#def-expected-length) $L$ of the code, the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), and the sum ${s_{x}} 2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}}$ of [Theorem 1](#thm-kraft-inequality).
>
> Show code
>
> ``` downlit
> huffman_code <- function(p) {
>   codewords <- rep("", length(p))
>   weights <- p
>   members <- as.list(seq_along(p))
>   while (length(weights) > 1) {
>     ord <- order(weights)
>     first <- ord[1]
>     second <- ord[2]
>     low <- members[[first]]
>     high <- members[[second]]
>     codewords[low] <- paste0("0", codewords[low])
>     codewords[high] <- paste0("1", codewords[high])
>     merged_weight <- weights[first] + weights[second]
>     merged_members <- c(low, high)
>     two_smallest <- 1:2
>     rest <- ord[-two_smallest]
>     weights <- c(weights[rest], merged_weight)
>     members <- c(members[rest], list(merged_members))
>   }
>   codewords
> }
> p <- c(0.4, 0.2, 0.2, 0.1, 0.1)
> codewords <- huffman_code(p)
> len <- nchar(codewords)
> surprisal <- -log2(p)
> expected_length <- sum(p * len)
> entropy <- sum(p * surprisal)
> kraft_sum <- sum(2^(-len))
> data.frame(p = p, codeword = codewords, length = len)
> ```
>
> Show code
>
> ``` downlit
> c(expected_length = expected_length, entropy = entropy, kraft_sum = kraft_sum)
> #> expected_length         entropy       kraft_sum 
> #>        2.200000        2.121928        1.000000
> ```
>
> The code has expected length $L= 2.2$ [bits](entropy.llms.md#def-bit) and the source has entropy ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 2.122$ bits, so $L- {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 0.078$ bits. The sum ${s_{x}} 2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}} = 1$ is the largest value [Theorem 1](#thm-kraft-inequality) allows, and no codeword is the beginning of another, as [Theorem 3](#thm-huffman-prefix-code) says.
>
> [Figure 1](#fig-huffman-code) draws the code as a tree. The digits on the way down from the top to a value spell its codeword.
>
> Show code
>
> ``` downlit
> ends <- unlist(lapply(codewords, function(w) substring(w, 1, 0:nchar(w))))
> nodes <- unique(ends)
> sorted_leaves <- sort(codewords)
> node_x <- vapply(
>   X = nodes,
>   FUN = function(node) mean(which(startsWith(sorted_leaves, node))),
>   FUN.VALUE = numeric(1),
>   USE.NAMES = FALSE
> )
> node_y <- -nchar(nodes)
> children <- nodes[nchar(nodes) > 0]
> parents <- substring(children, 1, nchar(children) - 1)
> child_x <- node_x[match(children, nodes)]
> parent_x <- node_x[match(parents, nodes)]
> last_digit <- substring(children, nchar(children))
> child_y <- -nchar(children)
> middle_x <- (child_x + parent_x) / 2
> leaf_x <- node_x[match(codewords, nodes)]
> leaf_y <- -nchar(codewords)
> old_par <- par(mar = c(1, 1, 1, 1))
> plot(
>   x = node_x,
>   y = node_y,
>   type = "n",
>   axes = FALSE,
>   ann = FALSE,
>   xlim = c(0.6, length(codewords) + 0.4),
>   ylim = c(min(node_y) - 0.6, 0.2)
> )
> segments(
>   x0 = parent_x,
>   y0 = child_y + 1,
>   x1 = child_x,
>   y1 = child_y,
>   col = "gray50",
>   lwd = 2
> )
> points(x = node_x, y = node_y, pch = 19, cex = 1.4, col = "#0072B2")
> label_side <- ifelse(last_digit == "0", yes = -0.12, no = 0.12)
> text(
>   x = middle_x + label_side,
>   y = child_y + 0.62,
>   labels = last_digit,
>   col = "#B34700",
>   font = 2
> )
> text(x = leaf_x, y = leaf_y - 0.22, labels = codewords, font = 2)
> text(x = leaf_x, y = leaf_y - 0.45, labels = paste("p =", p))
> par(old_par)
> ```
>
> [![Binary tree with five leaves, one for each value of X. Each branch to the left is labeled 0 and each branch to the right is labeled 1. Each leaf shows the probability of its value, and the path of digits from the top to the leaf is its codeword.](huffman-codes_files/figure-html/huffman-code-figure-1.svg)](huffman-codes_files/figure-html/huffman-code-figure-1.svg "Figure 1: The Huffman code of this example as a tree, with each codeword above the probability p of its value.")
>
> Figure 1: The [Huffman code](#def-huffman-code) of this example as a tree, with each codeword above the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p$ of its value.

## 3 Optimality

> **NOTE:**
>
> **Theorem 4 (Huffman codes are optimal)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes $n \ge 2$ values, each with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} > 0$. Then a [Huffman code](#def-huffman-code) for $X$ has the least [expected length](source-coding.llms.md#def-expected-length) $L$ among all [prefix codes](#def-prefix-code) for $X$.

> **NOTE:**
>
> *Proof*. We use [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $n$. For $n = 2$, every [prefix code](#def-prefix-code) gives each value a codeword of at least one [bit](entropy.llms.md#def-bit), and the [Huffman code](#def-huffman-code) gives them the codewords $0$ and $1$, so no prefix code is shorter.
>
> Let $n > 2$, and suppose the claim holds for $n - 1$ values. Let $x$ and $y$ be two values with the smallest [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), the pair that the first step of the construction merges.
>
> First, some prefix code with the least [expected length](source-coding.llms.md#def-expected-length) has $x$ and $y$ as siblings, meaning that their codewords have the same length $m$ and differ only in the last bit. Start from any prefix code with the least expected length, and change it as follows.
>
> - If ${\mathbb{p}\mathopen{}\left(u\right)\mathclose{}} > {\mathbb{p}\mathopen{}\left(v\right)\mathclose{}}$, then ${\ell\mathopen{}\left(u\right)\mathclose{}} \le {\ell\mathopen{}\left(v\right)\mathclose{}}$. Otherwise, exchanging the codewords of $u$ and $v$ changes $L$ by $({\mathbb{p}\mathopen{}\left(u\right)\mathclose{}} - {\mathbb{p}\mathopen{}\left(v\right)\mathclose{}})({\ell\mathopen{}\left(v\right)\mathclose{}} - {\ell\mathopen{}\left(u\right)\mathclose{}}) < 0$.
> - A longest codeword $c$ has a sibling. Otherwise, deleting the last bit of $c$ leaves a string that neither begins another codeword nor is begun by one, which gives a prefix code with a smaller $L$.
>
> Let $u$ be a value with a longest codeword, and let $v$ be the value of its sibling. Both codewords have length $m$, the largest [codeword length](source-coding.llms.md#def-code). By the first bullet, exchanging the codeword of $x$ with that of $u$ does not increase $L$, because ${\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} \le {\mathbb{p}\mathopen{}\left(u\right)\mathclose{}}$ and ${\ell\mathopen{}\left(u\right)\mathclose{}} = m$ is the largest length. The same holds for exchanging $y$ with $v$. If $x$ or $y$ is already one of $u$ and $v$, leave it where it is, and exchange the other with the remaining one of the pair. If $x = v$ and $y \ne u$, for example, exchange $y$ with $u$. Ties among the smallest probabilities do not matter, because every value other than $x$ and $y$ has probability at least ${\mathbb{p}\mathopen{}\left(y\right)\mathclose{}}$, and the exchanges need no other property of $x$ and $y$. These exchanges give a prefix code with the least expected length in which $x$ and $y$ are siblings.
>
> Next, let $X'$ be the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) that merges $x$ and $y$ into one value $z$ with $\mathbb{p}'\mathopen{}\left(z\right)\mathclose{} = {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} + {\mathbb{p}\mathopen{}\left(y\right)\mathclose{}}$ and keeps every other value and probability. Any prefix code for $X$ in which $x$ and $y$ are siblings turns into a prefix code for $X'$ by deleting the last bit of their common codeword to make the codeword of $z$. The two codes differ only in the lengths of $x$, $y$ and $z$, so their expected lengths satisfy
>
> $$L= L' + {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} + {\mathbb{p}\mathopen{}\left(y\right)\mathclose{}}. \tag{11}$$
>
> The Huffman code for $X$ is built from a Huffman code for $X'$ by replacing the codeword of $z$ with two codewords, one that ends in $0$ and one that ends in $1$. By the induction hypothesis, a Huffman code for $X'$ has the least expected length $L'$ among prefix codes for $X'$. So no prefix code for $X$ in which $x$ and $y$ are siblings has an expected length below that of the Huffman code for $X$. By the first part, some prefix code with the least expected length has $x$ and $y$ as siblings, so the Huffman code has the least expected length among all prefix codes.

> **NOTE:**
>
> **Example 6 (Three prefix codes for one source)**  
>
> Take the source of [Example 5](#exm-huffman-code), with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(0.4, 0.2, 0.2, 0.1, 0.1)$. Its [Huffman code](#def-huffman-code) has the [codeword length](source-coding.llms.md#def-code)s $(2, 2, 2, 3, 3)$. A fixed-length code gives every value three [bit](entropy.llms.md#def-bit)s. Giving each value $x$ the length ${\mathopen{}\left\lceil-\log_2 {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\rceil\mathclose{}}$ is a third choice of lengths. All three choices satisfy the sum in [Theorem 1](#thm-kraft-inequality), so [Theorem 2](#thm-kraft-converse) gives a [prefix code](#def-prefix-code) for each. The code below computes their [expected length](source-coding.llms.md#def-expected-length)s.
>
> Show code
>
> ``` downlit
> p <- c(0.4, 0.2, 0.2, 0.1, 0.1)
> huffman_lengths <- c(2, 2, 2, 3, 3)
> fixed_lengths <- rep(3, length(p))
> shannon_lengths <- ceiling(-log2(p))
> length_sets <- list(huffman_lengths, fixed_lengths, shannon_lengths)
> data.frame(
>   code = c("Huffman", "fixed length", "Shannon lengths"),
>   kraft_sum = vapply(length_sets, function(l) sum(2^(-l)), numeric(1)),
>   expected_length = vapply(length_sets, function(l) sum(p * l), numeric(1))
> )
> ```
>
> The Huffman code has the least expected length of the three, as [Theorem 4](#thm-huffman-optimal) says it must have among all prefix codes.

> **NOTE:**
>
> **Theorem 5 (A Huffman code is within one bit of the entropy)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes $n \ge 2$ values, each with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} > 0$. Then a [Huffman code](#def-huffman-code) for $X$ has [expected length](source-coding.llms.md#def-expected-length) $L$ with
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le L< {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 1, \tag{12}$$
>
> where ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).

> **NOTE:**
>
> *Proof*. Every [prefix code](#def-prefix-code) is [uniquely decodable](source-coding.llms.md#def-uniquely-decodable), so the [source coding theorem](source-coding.llms.md#thm-source-coding) gives $L\ge {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$.
>
> For the other half of the claim, give each value $x$ the length ${\ell\mathopen{}\left(x\right)\mathclose{}} = {\mathopen{}\left\lceil-\log_2 {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}\right\rceil\mathclose{}}$. Then $2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}} \le {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}}$, so adding $2^{-{\ell\mathopen{}\left(x\right)\mathclose{}}}$ for every value gives at most the sum of their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), which is $1$. By [Theorem 2](#thm-kraft-converse), some prefix code has these lengths. Its [expected length](source-coding.llms.md#def-expected-length) is below ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 1$, because ${\ell\mathopen{}\left(x\right)\mathclose{}} < -\log_2 {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}} + 1$ for each value.
>
> By [Theorem 4](#thm-huffman-optimal), a [Huffman code](#def-huffman-code) has an expected length no larger than this prefix code, so $L< {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 1$.

> **NOTE:**
>
> **Example 7 (The bound for the Huffman code of the earlier example)**  
>
> The [Huffman code](#def-huffman-code) of [Example 5](#exm-huffman-code) has the [codeword length](source-coding.llms.md#def-code)s $(2, 2, 2, 3, 3)$ for the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(0.4, 0.2, 0.2, 0.1, 0.1)$. The chunk computes its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [expected length](source-coding.llms.md#def-expected-length).
>
> Show code
>
> ``` downlit
> p <- c(0.4, 0.2, 0.2, 0.1, 0.1)
> huffman_lengths <- c(2, 2, 2, 3, 3)
> entropy <- -sum(p * log2(p))
> expected_length <- sum(p * huffman_lengths)
> data.frame(entropy, expected_length, upper_bound = entropy + 1)
> ```
>
> The expected length is $2.2$ [bit](entropy.llms.md#def-bit)s. It lies between the entropy, $2.122$ bits, and the entropy plus one bit, $3.122$ bits, as [Theorem 5](#thm-huffman-entropy-bound) says.

## 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Four codeword lengths)** Does any [prefix code](#def-prefix-code) on four values have [codeword lengths](source-coding.llms.md#def-code) $1$, $2$, $2$, and $3$?

> **NOTE:**
>
> *Solution 1*. No [prefix code](#def-prefix-code) has these lengths. By [Theorem 1](#thm-kraft-inequality) the sum below would have to be at most $1$, and it is not:
>
> $$\tfrac{1}{2} + \tfrac{1}{4} + \tfrac{1}{4} + \tfrac{1}{8} = \tfrac{9}{8} > 1. \tag{13}$$

> **NOTE:**
>
> **Exercise 2 (A four-valued source)** Four [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) have [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$, $0.25$, $0.15$, and $0.1$.
>
> What is the [expected length](source-coding.llms.md#def-expected-length) of a [Huffman code](#def-huffman-code) for them?

> **NOTE:**
>
> *Solution 2*. As [Definition 2](#def-huffman-code) says, merge the two smallest numbers at each step:
>
> 1.  $0.15$ and $0.1$ merge into $0.25$.
> 2.  $0.25$ and the new $0.25$ merge into $0.5$.
> 3.  $0.5$ and the new $0.5$ merge into $1$.
>
> The value with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ joins in the last step only, so its codeword has one digit. The value with probability $0.25$ joins in the last two steps, so its codeword has two digits, and the other two values join in all three. One [Huffman code](#def-huffman-code) is $0$, $10$, $110$, $111$. Its [expected length](source-coding.llms.md#def-expected-length) in [bits](entropy.llms.md#def-bit) is
>
> $$0.5 \cdot 1 + 0.25 \cdot 2 + 0.15 \cdot 3 + 0.1 \cdot 3 = 1.75. \tag{14}$$
>
> The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is about $1.743$ bits, so the [code](source-coding.llms.md#def-code) is within one bit of it, as [Theorem 5](#thm-huffman-entropy-bound) promises.

> **NOTE:**
>
> **Exercise 3 (Coding two values at a time)** A coin lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, and its flips are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> How many [bits](entropy.llms.md#def-bit) per flip does a [Huffman code](#def-huffman-code) for [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of flips use?

> **NOTE:**
>
> *Solution 3*. The four [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) have [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)
>
> - heads, heads: $0.9 \cdot 0.9 = 0.81$
> - heads, tails: $0.9 \cdot 0.1 = 0.09$
> - tails, heads: $0.1 \cdot 0.9 = 0.09$
> - tails, tails: $0.1 \cdot 0.1 = 0.01$
>
> The [Huffman code](#def-huffman-code) merges the pair of tails with one of the $0.09$ pairs, then the result with the other, and then with the pair of heads. The codewords have lengths $1$, $2$, $3$, and $3$, so the [expected length](source-coding.llms.md#def-expected-length) is
>
> $$0.81 \cdot 1 + 0.09 \cdot 2 + 0.09 \cdot 3 + 0.01 \cdot 3 = 1.29 \tag{15}$$
>
> [bits](entropy.llms.md#def-bit) per pair, which is $0.645$ bits per flip.
>
> A Huffman code for one flip at a time needs a whole bit for each, because no codeword is shorter than one digit. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is about $0.469$ bits per flip, so coding in pairs cuts the waste from $0.531$ to $0.176$ bits per flip.

## Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.4.2](#ref-duchi2026information)): [Kraft’s inequality](huffman-codes.llms.md#thm-kraft-inequality) and [its converse](huffman-codes.llms.md#thm-kraft-converse). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, chap. 5](#ref-cover2006elements)): [prefix codes](huffman-codes.llms.md#def-prefix-code), [Kraft’s inequality](huffman-codes.llms.md#thm-kraft-inequality), and [Huffman codes](huffman-codes.llms.md#def-huffman-code).
> - MacKay ([2003, chap. 5](#ref-mackay2003information)): [prefix codes](huffman-codes.llms.md#def-prefix-code) and [Huffman codes](huffman-codes.llms.md#def-huffman-code), with their weaknesses.

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
