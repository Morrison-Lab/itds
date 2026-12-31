# Reed–Solomon codes and list decoding

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 01:39:20 (PST)

A [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code) recovers the message when fewer than $d / 2$ symbols are corrupted, where $d$ is its [minimum distance](error-correcting-codes.llms.md#def-hamming-distance). Past that point a received word can be near several codewords, and a decoder can return all of them as a list.

## 1 List decoding

> **NOTE:**
>
> **Definition 1 (List-decodable code)** Let $C$ be a [block code](error-correcting-codes.llms.md#def-block-code) of length $n$ over the alphabet $\Sigma$, and let $e \ge 0$ and $L \ge 1$ be [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers). Then $C$ is $(e, L)$-list-decodable if every received word $r \in \Sigma^n$ has at most $L$ codewords $c$ with ${\Delta\mathopen{}\left(c, r\right)\mathclose{}} \le e$. To **list decode** a received word $r$ is to find all of those codewords.

> **NOTE:**
>
> **Example 1 (A received word with two codewords nearby)** Take the [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code) with $q = n = 5$ and $k = 2$ from [the small example](error-correcting-codes.llms.md#exm-reed-solomon), whose codewords are the values of the 25 lines $m_0 + m_1 t$ at the points $0, 1, 2, 3, 4$. Its [minimum distance](error-correcting-codes.llms.md#def-hamming-distance) is $4$, so every received word has at most one codeword within distance $1$. Within distance $2$ it can have more. The R chunk below lists the lines within distance $2$ of the received word $r = (1, 3, 1, 0, 4)$.
>
> Show code
>
> ``` downlit
> points <- 0:4
> lines <- expand.grid(m0 = 0:4, m1 = 0:4)
> codeword <- function(m0, m1) (m0 + m1 * points) %% 5
> received <- c(1, 3, 1, 0, 4)
> distance <- function(m0, m1) sum(codeword(m0, m1) != received)
> lines$distance <- mapply(distance, lines$m0, lines$m1)
> lines[lines$distance <= 2, ]
> ```
>
> Two lines are within distance $2$ of $r$, so this received word has a list of size 2 at distance $2$. A decoder that outputs one codeword must choose between them.
>
> [Figure 1](#fig-list-decoding-reed-solomon) draws the two lines and the received word.
>
> Show code
>
> ``` downlit
> nearby <- lines[lines$distance <= 2, ]
> old_par <- par(mar = c(4, 4, 3.5, 1), las = 1, xpd = NA)
> plot(
>   x = points,
>   y = received,
>   cex = 4.5,
>   lwd = 2,
>   ylim = c(-0.2, 4.2),
>   xlim = c(-0.2, 4.2),
>   bty = "l",
>   xlab = "Position",
>   ylab = "Symbol"
> )
> shifts <- c(-0.06, 0.06)
> colors <- c("#D55E00", "#0072B2")
> marks <- c(17, 15)
> for (i in 1:2) {
>   symbols_sent <- codeword(nearby$m0[i], nearby$m1[i])
>   points(
>     x = points + shifts[i],
>     y = symbols_sent,
>     pch = marks[i],
>     cex = 1.4,
>     col = colors[i]
>   )
> }
> legend(
>   x = "top",
>   inset = c(0, -0.2),
>   horiz = TRUE,
>   bty = "n",
>   pch = c(1, marks),
>   pt.cex = c(2, 1.4, 1.4),
>   col = c("black", colors),
>   legend = c("received", paste0(nearby$m0, " + ", nearby$m1, "t"))
> )
> par(old_par)
> ```
>
> [![Chart of a symbol from 0 to 4 at each of five positions, 0 to 4. Open circles mark the received word 1, 3, 1, 0, 4. Orange triangles mark the codeword 1, 3, 0, 2, 4, inside the circles at positions 0, 1 and 4. Blue squares mark the codeword 3, 2, 1, 0, 4, inside them at 2, 3 and 4.](reed-solomon-codes_files/figure-html/list-decoding-reed-solomon-figure-1.svg)](reed-solomon-codes_files/figure-html/list-decoding-reed-solomon-figure-1.svg "Figure 1: The received word and the two codewords within distance 2 of it.")
>
> Figure 1: The received word and the two codewords within [distance](error-correcting-codes.llms.md#def-hamming-distance) $2$ of it.
>
> Each codeword agrees with the received word at three of the five positions.

> **NOTE:**
>
> **Theorem 1 (A bound on the list size of a Reed–Solomon code)** Let $C$ be the [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code) with length $n$ and $k$ message symbols, and let $e \in \{0, 1, \ldots, n - k\}$. Then every received word has at most
>
> $$\frac{\binom{n}{k}}{\binom{n - e}{k}} \tag{1}$$
>
> codewords within [Hamming distance](error-correcting-codes.llms.md#def-hamming-distance) $e$. So $C$ is $(e, L)$-list-decodable for every $L$ at least the value above.

> **NOTE:**
>
> *Proof*. Fix a received word $r$ and let $S$ be the codewords $c$ with ${\Delta\mathopen{}\left(c, r\right)\mathclose{}} \le e$. Count the pairs $(c, T)$, where $c \in S$ and $T$ is a choice of $k$ positions at which $c$ and $r$ agree.
>
> Each $c \in S$ differs from $r$ in at most $e$ positions, so it agrees with $r$ in at least $n - e$ positions. Since $n - e \ge k$, it has at least $\binom{n - e}{k}$ choices of $T$. So there are at least $|S| \binom{n - e}{k}$ pairs.
>
> Now fix a choice $T$ of $k$ positions. Two distinct codewords that both agree with $r$ on $T$ agree with each other on $T$. By [the distance theorem](error-correcting-codes.llms.md#thm-reed-solomon-distance), distinct codewords differ in at least $n - k + 1$ positions, so they agree in at most $k - 1$ positions, which is fewer than $k$. So at most one codeword $c$ agrees with $r$ on $T$. There are $\binom{n}{k}$ choices of $T$, so there are at most $\binom{n}{k}$ pairs.
>
> Combine the two counts:
>
> $$|S| \binom{n - e}{k} \le \binom{n}{k}. \tag{2}$$
>
> Divide both sides by $\binom{n - e}{k}$, which is nonzero because $n - e \ge k$.

> **NOTE:**
>
> **Example 2 (The list size for the length-5 Reed–Solomon code)**  
>
> Take $n = 5$, $k = 2$ and $e = 2$, as in [Example 1](#exm-list-decoding-reed-solomon). [Theorem 1](#thm-reed-solomon-list-size) gives $\binom{5}{2} / \binom{3}{2}$ as the largest list size.
>
> Show code
>
> ``` downlit
> choose(5, 2) / choose(3, 2)
> #> [1] 3.333333
> ```
>
> The list size is a whole number, so it is at most 3. The received word of [Example 1](#exm-list-decoding-reed-solomon) has 2.

> **NOTE:**
>
> *Remark 1* (Efficient list decoding of Reed–Solomon codes). [Theorem 1](#thm-reed-solomon-list-size) says how long the list can be, but it does not say how to find the list quickly. Guruswami and Sudan ([1999](#ref-guruswami1999improved)) gave a polynomial-time algorithm that finds the list for a [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code).

## 2 Exercises

> **NOTE:**
>
> **Exercise 1 (Codewords within distance two)** Take a [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code) with length $n = 7$ and $k = 2$ message symbols.
>
> At most how many codewords lie within [Hamming distance](error-correcting-codes.llms.md#def-hamming-distance) $2$ of a received word?

> **NOTE:**
>
> *Solution 1*. At most one codeword does. The [code](error-correcting-codes.llms.md#def-reed-solomon-code) has [minimum distance](error-correcting-codes.llms.md#def-hamming-distance) $n - k + 1 = 6$, by [the distance theorem](error-correcting-codes.llms.md#thm-reed-solomon-distance). If two codewords were both within distance $2$ of the received word, they would be within distance $4$ of each other, which is less than $6$.
>
> [Theorem 1](#thm-reed-solomon-list-size) gives a weaker answer here:
>
> $$\frac{\binom{7}{2}}{\binom{5}{2}} = \frac{21}{10} = 2.1, \tag{3}$$
>
> so at most two codewords. The theorem gives the better answer at larger distances: within distance $4$, the [minimum distance](error-correcting-codes.llms.md#def-hamming-distance) gives no such answer, and the theorem still allows at most $\binom{7}{2} / \binom{3}{2} = 7$ codewords.

> **NOTE:**
>
> **Exercise 2 (A list of at most ten codewords)**  
>
> Take a [Reed–Solomon code](error-correcting-codes.llms.md#def-reed-solomon-code) with length $n = 15$ and $k = 3$ message symbols.
>
> What is the largest [distance](error-correcting-codes.llms.md#def-hamming-distance) $e$ at which [Theorem 1](#thm-reed-solomon-list-size) gives at most ten [codewords](error-correcting-codes.llms.md#def-block-code)?

> **NOTE:**
>
> *Solution 2*.
>
> [Theorem 1](#thm-reed-solomon-list-size) gives ${\binom{15}{3}} / {\binom{15 - e}{3}}$, and ${\binom{15}{3}} = 455$. At [distances](error-correcting-codes.llms.md#def-hamming-distance) $7$ and $8$ the values are
>
> $$\begin{aligned}
> \frac{455}{{\binom{8}{3}}} &\approx 8.1 && (e = 7), \\
> \frac{455}{{\binom{7}{3}}} &= 13 && (e = 8).
> \end{aligned}
> \tag{4}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) gets smaller as $e$ increases, so every distance above $8$ gives more than $13$. The largest distance is therefore $e = 7$.
>
> The [minimum distance](error-correcting-codes.llms.md#def-hamming-distance) of this [code](error-correcting-codes.llms.md#def-block-code) is $15 - 3 + 1 = 13$. A decoder that returns one [codeword](error-correcting-codes.llms.md#def-block-code) can correct any $6$ corrupted symbols, because $6$ is less than $13 / 2$. A decoder that returns all codewords within distance $7$ returns at most $8$ of them, and the right one is there after $7$ corrupted symbols.

## Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 19](#ref-arora2009computational)): [Reed–Solomon codes](error-correcting-codes.llms.md#def-reed-solomon-code) and [list decoding](reed-solomon-codes.llms.md#def-list-decodable-code).
> - Guruswami and Sudan ([1999](#ref-guruswami1999improved)): a [list decoder](reed-solomon-codes.llms.md#def-list-decodable-code) that corrects more errors than earlier ones.

## References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Guruswami, Venkatesan, and Madhu Sudan. 1999. “Improved Decoding of Reed–Solomon and Algebraic-Geometry Codes.” *IEEE Transactions on Information Theory* 45 (6): 1757–67. <https://doi.org/10.1109/18.782097>.

Back to top
