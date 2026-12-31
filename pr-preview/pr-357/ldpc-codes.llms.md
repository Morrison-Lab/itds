# Low-density parity-check codes

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 16:11:29 (PST)

A [linear code](error-correcting-codes.llms.md#def-linear-code) is described by a [parity-check matrix](error-correcting-codes.llms.md#def-linear-code). When it has few ones, each check involves only a few positions of the word.

## 1 Sparse parity checks

> **NOTE:**
>
> **Definition 1 (Regular low-density parity-check code)** Let $j, k \ge 1$ be [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers). A $(j, k)$-regular LDPC code (low-density parity-check code) consists of the words $y \in \mathbb{F}_{2}^n$ with $H y = 0$, where $H$ has $j$ ones in every column and $k$ ones in every row, and zeros elsewhere. The rows of $H$ need not be independent. When no row is a sum of other rows, $H$ is a [parity-check matrix](error-correcting-codes.llms.md#def-linear-code) of this [linear code](error-correcting-codes.llms.md#def-linear-code).

> **NOTE:**
>
> **Example 1 (A** $(2, 3)$-regular code of length 6)  
>
> Take four items, labeled $1, 2, 3, 4$, and the six pairs of them. Let $H$ have a row for each item and a column for each pair, with a 1 where the item lies in the pair. Every pair holds two items and every item lies in three pairs, so $H$ has two ones in each column and three in each row, and it gives a $(2, 3)$-regular [LDPC code](#def-ldpc-code) of length 6. The R chunk below builds $H$, checks the counts, and counts the words $y$ with $H y = 0$ modulo 2.
>
> Show code
>
> ``` downlit
> pairs <- t(combn(4, 2))
> H <- sapply(seq_len(nrow(pairs)), function(e) as.integer(1:4 %in% pairs[e, ]))
> H
> #>      [,1] [,2] [,3] [,4] [,5] [,6]
> #> [1,]    1    1    1    0    0    0
> #> [2,]    1    0    0    1    1    0
> #> [3,]    0    1    0    1    0    1
> #> [4,]    0    0    1    0    1    1
> colSums(H)
> #> [1] 2 2 2 2 2 2
> rowSums(H)
> #> [1] 3 3 3 3
> words <- as.matrix(expand.grid(rep(list(0:1), 6)))
> is_codeword <- apply(words, 1, function(y) all((H %*% y) %% 2 == 0))
> sum(is_codeword)
> #> [1] 8
> ```
>
> There are 8 codewords, so the [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) is $\log_2$ of that number, which is 3.

> **NOTE:**
>
> **Theorem 1 (The rate of a regular LDPC code)** Let $C$ be a $(j, k)$-regular [LDPC code](#def-ldpc-code) of length $n$. Then the [rate](channel-capacity.llms.md#def-code-rate) of $C$ is at least $1 - j / k$.

> **NOTE:**
>
> *Proof*. Let $H$ be as in the definition of $C$, with $m$ rows and $n$ columns. Count the ones of $H$ in two ways. Each of the $n$ columns holds $j$ ones, so $H$ has $n j$ ones. Each of the $m$ rows holds $k$ ones, so $H$ has $m k$ ones. So $n j = m k$, and $m = n j / k$.
>
> The codewords are the words $y$ with $H y = 0$, so their number is $2^{n - r}$, where $r$ is the [rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-rank) of $H$. The rank of $H$ is at most its number $m$ of rows, so $C$ has at least $2^{n - m}$ codewords. Its [rate](channel-capacity.llms.md#def-code-rate) is $(n - r) / n$, which is at least $(n - m) / n = 1 - j / k$.

> **NOTE:**
>
> **Example 2 (The rate of the length-6 code)**  
>
> For the $(2, 3)$-regular [LDPC code](#def-ldpc-code) of [Example 1](#exm-ldpc-code), [Theorem 1](#thm-ldpc-rate) gives a [rate](channel-capacity.llms.md#def-code-rate) of at least $1 - 2 / 3$. It has 8 codewords, so its rate is $\log_2(8) / 6$.
>
> Show code
>
> ``` downlit
> 1 - 2 / 3
> #> [1] 0.3333333
> log2(8) / 6
> #> [1] 0.5
> ```
>
> The rate is $1/2$, which is larger than $1/3$. The four rows of $H$ add to zero modulo 2, because every column has two ones, so $H$ has [rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-rank) 3, not 4.

> **NOTE:**
>
> *Remark 1* (Where LDPC codes come from). Gallager ([1962](#ref-gallager1962low)) introduced [low-density parity-check codes](#def-ldpc-code), and MacKay ([2003, chap. 47](#ref-mackay2003information)) covers them under the name [Gallager codes](#def-ldpc-code), including decoding by message-passing algorithms \[Section 47.2\].

## 2 Decoding

> **NOTE:**
>
> **Definition 2 (Tanner graph)** Let $H$ be a [parity-check matrix](error-correcting-codes.llms.md#def-linear-code) with $m$ rows and $n$ columns. The **Tanner graph** of $H$ has a *variable node* for each column of $H$ and a *check node* for each row of $H$, with an edge between variable node $i$ and check node $a$ exactly when $H_{a i} = 1$. Every edge joins a variable node to a check node.

> **NOTE:**
>
> **Example 3 (The Tanner graph of the length-6 code)** For the $H$ of [Example 1](#exm-ldpc-code), the variable nodes are the six pairs of items, and the check nodes are the four items. Each pair is joined to the two items it contains, so every variable node has two edges. Each item is joined to the three pairs that contain it, so every check node has three edges. The R chunk below lists the check nodes joined to each variable node.
>
> Show code
>
> ``` downlit
> apply(H, 2, function(column) which(column == 1))
> #>      [,1] [,2] [,3] [,4] [,5] [,6]
> #> [1,]    1    1    1    2    2    3
> #> [2,]    2    3    4    3    4    4
> ```
>
> [Figure 1](#fig-tanner-graph) draws those edges.
>
> Show code
>
> ``` downlit
> n_pairs <- ncol(H)
> n_items <- nrow(H)
> pair_x <- seq_len(n_pairs)
> item_x <- seq(1.5, n_pairs - 0.5, length.out = n_items)
> edges <- which(H == 1, arr.ind = TRUE)
> edge_colors <- c("#0072B2", "#B34700", "#007A5A", "#6A3D9A")
> old_par <- par(mar = c(1, 1, 1, 1))
> plot(
>   x = NULL,
>   xlim = c(0.2, n_pairs + 0.8),
>   ylim = c(-0.3, 1.3),
>   axes = FALSE,
>   ann = FALSE
> )
> segments(
>   x0 = item_x[edges[, "row"]],
>   y0 = 0,
>   x1 = pair_x[edges[, "col"]],
>   y1 = 1,
>   col = edge_colors[edges[, "row"]],
>   lwd = 2
> )
> points(x = pair_x, y = rep(1, n_pairs), pch = 21, bg = "white", cex = 5)
> points(x = item_x, y = rep(0, n_items), pch = 22, bg = "white", cex = 5)
> pair_names <- paste0(pairs[, 1], ",", pairs[, 2])
> text(x = pair_x, y = 1, labels = pair_names)
> text(x = item_x, y = 0, labels = seq_len(n_items))
> par(old_par)
> ```
>
> [![Graph with six circles in a top row, one for each pair of items, and four squares in a bottom row, one for each item. Each circle has two lines, to the squares of the two items in its pair. Each square has three lines.](ldpc-codes_files/figure-html/tanner-graph-figure-1.svg)](ldpc-codes_files/figure-html/tanner-graph-figure-1.svg "Figure 1: The Tanner graph of this example, with the variable nodes at the top and the check nodes at the bottom.")
>
> Figure 1: The [Tanner graph](#def-tanner-graph) of this example, with the variable nodes at the top and the check nodes at the bottom.

> **NOTE:**
>
> **Definition 3 (Bit-flipping decoder)** Let $H$ be a [parity-check matrix](error-correcting-codes.llms.md#def-linear-code), and let $y \in \mathbb{F}_{2}^n$ be a received word. A check node $a$ is *unsatisfied* when the $a$th entry of $H y$ is 1. The **bit-flipping decoder** repeats the following step:
>
> - Send each check node’s status to the variable nodes joined to it in the [Tanner graph](#def-tanner-graph).
> - Count, for each variable node, the unsatisfied check nodes joined to it.
> - Flip the entry of $y$ at a variable node with the largest count, taking the smallest index if several tie.
>
> It stops after a fixed number of iterations, or when no check node is unsatisfied.

> **NOTE:**
>
> **Example 4 (Correcting one flipped entry of the length-6 code)**  
>
> Send the all-zero word, which is a codeword of the [LDPC code](#def-ldpc-code) of [Example 1](#exm-ldpc-code), and suppose the channel flips the first entry. The R chunk below runs the [bit-flipping decoder](#def-bit-flipping-decoder) and prints the received word and the number of unsatisfied checks before each iteration.
>
> Show code
>
> ``` downlit
> y <- c(1, 0, 0, 0, 0, 0)
> for (step in 1:3) {
>   syndrome <- as.vector(H %*% y) %% 2
>   counts <- as.vector(t(H) %*% syndrome)
>   cat("y =", y, "| unsatisfied checks =", sum(syndrome), "\n")
>   if (all(syndrome == 0)) break
>   flip <- which.max(counts)
>   y[flip] <- 1 - y[flip]
> }
> #> y = 1 0 0 0 0 0 | unsatisfied checks = 2 
> #> y = 0 0 0 0 0 0 | unsatisfied checks = 0
> ```
>
> The flipped entry lies in two checks, and both are unsatisfied, so its count is 2, while every other entry has a count of at most 1. The decoder flips the first entry, which restores the sent word.

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (Counting codewords)** A $(3, 6)$-regular LDPC code has length $1000$.
>
> At least how many codewords does it have?

> **NOTE:**
>
> *Solution 1*. This [code](#def-ldpc-code) has at least $2^{500}$ codewords. By [Theorem 1](#thm-ldpc-rate) its [rate](channel-capacity.llms.md#def-code-rate) is at least $1 - 3/6 = 1/2$. A code with $2^k$ codewords of length $n$ has rate $k / n$, so here $k$ is at least $1000 / 2 = 500$.

> **NOTE:**
>
> **Exercise 2 (The first flip)** The sender sends a codeword of the [code](#def-ldpc-code) in [Example 1](#exm-ldpc-code), and the channel changes only the digit for the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) ${\mathopen{}\left\{1, 3\right\}\mathclose{}}$.
>
> Which digit does the [bit-flipping decoder](#def-bit-flipping-decoder) change first?

> **NOTE:**
>
> *Solution 2*. The decoder changes the digit for the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) ${\mathopen{}\left\{1, 3\right\}\mathclose{}}$, which corrects the error. The [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of $H$ are the items, and the changed digit takes part in the checks for items $1$ and $3$ only, so those two checks are unsatisfied and the other two are not.
>
> The digit for ${\mathopen{}\left\{1, 3\right\}\mathclose{}}$ is joined to both unsatisfied checks. Every other pair holds at most one of the items $1$ and $3$, so its digit is joined to at most one of them. The [bit-flipping decoder](#def-bit-flipping-decoder) changes the digit with the largest count.

## Further reading

> **NOTE:**
>
> - MacKay ([2003, chap. 47](#ref-mackay2003information)): [low-density parity-check codes](ldpc-codes.llms.md#def-ldpc-code) and their decoding.
> - Gallager ([1962](#ref-gallager1962low)): the paper that introduced [these codes](ldpc-codes.llms.md#def-ldpc-code).

## References

Gallager, Robert G. 1962. “Low-Density Parity-Check Codes.” *IEEE Transactions on Information Theory* 8 (1): 21–28. <https://doi.org/10.1109/TIT.1962.1057683>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
