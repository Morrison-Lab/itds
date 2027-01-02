# Error-correcting codes

Code

Published

Last modified: 2027-01-02 05:03:28 (PST)

An error-correcting code adds redundancy to a message so that the receiver can still recover it after some symbols are changed. This page covers the basic definitions, the Hamming and [Reed–Solomon codes](#def-reed-solomon-code), and then how codes that can be decoded by reading only a few symbols lead to central results of computational complexity.

## 1 Codes and distance

> **NOTE:**
>
> **Definition 1 (Block code)** Let $\Sigma$ be a finite alphabet with $q \ge 2$ symbols, and let $k \le n$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-positive-integer). A **block code** with message length $k$ and block length $n$ is a one-to-one map $E : \Sigma^k \to \Sigma^n$. Its [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image) $C = {\mathopen{}\left\{E(m) : m \in \Sigma^k\right\}\mathclose{}}$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of *codewords*. As the encoder of a $(q^k, n)$ [channel code](channel-capacity.llms.md#def-channel-code) for a [discrete memoryless channel](channel-capacity.llms.md#def-channel) whose [input](channel-capacity.llms.md#def-channel) alphabet is $\Sigma$, it has [rate](channel-capacity.llms.md#def-code-rate) $k \log_2(q) / n$ [bits](entropy.llms.md#def-bit) per channel use, which is $k / n$ when $q = 2$.

> **NOTE:**
>
> **Example 1 (Sending each digit twice)**  
>
> Send each of two binary digits twice, as in [Table 1](#tbl-block-code).
>
> | Message | [Codeword](#def-block-code) |
> |:--------|:----------------------------|
> | 00      | 0000                        |
> | 01      | 0011                        |
> | 10      | 1100                        |
> | 11      | 1111                        |
>
> Table 1: The four messages and their [codewords](#def-block-code).
>
> The [block code](#def-block-code) has message length $2$ and [block length](#def-block-code) $4$, so its [rate](channel-capacity.llms.md#def-code-rate) is $2/4 = 1/2$.

> **NOTE:**
>
> **Definition 2 (Hamming distance)**  
>
> The **Hamming distance** between two [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x, y \in \Sigma^n$ is the number of positions where they differ ([Wikipedia contributors 2027](#ref-wikipedia_hamming_distance); [Wiktionary contributors 2027](#ref-wiktionary_hamming_distance)):
>
> $${\Delta\mathopen{}\left(x, y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathopen{}\left|{{\mathopen{}\left\{i : x_i \ne y_i\right\}\mathclose{}}}\right|\mathclose{}}. \tag{1}$$

> **NOTE:**
>
> **Example 2 (Distances between four codewords)** In [Example 1](#exm-block-code), the [codewords](#def-block-code) $0011$ and $1100$ differ in every position, so their [Hamming distance](#def-hamming-distance) is $4$. The codewords $0000$ and $0011$ differ in two positions. [Figure 1](#fig-hamming-distance) draws all six [distances](#def-hamming-distance).
>
> Show code
>
> ``` downlit
> corners <- data.frame(
>   word = c("0000", "0011", "1111", "1100"),
>   x = c(0, 1, 1, 0),
>   y = c(0, 0, 1, 1)
> )
> old_par <- par(mar = c(1, 1, 1, 1))
> plot(
>   x = NULL,
>   xlim = c(-0.6, 1.6),
>   ylim = c(-0.15, 1.15),
>   axes = FALSE,
>   ann = FALSE
> )
> polygon(x = corners$x, y = corners$y, lwd = 2.5, border = "#0072B2")
> segments(
>   x0 = c(0, 0),
>   y0 = c(0, 1),
>   x1 = c(1, 1),
>   y1 = c(1, 0),
>   lty = 2,
>   lwd = 2.5,
>   col = "#D55E00"
> )
> points(x = corners$x, y = corners$y, pch = 19, cex = 1.6)
> text(
>   x = corners$x,
>   y = corners$y,
>   labels = corners$word,
>   pos = c(2, 4, 4, 2),
>   offset = 0.8,
>   font = 2
> )
> side_x <- c(0.5, 1.04, 0.5, -0.04)
> side_y <- c(-0.06, 0.5, 1.06, 0.5)
> text(x = side_x, y = side_y, labels = 2, col = "#0072B2")
> text(x = c(0.3, 0.3), y = c(0.22, 0.78), labels = 4, col = "#B34700")
> par(old_par)
> ```
>
> [![Square with one of the codewords 0000, 0011, 1111 and 1100 at each corner. Each of the four sides is labeled 2, and each of the two dashed diagonals is labeled 4.](error-correcting-codes_files/figure-html/hamming-distance-figure-1.svg)](error-correcting-codes_files/figure-html/hamming-distance-figure-1.svg "Figure 1: The Hamming distance between each two of the four codewords.")
>
> Figure 1: The [Hamming distance](#def-hamming-distance) between each two of the four [codewords](#def-block-code).

> **NOTE:**
>
> **Definition 3 (Minimum distance)**  
>
> The **minimum distance** of a [block code](#def-block-code) with [codewords](#def-block-code) $C$ is the smallest [Hamming distance](#def-hamming-distance) between two different codewords ([MacKay 2003, chap. 13](#ref-mackay2003information)):
>
> $$d \stackrel{\text{def}}{=}\min {{\mathopen{}\left\{{\Delta\mathopen{}\left(c, c'\right)\mathclose{}} : c, c' \in C, \ c \ne c'\right\}\mathclose{}}}. \tag{2}$$

> **NOTE:**
>
> **Example 3 (The minimum distance of a code with four codewords)** [Figure 1](#fig-hamming-distance) shows the six [Hamming distances](#def-hamming-distance) between the [codewords](#def-block-code) of [Example 1](#exm-block-code): four are $2$ and two are $4$. The smallest is $2$, so the [minimum distance](#def-minimum-distance) is $2$.

> **NOTE:**
>
> **Theorem 1 (Minimum distance sets how many errors a code handles)** Let a [block code](#def-block-code) have [minimum distance](#def-minimum-distance) $d$, and let $y$ be a codeword $c$ with some of its symbols changed.
>
> 1.  If at most $d - 1$ symbols changed and at least one did, then $y$ is not a codeword, so the receiver detects the error.
>
> 2.  If at most $t \stackrel{\text{def}}{=}\mathopen{}\left\lfloor(d - 1)/2\right\rfloor\mathclose{}$ symbols changed, then $c$ is the only codeword nearest to $y$ in [Hamming distance](#def-hamming-distance), so decoding $y$ to its nearest codeword recovers $c$.

> **NOTE:**
>
> *Proof*. For part 1, $0 < {\Delta\mathopen{}\left(c, y\right)\mathclose{}} \le d - 1 < d$, so $y \ne c$. If $y$ were another codeword $c'$, then ${\Delta\mathopen{}\left(c, c'\right)\mathclose{}} = {\Delta\mathopen{}\left(c, y\right)\mathclose{}} < d$, which the [minimum distance](#def-minimum-distance) rules out.
>
> For part 2, a position where $c$ and $c'$ differ is a position where $y$ differs from $c$ or from $c'$, so ${\Delta\mathopen{}\left(c, c'\right)\mathclose{}} \le {\Delta\mathopen{}\left(c, y\right)\mathclose{}} + {\Delta\mathopen{}\left(c', y\right)\mathclose{}}$. So for any codeword $c' \ne c$,
>
> $${\Delta\mathopen{}\left(c', y\right)\mathclose{}}
> \ge {\Delta\mathopen{}\left(c, c'\right)\mathclose{}} - {\Delta\mathopen{}\left(c, y\right)\mathclose{}}
> \ge d - t
> \ge t + 1
> > {\Delta\mathopen{}\left(c, y\right)\mathclose{}},
> \tag{3}$$
>
> where $d - t \ge t + 1$ because $2t \le d - 1$.

> **NOTE:**
>
> **Example 4 (The repetition code corrects one error)** The repetition code sends each [bit](entropy.llms.md#def-bit) three times: $E(0) = 000$ and $E(1) = 111$. Its [minimum distance](#def-minimum-distance) is $d = 3$, so by [Theorem 1](#thm-distance-corrects-errors) it corrects $t = 1$ error: a received $010$ decodes to $000$, the codeword it is nearest to. The price is the [rate](channel-capacity.llms.md#def-code-rate), $R = 1/3$. MacKay ([2003, chap. 1](#ref-mackay2003information)) calls this code $R_3$, and the [channel capacity page](channel-capacity.llms.md#exm-repetition-code) finds its error [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) on a noisy channel.
>
> [Figure 2](#fig-repetition-code-distance) puts the eight received words at the corners of a cube, where each edge changes one digit.
>
> Show code
>
> ``` downlit
> # the eight received words as corners of a cube
> corners <- expand.grid(first = 0:1, second = 0:1, third = 0:1)
> corners$x <- corners$first + 0.45 * corners$second
> corners$y <- corners$third + 0.35 * corners$second
> corners$n_ones <- corners$first + corners$second + corners$third
> corners$word <- paste0(corners$first, corners$second, corners$third)
> pairs <- expand.grid(from = 1:8, to = 1:8)
> n_changes <- abs(corners$first[pairs$from] - corners$first[pairs$to]) +
>   abs(corners$second[pairs$from] - corners$second[pairs$to]) +
>   abs(corners$third[pairs$from] - corners$third[pairs$to])
> edges <- pairs[pairs$from < pairs$to & n_changes == 1, ]
> near_ones <- corners$n_ones >= 2
> is_codeword <- corners$n_ones %in% c(0, 3)
> old_par <- par(mar = c(0.5, 0.5, 2.5, 0.5))
> plot(
>   x = NULL,
>   xlim = c(-0.3, 1.75),
>   ylim = c(-0.15, 1.5),
>   asp = 1,
>   axes = FALSE,
>   ann = FALSE
> )
> segments(
>   x0 = corners$x[edges$from],
>   y0 = corners$y[edges$from],
>   x1 = corners$x[edges$to],
>   y1 = corners$y[edges$to],
>   col = "gray60"
> )
> points(
>   x = corners$x,
>   y = corners$y,
>   pch = ifelse(near_ones, yes = 15, no = 19),
>   cex = ifelse(is_codeword, yes = 3, no = 1.6),
>   col = ifelse(near_ones, yes = "#D55E00", no = "#0072B2")
> )
> text(
>   x = corners$x,
>   y = corners$y,
>   labels = corners$word,
>   pos = ifelse(corners$first == 1, yes = 4, no = 2),
>   offset = 0.9
> )
> legend(
>   x = "top",
>   inset = c(0, -0.14),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(19, 15),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("decodes to 000", "decodes to 111")
> )
> par(old_par)
> ```
>
> [![A cube with the eight three-digit binary words at its corners. The corner 000 and the three corners one edge away from it, 100, 010 and 001, are blue circles. The corner 111 and the three corners one edge away from it, 011, 101 and 110, are orange squares. The corners 000 and 111 are larger than the others.](error-correcting-codes_files/figure-html/repetition-code-distance-1.svg)](error-correcting-codes_files/figure-html/repetition-code-distance-1.svg "Figure 2: The eight words that can arrive when the repetition code sends 000 or 111, the two large markers. Every word is one edge or less from exactly one of the two codewords.")
>
> Figure 2: The eight words that can arrive when the [repetition code](channel-capacity.llms.md#exm-repetition-code) sends $000$ or $111$, the two large markers. Every word is one edge or less from exactly one of the two [codewords](#def-block-code).

> **NOTE:**
>
> *Remark 1* (Random errors and worst-case errors). [Source coding](source-coding.llms.md) removes redundancy from a message; error-correcting codes add redundancy back, in a controlled way, so that the receiver can undo changes to the message. Shannon ([1948](#ref-shannon1948mathematical)) modeled those changes by chance and found that a code can make the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a decoding mistake as small as wanted at every [rate](#def-code-rate) below the [channel capacity](channel-capacity.llms.md#def-channel-capacity), and at no rate above it. The codes on this page instead guard against any pattern of up to $t$ changed symbols, however they arise, which is the model complexity theory uses.

## 2 Linear codes

> **NOTE:**
>
> **Definition 4 (Linear code)** Let the alphabet be a finite field $\mathbb{F}_{q}$, such as $\mathbb{F}_{2} = {\mathopen{}\left\{0, 1\right\}\mathclose{}}$ with addition and multiplication modulo 2. A **linear code** is a [block code](#def-block-code) whose [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of codewords $C$ is a $k$-dimensional [subspace](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-subspace) of $\mathbb{F}_{q}^n$. One way to describe it is by a **parity-check matrix**: an $(n - k) \times n$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $H$ with [rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-rank) $n - k$ such that
>
> $$C = {\mathopen{}\left\{y \in \mathbb{F}_{q}^n : H y = 0\right\}\mathclose{}}, \tag{4}$$
>
> where $y$ is treated as a [column vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector). A linear code with [block length](#def-block-code) $n$, [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) $k$ and [minimum distance](#def-minimum-distance) $d$ is called an ${\mathopen{}\left[n, k, d\right]\mathclose{}}_{q}$ code.

> **NOTE:**
>
> **Definition 5 (Weight)** The **weight** of a string $x \in \mathbb{F}_{q}^n$ is its number of nonzero symbols.

> **NOTE:**
>
> *Remark 2* (The minimum distance of a linear code is its smallest nonzero weight). For codewords $c \ne c'$ of a [linear code](#def-linear-code), ${\Delta\mathopen{}\left(c, c'\right)\mathclose{}}$ is the [weight](#def-weight) of $c - c'$, which is itself a nonzero codeword. So the [minimum distance](#def-minimum-distance) is the smallest weight of a nonzero codeword.

> **NOTE:**
>
> **Example 5 (The (7,4) Hamming code)** Let $H$ be the $3 \times 7$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with entries 0 and 1, whose $j$th column is the number $j$ written in base 2, most significant digit on top:
>
> $$H = \begin{pmatrix}
> 0 & 0 & 0 & 1 & 1 & 1 & 1 \\
> 0 & 1 & 1 & 0 & 0 & 1 & 1 \\
> 1 & 0 & 1 & 0 & 1 & 0 & 1
> \end{pmatrix}.
> \tag{5}$$
>
> Columns 1, 2 and 4 of $H$ are $(0, 0, 1)$, $(0, 1, 0)$ and $(1, 0, 0)$, so $H$ has [rank](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-rank) 3. Taking $H$ as the [parity-check matrix](#def-linear-code) therefore gives a [linear code](#def-linear-code) of [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) $k = 7 - 3 = 4$, with $2^4 = 16$ codewords. By [Remark 2](#rem-linear-code-weight), $d$ is the smallest [weight](#def-weight) of a nonzero codeword, and $d = 3$:
>
> - No codeword has weight 1, because no column of $H$ is zero.
> - No codeword has weight 2, because no two columns of $H$ are equal, so no two add to zero.
> - $1110000$ is a codeword of weight 3, because columns 1, 2 and 3 add to zero.
>
> So the [code](channel-capacity.llms.md#def-channel-code) is a ${\mathopen{}\left[7, 4, 3\right]\mathclose{}}_{2}$ code. It corrects one error, like the [repetition code](#exm-repetition-code-distance), at [rate](channel-capacity.llms.md#def-code-rate) $4/7$ instead of $1/3$.
>
> Decoding is direct. Suppose that the codeword $c$ arrives with an error in position $j$. Let $e_j$ be the word with a 1 in position $j$ only. The received word is $y = c + e_j$, and its product with the parity-check matrix is
>
> $$H y = H c + H e_j = 0 + (\text{column } j \text{ of } H), \tag{6}$$
>
> which is $j$ in base 2. For example, if $c = 0101010$ arrives as $y = 0101110$, then $H y = (1, 0, 1)$, which is 5 in base 2, so the decoder flips position 5. [Figure 3](#fig-hamming-code) shows the two parity checks that fail.
>
> Show code
>
> ``` downlit
> # parity checks of the received word 0101110
> positions <- 1:7
> place_values <- c(4, 2, 1)
> received <- c(0, 1, 0, 1, 1, 1, 0)
> parity_check <- outer(
>   X = place_values,
>   Y = positions,
>   FUN = function(place, position) (position %/% place) %% 2
> )
> syndrome <- (parity_check %*% received) %% 2
> error_position <- sum(place_values * syndrome)
> cells <- expand.grid(row = 1:3, column = positions)
> cells$entry <- parity_check[cbind(cells$row, cells$column)]
> cells$height <- 4 - cells$row
> old_par <- par(mar = c(0.5, 0.5, 0.5, 0.5))
> plot(
>   x = c(-1.6, 9.2),
>   y = c(-0.6, 4),
>   type = "n",
>   axes = FALSE,
>   xlab = "",
>   ylab = ""
> )
> rect(
>   xleft = cells$column - 0.5,
>   ybottom = cells$height - 0.5,
>   xright = cells$column + 0.5,
>   ytop = cells$height + 0.5,
>   col = ifelse(cells$entry == 1, "#0072B2", "white"),
>   border = "gray60"
> )
> text(
>   x = cells$column,
>   y = cells$height,
>   labels = cells$entry,
>   col = ifelse(cells$entry == 1, "white", "black")
> )
> rect(
>   xleft = error_position - 0.5,
>   ybottom = 0.5,
>   xright = error_position + 0.5,
>   ytop = 3.5,
>   border = "#D55E00",
>   lwd = 4
> )
> text(x = positions, y = 3.8, labels = positions)
> text(x = positions, y = 0, labels = received, font = 2)
> text(x = 0.3, y = c(3.8, 0), labels = c("position", "received"), adj = 1)
> text(
>   x = 7.8,
>   y = 3:1,
>   labels = ifelse(syndrome == 1, "fails", "passes"),
>   adj = 0
> )
> par(old_par)
> ```
>
> [![A grid with three rows and seven columns that shows the parity-check matrix. Blue cells are ones and white cells are zeros. Under the columns is the received word, 0 1 0 1 1 1 0. The first row has ones in columns 4 to 7 and is marked "fails". The second row has ones in columns 2, 3, 6 and 7 and is marked "passes". The third row has ones in columns 1, 3, 5 and 7 and is marked "fails". An orange box surrounds column 5, which has ones in the first and third rows only.](error-correcting-codes_files/figure-html/hamming-code-1.svg)](error-correcting-codes_files/figure-html/hamming-code-1.svg "Figure 3: The received word 0101110 against the rows of H. A row’s check fails when the received word has an odd number of 1s in its blue columns. Column 5 is the only one with a 1 in the first and third rows and a 0 in the second.")
>
> Figure 3: The received word $0101110$ against the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of $H$. A row’s check fails when the received word has an odd number of 1s in its blue [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column). Column 5 is the only one with a 1 in the first and third rows and a 0 in the second.
>
> MacKay ([2003, sec. 1.2](#ref-mackay2003information)) builds the same code from parity checks, with its positions in a different order.

## 3 Reed–Solomon codes

> **NOTE:**
>
> **Theorem 2 (Singleton bound)** Every [block code](#def-block-code) over an alphabet of $q$ symbols, with message length $k$, [block length](#def-block-code) $n$ and [minimum distance](#def-minimum-distance) $d$, satisfies $d \le n - k + 1$.

> **NOTE:**
>
> *Proof*. Delete the last $d - 1$ symbols of every codeword. Two different codewords differ in at least $d$ positions, so they still differ in one of the first $n - d + 1$ positions. So the $q^k$ codewords stay distinct as strings of length $n - d + 1$, of which there are $q^{n - d + 1}$. Hence $q^k \le q^{n - d + 1}$, that is, $k \le n - d + 1$.

> **NOTE:**
>
> **Example 6 (Two codes against the bound)**  
>
> The [code](#def-block-code) of [Example 1](#exm-block-code) has [minimum distance](#def-minimum-distance) $2$. [Theorem 2](#thm-singleton-bound) allows
>
> $$4 - 2 + 1 = 3, \tag{7}$$
>
> so the code stays one below the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound). The code of [Example 4](#exm-repetition-code-distance) has message length $1$ and [block length](#def-block-code) $3$. Its minimum distance is $3$, which is the largest that [Theorem 2](#thm-singleton-bound) allows:
>
> $$3 - 1 + 1 = 3. \tag{8}$$

> **NOTE:**
>
> **Definition 6 (Reed–Solomon code)** Let $\mathbb{F}_{q}$ be a finite field. Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) that is at most $q$, and let $k$ be a positive integer that is at most $n$. Fix $n$ distinct [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $a_1, \ldots, a_n$ of $\mathbb{F}_{q}$. The **Reed–Solomon code** sends a message $m = (m_0, \ldots, m_{k-1}) \in \mathbb{F}_{q}^k$ to the values of the [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) $f_m(t) \stackrel{\text{def}}{=}m_0 + m_1 t + \cdots + m_{k-1} t^{k-1}$ at these $n$ elements:
>
> $$E(m) \stackrel{\text{def}}{=}\mathopen{}\left(f_m(a_1), \ldots, f_m(a_n)\right)\mathclose{}. \tag{9}$$
>
> Reed and Solomon ([1960](#ref-reed1960polynomial)) introduced these codes.

> **NOTE:**
>
> **Example 7 (Codewords as values of a line and of a constant)**  
>
> Take $\mathbb{F}_{3}$, the [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) modulo 3, with $n = 3$ and the positions $0$, $1$, and $2$.
>
> - **Two symbols,** $k = 2$. The message $(1, 1)$ gives the line $f(t) = 1 + t$. Its values are $1$, $2$, and $3 \equiv 0$, so the [codeword](#def-block-code) is $(1, 2, 0)$.
> - **One symbol,** $k = 1$. The message $(2)$ gives the constant $f(t) = 2$. Its codeword is $(2, 2, 2)$. With one symbol, the [Reed–Solomon code](#def-reed-solomon-code) repeats the message.

> **NOTE:**
>
> **Theorem 3 (Reed–Solomon codes meet the Singleton bound)** The [Reed–Solomon code](#def-reed-solomon-code) is an ${\mathopen{}\left[n, k, n - k + 1\right]\mathclose{}}_{q}$ [linear code](#def-linear-code).

> **NOTE:**
>
> *Proof*. The map $m \mapsto E(m)$ is [linear](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-linear-map), because $f_{m + m'} = f_m + f_{m'}$ and $f_{b m} = b f_m$ for every [scalar](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar) $b \in \mathbb{F}_{q}$. If $m \ne 0$, then $f_m$ is a nonzero [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) of [degree](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-degree) at most $k - 1$, so it has at most $k - 1$ roots, and $E(m)$ has at least $n - k + 1 \ge 1$ nonzero entries. So $E$ is one-to-one, the codewords form a $k$-dimensional [subspace](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-subspace), and by [Remark 2](#rem-linear-code-weight) the [minimum distance](#def-minimum-distance) is at least $n - k + 1$. The [Singleton bound](#thm-singleton-bound) says it is at most $n - k + 1$.

> **NOTE:**
>
> **Example 8 (A small Reed–Solomon code)** The field $\mathbb{F}_{5}$ is the [integers](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) modulo 5. Take $q = n = 5$ and $k = 2$. The positions are the five [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the field, from $0$ to $4$. The message $m = (1, 2)$ gives the line $f_m(t) = 1 + 2t$, and
>
> $$E(m) = (1, 3, 0, 2, 4), \tag{10}$$
>
> since $f_m(2) = 5 \equiv 0$, $f_m(3) = 7 \equiv 2$ and $f_m(4) = 9 \equiv 4$. By [Theorem 3](#thm-reed-solomon-distance) the [minimum distance](#def-minimum-distance) is $5 - 2 + 1 = 4$, so the code corrects one error. In terms of lines: with one error, the true line passes through at least four of the five received values. Any other line meets the true line in at most one point, so it passes through at most two of the received values, and the nearest codeword is the true line. [Figure 4](#fig-reed-solomon) shows the message $(1, 2)$ with an error in one value.
>
> Show code
>
> ``` downlit
> # one error in the codeword for the line 1 + 2t modulo 5
> field_size <- 5
> positions <- 0:4
> sent <- (1 + 2 * positions) %% field_size
> received <- sent
> received[[4]] <- 1
> is_error <- received != sent
> old_par <- par(mar = c(4, 4.5, 2.5, 1), las = 1)
> plot(
>   x = positions,
>   y = received,
>   type = "n",
>   ylim = c(0, 5),
>   xlab = "Position t",
>   ylab = "Value modulo 5"
> )
> segments(
>   x0 = c(0, 2),
>   y0 = c(1, 0),
>   x1 = c(2, 4),
>   y1 = c(5, 4),
>   lty = 2,
>   col = "gray50"
> )
> points(x = positions, y = sent, pch = 1, cex = 1.6, col = "#0072B2")
> points(
>   x = positions,
>   y = received,
>   pch = ifelse(is_error, 4, 19),
>   cex = 1.6,
>   lwd = 3,
>   col = ifelse(is_error, "#D55E00", "#0072B2")
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   pch = c(19, 4, 1),
>   pt.lwd = c(1, 3, 1),
>   col = c("#0072B2", "#D55E00", "#0072B2"),
>   legend = c("received, correct", "received, error", "sent")
> )
> par(old_par)
> ```
>
> [![Value modulo 5 against the position, from 0 to 4. Filled blue points at (0, 1), (1, 3), (2, 0) and (4, 4) are received values that lie on the true line, 1 plus 2t modulo 5. The line is drawn as two rising dashed segments, because it wraps from 5 to 0 at position 2. An orange cross at (3, 1) is the received value with the error, and a hollow blue circle at (3, 2), on the line, is the value that was sent.](error-correcting-codes_files/figure-html/reed-solomon-1.svg)](error-correcting-codes_files/figure-html/reed-solomon-1.svg "Figure 4: The codeword (1, 3, 0, 2, 4) arrives as (1, 3, 0, 1, 4). The dashed line is 1 + 2t modulo 5, which wraps from 5 to 0 at t = 2. Four of the five received values lie on it.")
>
> Figure 4: The codeword $(1, 3, 0, 2, 4)$ arrives as $(1, 3, 0, 1, 4)$. The dashed line is $1 + 2t$ modulo 5, which wraps from 5 to 0 at $t = 2$. Four of the five received values lie on it.

## 4 From codes to complexity

Complexity theory uses codes that can be decoded by reading only a few symbols of the received word. The [*Algorithmic Computability and Complexity*](https://morrison-lab.github.io/acc/) library covers the complexity classes these results are about.

> **NOTE:**
>
> **Definition 7 (Hadamard code)** The **Hadamard code** sends a message $x \in \mathbb{F}_{2}^k$, for $k \ge 1$, to the $2^k$ values
>
> $$x \cdot a = x_1 a_1 + \cdots + x_k a_k \pmod 2, \tag{11}$$
>
> one for each $a \in \mathbb{F}_{2}^k$, so its [block length](#def-block-code) is $n = 2^k$. Also called the **Walsh–Hadamard code** ([Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 9 (One message of three bits)**  
>
> The [Hadamard code](#def-hadamard-code) with $k = 3$ sends the message $x = 101$ to the values of $x \cdot a = a_1 + a_3 \pmod 2$. [Table 2](#tbl-hadamard-code-one-message) shows each value.
>
> | Position $a$      | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
> |:------------------|----:|----:|----:|----:|----:|----:|----:|----:|
> | Value $x \cdot a$ |   0 |   1 |   0 |   1 |   1 |   0 |   1 |   0 |
>
> Table 2: The [codeword](#def-block-code) of the message 101.
>
> The codeword is $01011010$. The three [bits](entropy.llms.md#def-bit) of the message become $2^3 = 8$ bits.

> **NOTE:**
>
> **Theorem 4 (Minimum distance of the Hadamard code)** The [Hadamard code](#def-hadamard-code) is a [linear code](#def-linear-code) with [minimum distance](#def-minimum-distance) $2^{k-1}$.

> **NOTE:**
>
> *Proof*. Let $x \ne 0$, and pick $i$ with $x_i = 1$. Let $e_i$ have a 1 in position $i$ only. Then $x \cdot \mathopen{}\left(a + e_i\right)\mathclose{} = x \cdot a + 1$, so pairing each $a$ with $a + e_i$ pairs a 0 with a 1, and exactly half of the $2^k$ entries of the codeword of $x$ are 1. So every nonzero message has a codeword of [weight](#def-weight) $2^{k-1} \ge 1$. Each entry $x \cdot a$ is [linear](https://morrison-lab.github.io/lads/linear-algebra-linear-maps.html#def-linear-map) in $x$, so the encoding map is linear, and only the zero message has the zero codeword, so the map is one-to-one and the code is linear. Then [Remark 2](#rem-linear-code-weight) gives the [minimum distance](#def-minimum-distance).

> **NOTE:**
>
> **Example 10 (The Hadamard code with** $k = 2$) List the positions $a$ in the order $00, 01, 10, 11$. The [Hadamard code](#def-hadamard-code) sends the four messages to
>
> - $x = 00 \mapsto 0000$,
> - $x = 01 \mapsto 0101$, since $x \cdot a = a_2$,
> - $x = 10 \mapsto 0011$, since $x \cdot a = a_1$,
> - $x = 11 \mapsto 0110$, since $x \cdot a = a_1 + a_2 \pmod 2$.
>
> Every nonzero codeword has [weight](#def-weight) 2, which is $2^{k-1}$, as [Theorem 4](#thm-hadamard-distance) says.
>
> [Figure 5](#fig-hadamard-code) shows the four [codewords](#def-block-code) as [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row). Any two rows differ in exactly two of the four positions.
>
> Show code
>
> ``` downlit
> # each row is a codeword: products of message and position, modulo 2
> binary_pairs <- cbind(first = c(0, 0, 1, 1), second = c(0, 1, 0, 1))
> pair_labels <- c("00", "01", "10", "11")
> codewords <- (binary_pairs %*% t(binary_pairs)) %% 2
> old_par <- par(mar = c(0.5, 4.5, 4, 0.5), las = 1)
> image(
>   x = 1:4,
>   y = 1:4,
>   z = t(codewords),
>   col = c("white", "#0072B2"),
>   ylim = c(4.5, 0.5),
>   axes = FALSE,
>   xlab = "",
>   ylab = "Message"
> )
> abline(h = 0.5 + 0:4, v = 0.5 + 0:4, col = "gray60")
> text(
>   x = col(codewords),
>   y = row(codewords),
>   labels = codewords,
>   col = ifelse(codewords == 1, yes = "white", no = "black")
> )
> axis(side = 2, at = 1:4, labels = pair_labels, tick = FALSE)
> axis(side = 3, at = 1:4, labels = pair_labels, tick = FALSE)
> mtext(text = "Position", side = 3, line = 2.5)
> par(old_par)
> ```
>
> [![A grid with four rows, the messages 00, 01, 10 and 11, and four columns, the positions 00, 01, 10 and 11. Digits of 1 are in dark cells and digits of 0 are in white cells. The rows are 0000, 0101, 0011 and 0110. Every row except the first has two dark cells.](error-correcting-codes_files/figure-html/hadamard-code-1.svg)](error-correcting-codes_files/figure-html/hadamard-code-1.svg "Figure 5: The codewords of the Hadamard code for messages of two digits.")
>
> Figure 5: The [codewords](#def-block-code) of the [Hadamard code](#def-hadamard-code) for messages of two digits.

> **NOTE:**
>
> **Theorem 5 (Two-query decoding of the Hadamard code)** Let $w$ be a binary string of length $2^k$, with $w(a)$ its symbol at the position indexed by $a \in \mathbb{F}_{2}^k$, that differs from the [Hadamard codeword](#def-hadamard-code) of $x$ in at most a fraction $\delta$ of its positions. Fix $i \in {\mathopen{}\left\{1, \ldots, k\right\}\mathclose{}}$, and let $e_i$ have a 1 in position $i$ only. Choose $a \in \mathbb{F}_{2}^k$ [uniformly at random](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) and output $w(a) + w(a + e_i) \pmod 2$. The output equals $x_i$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - 2\delta$.

> **NOTE:**
>
> *Proof*. Both $a$ and $a + e_i$ are [uniformly distributed](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on $\mathbb{F}_{2}^k$, so each of $w(a)$ and $w(a + e_i)$ is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $\delta$, and the chance that either is wrong is at most $2\delta$, so both are correct with probability at least $1 - 2\delta$. When both are correct, the output is
>
> $$x \cdot a + x \cdot \mathopen{}\left(a + e_i\right)\mathclose{} = x \cdot e_i = x_i, \tag{12}$$
>
> because $x \cdot a + x \cdot a = 0$ modulo 2.

> **NOTE:**
>
> **Example 11 (Finding one digit after an error)**  
>
> In [Example 10](#exm-hadamard-code), the message $x = 10$ has the [codeword](#def-block-code) $0011$, with its positions in the order $00, 01, 10, 11$. An error in the first position changes it to $w = 1011$, so a fraction $\delta= 1/4$ of the positions is wrong. To find $x_1$, the decoder adds $w(a)$ and $w(a + 10)$.
>
> | $a$  | $a + 10$ | $w(a)$ | $w(a + 10)$ | Output |
> |:-----|:---------|-------:|------------:|-------:|
> | $00$ | $10$     |    $1$ |         $1$ |    $0$ |
> | $01$ | $11$     |    $0$ |         $1$ |    $1$ |
> | $10$ | $00$     |    $1$ |         $1$ |    $0$ |
> | $11$ | $01$     |    $1$ |         $0$ |    $1$ |
>
> Table 3: The output for each choice of $a$, with $x_1 = 1$.
>
> In [Table 3](#tbl-hadamard-local-decoding), two of the four choices of $a$ give the right digit, which is $1 - 2 \delta= 1/2$ of them. So the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 5](#thm-hadamard-local-decoding) is reached.

> **NOTE:**
>
> **Definition 8 (Locally decodable code)** A [block code](#def-block-code) $E$ is **locally decodable** with $r$ queries and error fraction $\delta$ if there is a randomized decoder with the following property. For every message $x$, every word $w$ that differs from $E(x)$ in at most a fraction $\delta$ of its positions, and every index $i$, the decoder, given $i$ and access to $w$, reads at most $r$ symbols of $w$ and outputs $x_i$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $2/3$ over the decoder’s own coin flips.

> **NOTE:**
>
> **Example 12 (Two queries, however long the message)**  
>
> By [Theorem 5](#thm-hadamard-local-decoding), the [Hadamard code](#def-hadamard-code) finds any digit of the message from two symbols, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - 2\delta$. With at most $1/6$ of the positions wrong, the probability is at least
>
> $$1 - 2 \cdot \frac{1}{6} = \frac{2}{3}. \tag{13}$$
>
> So the Hadamard code is [locally decodable](#def-locally-decodable) with $2$ queries and error fraction $1/6$. The number of queries is the same for a message of $10$ digits as for one of $1000$.

> **NOTE:**
>
> *Remark 3* (Reading two symbols instead of the whole word). When $\delta\le 1/6$, the success [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - 2\delta$ in [Theorem 5](#thm-hadamard-local-decoding) is at least $2/3$, so the [Hadamard code](#def-hadamard-code) is [locally decodable](#def-locally-decodable) with 2 queries, however long the message is. When $\delta< 1/4$, the decoder is right with probability above $1/2$, and repeating it with fresh [random choices](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) and taking a majority vote drives its chance of a wrong answer as low as needed. Decoding to the nearest codeword, as in [Theorem 1](#thm-distance-corrects-errors), instead reads the whole received word. The Hadamard code pays for local decoding with [block length](#def-block-code) $2^k$; [polynomial](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) [codes](#def-block-code) in several variables, which extend [Reed–Solomon codes](#def-reed-solomon-code), trade a few more queries for much shorter codewords ([Arora and Barak 2009, chap. 19](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 4* (Hardness amplification). A Boolean function $f : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^s \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}$ is determined by its *truth table*, a binary string of length $2^s$, so it can be encoded like any message. Encode the truth table with a [locally decodable code](#def-locally-decodable) whose decoder is itself a small circuit, and read the codeword as the truth table of a new function $g$. If a small circuit computed $g$ correctly on most strings, then running a local decoder on that circuit’s outputs would compute $f$ correctly on every string, with high [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), using a circuit not much larger. So if no small circuit computes $f$ on every string, then no small circuit computes $g$ on most strings. Arora and Barak ([2009, chap. 19](#ref-arora2009computational)) develop this worst-case to average-case hardness amplification, and their chapter 20 uses it to build pseudorandom generators.

> **NOTE:**
>
> *Remark 5* (Codes in the PCP theorem). The PCP [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) says that every statement in NP has a proof that a randomized verifier can check by reading a constant number of its [bits](entropy.llms.md#def-bit) and flipping only ${O\mathopen{}\left(\log n\right)\mathclose{}}$ coins, where $n$ counts the symbols in the statement. If the statement is true, some proof makes the verifier accept with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) 1; if it is false, every proof makes the verifier reject with probability at least $1/2$. Arora and Barak ([2009, chap. 11](#ref-arora2009computational)) prove a weaker version, in which the verifier flips polynomially many coins, by writing the proof in the [Hadamard code](#def-hadamard-code). The verifier then tests a few positions, picked by coin flips, of the encoded proof, in the spirit of [Theorem 5](#thm-hadamard-local-decoding), instead of reading all of it. They prove the full result in chapter 22.

## 5 Exercises

> **NOTE:**
>
> **Exercise 1 (A code with minimum distance five)** A [block code](#def-block-code) has [minimum distance](#def-minimum-distance) $5$.
>
> How many changed symbols can a decoder always correct?

> **NOTE:**
>
> *Solution 1*. Two. By [Theorem 1](#thm-distance-corrects-errors), decoding to the nearest codeword corrects every pattern of up to $\mathopen{}\left\lfloor(5 - 1)/2\right\rfloor\mathclose{} = 2$ changed symbols.
>
> It cannot always correct three. Two codewords at the [minimum distance](#def-minimum-distance) differ in five positions, so changing three of those five in one codeword gives a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that is three positions from the word sent and only two from the other, and the decoder picks the wrong one.

> **NOTE:**
>
> **Exercise 2 (One parity digit)** A [code](#def-block-code) sends three binary digits followed by their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) modulo $2$.
>
> What is its [minimum distance](#def-minimum-distance)?

> **NOTE:**
>
> *Solution 2*. The [minimum distance](#def-minimum-distance) is $2$. The codewords are the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of four binary digits whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) modulo $2$ is $0$, which is a [linear code](#def-linear-code) with [parity-check matrix](#def-linear-code) $(1 \; 1 \; 1 \; 1)$. By [Remark 2](#rem-linear-code-weight) its minimum distance is the smallest [weight](#def-weight) of a nonzero codeword. A string with one $1$ has sum $1$, so it is not a codeword, and $1100$ is a codeword with weight $2$.
>
> By [Theorem 1](#thm-distance-corrects-errors) the receiver detects any single changed digit. The receiver cannot correct the change: the string $1000$ is one digit away from the codewords $0000$, $1100$, $1010$, and $1001$.

## Further reading

> **NOTE:**
>
> - MacKay ([2003, chap. 13](#ref-mackay2003information)): the [Hamming distance](error-correcting-codes.llms.md#def-hamming-distance) in binary [channel codes](channel-capacity.llms.md#def-channel-code).
> - Arora and Barak ([2009, chap. 19](#ref-arora2009computational)): [Hadamard codes](error-correcting-codes.llms.md#def-hadamard-code), [Reed–Solomon codes](error-correcting-codes.llms.md#def-reed-solomon-code), and [local decoding](error-correcting-codes.llms.md#def-locally-decodable).

## References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Reed, I. S., and G. Solomon. 1960. “Polynomial Codes over Certain Finite Fields.” *Journal of the Society for Industrial and Applied Mathematics* 8 (2): 300–304. <https://doi.org/10.1137/0108018>.

Shannon, C. E. 1948. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27 (3): 379–423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>.

Wikipedia contributors. 2027. *Hamming Distance — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Hamming_distance>.

Wiktionary contributors. 2027. *Hamming Distance — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/Hamming_distance>.

Back to top
