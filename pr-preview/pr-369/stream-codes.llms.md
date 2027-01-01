# Stream codes

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:47:32 (PST)

A [Huffman code](huffman-codes.llms.md#def-huffman-code) gives each value a whole number of [bits](entropy.llms.md#def-bit), so its [expected length](source-coding.llms.md#def-expected-length) can exceed the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) by nearly one bit per value. This page shows how to code a whole message at once, so that the waste is shared among all of its values.

## 1 Arithmetic coding

> **NOTE:**
>
> **Definition 1 (Arithmetic code)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) whose values come in a fixed order, with [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $\mathbb{p}$, and let $F(x) = {s_{x' < x}} {\mathbb{p}\mathopen{}\left(x'\right)\mathclose{}}$ for the values $x'$ before $x$. For a message $x = (x_1, \ldots, x_n)$ of $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$, the **arithmetic code** is built as follows:
>
> 1.  Start with the slice $[0, 1)$.
> 2.  For $i = 1, \ldots, n$: if the current slice is $[a, b)$, replace it with the part of $[a, b)$ that $x_i$ owns, which is $[a + (b - a) F(x_i),\; a + (b - a)(F(x_i) + {\mathbb{p}\mathopen{}\left(x_i\right)\mathclose{}}))$.
> 3.  Let $[a, a + w)$ be the final slice, and let $m = a + w/2$ be its midpoint. The codeword $c(x)$ is the first ${\ell\mathopen{}\left(x\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit) of $m$ after the point, where the length ${\ell\mathopen{}\left(x\right)\mathclose{}} = {\mathopen{}\left\lceil-\log_2 w\right\rceil\mathclose{}} + 1$ is part of this definition.

> **NOTE:**
>
> **Example 1 (An arithmetic code for a short message)** Take a source with the values $a$, $b$ and $c$, in that order, and the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(0.5, 0.3, 0.2)$. The code below follows [Definition 1](#def-arithmetic-code) for the message $a, c, b, a$. It prints the slice after each round, then the codeword and its [codeword length](source-coding.llms.md#def-code).
>
> Show code
>
> ``` downlit
> p <- c(a = 0.5, b = 0.3, c = 0.2)
> cdf_before <- cumsum(p) - p
> message_values <- c("a", "c", "b", "a")
> n <- length(message_values)
> lower <- 0
> width <- 1
> lowers <- numeric(n)
> widths <- numeric(n)
> for (i in seq_len(n)) {
>   symbol <- message_values[i]
>   lower <- lower + width * cdf_before[[symbol]]
>   width <- width * p[[symbol]]
>   lowers[i] <- lower
>   widths[i] <- width
> }
> uppers <- lowers + widths
> data.frame(
>   symbol = message_values,
>   lower = lowers,
>   upper = uppers,
>   width = widths
> )
> ```
>
> Show code
>
> ``` downlit
> midpoint <- lower + width / 2
> surprisal <- -log2(width)
> n_digits <- ceiling(surprisal) + 1
> positions <- seq_len(n_digits)
> digits <- floor(midpoint * 2^positions) %% 2
> codeword <- paste0(digits, collapse = "")
> c(midpoint = midpoint, codeword_length = n_digits, surprisal = surprisal)
> #>        midpoint codeword_length       surprisal 
> #>        0.457500        8.000000        6.058894
> codeword
> #> [1] "01110101"
> ```
>
> The final slice has width $0.015$, which is the product $0.5 \times 0.2 \times 0.3 \times 0.5$ of the probabilities of the four values. The codeword is $01110101$, with $8$ digits, which is the message’s [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of $6.059$ [bits](entropy.llms.md#def-bit) rounded up to a whole number, plus one.
>
> [Figure 1](#fig-arithmetic-code) shows the four rounds. Each bar after the first is the slice kept by the bar above it, stretched to the full width, so every bar is cut in the same places. The numbers beside a bar are the two ends of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) it stands for.
>
> Show code
>
> ``` downlit
> row_lower <- c(0, lowers[-n])
> row_upper <- c(1, uppers[-n])
> slice_left <- cdf_before
> slice_right <- cdf_before + p
> old_par <- par(mar = c(1, 1, 1, 1))
> plot(
>   x = NULL,
>   xlim = c(-0.18, 1.18),
>   ylim = c(-n + 0.2, 0.6),
>   axes = FALSE,
>   ann = FALSE
> )
> for (i in seq_len(n)) {
>   is_sent <- names(p) == message_values[i]
>   rect(
>     xleft = slice_left,
>     ybottom = -i + 0.65,
>     xright = slice_right,
>     ytop = -i + 1.25,
>     col = ifelse(is_sent, yes = "#A6CEE3", no = "white"),
>     border = "gray30"
>   )
>   text(
>     x = (slice_left + slice_right) / 2,
>     y = -i + 0.95,
>     labels = names(p),
>     font = ifelse(is_sent, yes = 2, no = 1)
>   )
>   text(x = -0.02, y = -i + 0.95, labels = signif(row_lower[i], 4), adj = 1)
>   text(x = 1.02, y = -i + 0.95, labels = signif(row_upper[i], 4), adj = 0)
> }
> par(old_par)
> ```
>
> [![Four rows, one for each value of the message a, c, b, a. Each row is a bar split into slices for a, b and c, with widths 0.5, 0.3 and 0.2 of the bar, and the slice of the value sent is filled. Numbers at the two ends of each row give the interval that the row covers, which starts as 0 to 1 and shrinks in each round.](stream-codes_files/figure-html/arithmetic-code-figure-1.svg)](stream-codes_files/figure-html/arithmetic-code-figure-1.svg "Figure 1: The rounds of the arithmetic code for the message a, c, b, a, with the slice of the value sent filled in.")
>
> Figure 1: The rounds of the [arithmetic code](#def-arithmetic-code) for the message $a, c, b, a$, with the slice of the value sent filled in.

> **NOTE:**
>
> **Lemma 1 (The intervals of an arithmetic code)** In the [arithmetic code](#def-arithmetic-code) for $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$, the final slice of a message $x = (x_1, \ldots, x_n)$ has width ${\mathbb{p}\mathopen{}\left(x_1\right)\mathclose{}} \cdots {\mathbb{p}\mathopen{}\left(x_n\right)\mathclose{}}$, and the final slices of two different messages do not overlap.

> **NOTE:**
>
> *Proof*. Each round replaces a slice of width $b - a$ by a slice of width $(b - a) {\mathbb{p}\mathopen{}\left(x_i\right)\mathclose{}}$. After $n$ rounds the width is ${\mathbb{p}\mathopen{}\left(x_1\right)\mathclose{}} \cdots {\mathbb{p}\mathopen{}\left(x_n\right)\mathclose{}}$.
>
> The parts that the values of $X$ own are the slices $[F(x), F(x) + {\mathbb{p}\mathopen{}\left(x\right)\mathclose{}})$, which do not overlap, because each starts where the one before it ends. So the parts of one slice do not overlap either.
>
> Let $x$ and $x'$ be two different messages, and let $j$ be the first position where they differ. Before round $j$, both messages have the same slice. At round $j$ they take different parts of it, which do not overlap. Later rounds keep each slice inside its own part, so the final slices do not overlap.

> **NOTE:**
>
> **Example 2 (The final slices of two letters)**  
>
> A source has the values $a$ and $b$, in that order, with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.75$ and $0.25$. [Table 1](#tbl-arithmetic-interval) lists the final slices of the four messages of length $2$.
>
> | Message | Final slice      |    Width |
> |:--------|:-----------------|---------:|
> | $aa$    | $[0, 0.5625)$    | $0.5625$ |
> | $ab$    | $[0.5625, 0.75)$ | $0.1875$ |
> | $ba$    | $[0.75, 0.9375)$ | $0.1875$ |
> | $bb$    | $[0.9375, 1)$    | $0.0625$ |
>
> Table 1: The final slices of the [arithmetic code](#def-arithmetic-code) for two letters.
>
> Each width is a product of two [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), such as $0.75 \cdot 0.25 = 0.1875$ for $ab$. The slices do not overlap, and together they fill $[0, 1)$.

> **NOTE:**
>
> **Theorem 1 (Arithmetic codes are prefix codes)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) whose values each have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Then the codewords of the [arithmetic code](#def-arithmetic-code) for $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$ form a [prefix code](huffman-codes.llms.md#def-prefix-code) on the messages of length $n$.

> **NOTE:**
>
> *Proof*. Let $x$ be a message, let $[a, a + w)$ be its final slice, and let $m = a + w/2$. Write $k = {\ell\mathopen{}\left(x\right)\mathclose{}}$, and let $t$ be the number whose [bits](entropy.llms.md#def-bit) after the point are $c(x)$. Truncating $m$ to $k$ digits gives
>
> $$t \le m < t + 2^{-k}. \tag{1}$$
>
> Because $k \ge -\log_2 w + 1$, we have $2^{-k} \le w/2$. So $t > m - 2^{-k} \ge m - w/2 = a$, and $t + 2^{-k} \le m + w/2 = a + w$. Therefore the slice $[t, t + 2^{-k})$, which holds the numbers whose [bits](entropy.llms.md#def-bit) begin with $c(x)$, lies inside the final slice of $x$.
>
> Suppose that $c(x)$ were the beginning of $c(x')$ for two different messages $x$ and $x'$. Every number whose digits begin with $c(x')$ also begins with $c(x)$, so the slice of $c(x')$ lies inside the slice of $c(x)$. The first lies inside the final slice of $x'$, and the second inside the final slice of $x$, so these two final slices would share a point. [Lemma 1](#lem-arithmetic-interval) rules that out, so no codeword is the beginning of another.

> **NOTE:**
>
> **Example 3 (Four codewords for two letters)**  
>
> Continue [Example 2](#exm-arithmetic-interval). [Table 2](#tbl-arithmetic-prefix-code) gives the [codeword](source-coding.llms.md#def-code) of each message: the first digits of the midpoint of its final slice, written in base $2$.
>
> | Message | Midpoint | In base 2 | Length | [Codeword](source-coding.llms.md#def-code) |
> |:---|---:|:---|---:|:---|
> | $aa$ | $0.28125$ | $0.01001$ | $2$ | $01$ |
> | $ab$ | $0.65625$ | $0.10101$ | $4$ | $1010$ |
> | $ba$ | $0.84375$ | $0.11011$ | $4$ | $1101$ |
> | $bb$ | $0.96875$ | $0.11111$ | $5$ | $11111$ |
>
> Table 2: The codewords of the [arithmetic code](#def-arithmetic-code) for two letters.
>
> No [codeword](source-coding.llms.md#def-code) is the start of another, so the four form a [prefix code](huffman-codes.llms.md#def-prefix-code).

> **NOTE:**
>
> **Theorem 2 (The expected length of an arithmetic code)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes a finite number of values, each with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ be its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm). Then the [arithmetic code](#def-arithmetic-code) for $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$ has [expected length](source-coding.llms.md#def-expected-length)
>
> $$L< n {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 2, \tag{2}$$
>
> which is fewer than ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 2/n$ [bits](entropy.llms.md#def-bit) per copy.

> **NOTE:**
>
> *Proof*. By [Lemma 1](#lem-arithmetic-interval), the final slice of a message $x = (x_1, \ldots, x_n)$ has width $w = {\mathbb{p}\mathopen{}\left(x_1\right)\mathclose{}} \cdots {\mathbb{p}\mathopen{}\left(x_n\right)\mathclose{}}$. So the [codeword length](source-coding.llms.md#def-code) satisfies
>
> $${\ell\mathopen{}\left(x\right)\mathclose{}} = {\mathopen{}\left\lceil-\log_2 w\right\rceil\mathclose{}} + 1 < -\log_2 w + 2 = \sum_{i=1}^{n} \mathopen{}\left(-\log_2 {\mathbb{p}\mathopen{}\left(x_i\right)\mathclose{}}\right)\mathclose{} + 2. \tag{3}$$
>
> Taking the average over messages, and using that each copy $X_i$ has the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log_2 {\mathbb{p}\mathopen{}\left(X_i\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, gives $L< n {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + 2$. Dividing by $n$ gives the length per copy.

> **NOTE:**
>
> **Example 4 (Bits per letter for two letters and for a hundred)**  
>
> The [codewords](source-coding.llms.md#def-code) in [Example 3](#exm-arithmetic-prefix-code) have [expected length](source-coding.llms.md#def-expected-length)
>
> $$\begin{aligned}
> L
> &= 0.5625 \cdot 2 + 0.1875 \cdot 4 + 0.1875 \cdot 4 + 0.0625 \cdot 5 \\
> &= 2.9375 \text{ bits}.
> \end{aligned}
> \tag{4}$$
>
> One letter has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $0.811$ [bits](entropy.llms.md#def-bit), so [Theorem 2](#thm-arithmetic-code-length) guarantees fewer than about $3.623$ bits. For two letters the [code](#def-arithmetic-code) is wasteful, because sending one digit per letter takes only $2$ bits. For a message of $100$ letters, [Theorem 2](#thm-arithmetic-code-length) guarantees fewer than about $0.832$ bits per letter.

> **NOTE:**
>
> *Remark 1* (Where arithmetic codes come from). Cover and Thomas ([2006, sec. 5.9](#ref-cover2006elements)) give Shannon–Fano–Elias coding, which assigns each value a codeword from the midpoint of its slice of $[0, 1)$, in the way that [Definition 1](#def-arithmetic-code) does for a whole message. Cover and Thomas describe arithmetic coding, which finds the slice of a long message one value at a time, in section 13.3.

## 2 Lempel–Ziv coding

> **NOTE:**
>
> **Definition 2 (Incremental parsing)** Let $x = (x_1, \ldots, x_n)$ be a message of symbols. The **incremental parsing** of $x$ cuts it into consecutive *phrases*, reading from the left: each phrase is the shortest string that is not an earlier phrase.
>
> Every phrase is therefore an earlier phrase, or the empty string, followed by one new symbol. The last phrase may be cut short by the end of the message, in which case it repeats an earlier phrase.

> **NOTE:**
>
> **Example 5 (The incremental parsing of a short message)**  
>
> The code below follows [Definition 2](#def-lempel-ziv-parsing) for the message $\text{aabababbabbbab}$. It prints the phrases in order, then the number of symbols left over at the end.
>
> Show code
>
> ``` downlit
> message_text <- "aabababbabbbab"
> symbols <- strsplit(message_text, "")[[1]]
> phrases <- character(0)
> current <- ""
> for (symbol in symbols) {
>   candidate <- paste0(current, symbol)
>   if (candidate %in% phrases) {
>     current <- candidate
>   } else {
>     phrases <- c(phrases, candidate)
>     current <- ""
>   }
> }
> phrases
> #> [1] "a"   "ab"  "aba" "b"   "ba"  "bb"  "bab"
> nchar(current)
> #> [1] 0
> ```
>
> The message has $14$ symbols, and the parsing cuts it into $7$ phrases with none left over.

> **NOTE:**
>
> **Definition 3 (Lempel–Ziv code)** Let $x$ be a message, and let $c(n)$ be the number of phrases in its [incremental parsing](#def-lempel-ziv-parsing). The **Lempel–Ziv code** of $x$ writes each phrase as a pair: the position of the earlier phrase that it extends, with position $0$ for the empty string, and the one new symbol.
>
> The code writes each position in ${\mathopen{}\left\lceil\log_2 c(n)\right\rceil\mathclose{}}$ [bits](entropy.llms.md#def-bit) of its own. The code needs no table of phrases to decode: a decoder that reads the pairs in order rebuilds each phrase from the earlier ones. The decoder does need $c(n)$ to know the width of each position, so the encoder sends $c(n)$ first.

> **NOTE:**
>
> **Example 6 (The Lempel–Ziv code of a short message)**  
>
> The code below follows [Definition 3](#def-lempel-ziv-code) for the phrases of [Example 5](#exm-lempel-ziv-parsing). It prints each phrase with its pair, then the number of phrases and the length in [bits](entropy.llms.md#def-bit) of the code.
>
> Show code
>
> ``` downlit
> phrase_length <- nchar(phrases)
> prefixes <- substr(phrases, 1, phrase_length - 1)
> positions <- match(prefixes, c("", phrases)) - 1
> new_symbols <- substr(phrases, phrase_length, phrase_length)
> data.frame(phrase = phrases, position = positions, symbol = new_symbols)
> ```
>
> Show code
>
> ``` downlit
> n_phrases <- length(phrases)
> position_bits <- ceiling(log2(n_phrases))
> code_bits <- n_phrases * (position_bits + 1)
> c(phrases = n_phrases, code_bits = code_bits)
> #>   phrases code_bits 
> #>         7        28
> ```
>
> Each position takes $3$ bits, and the code adds one more bit for each new symbol, so the code has $28$ bits. The coded length is more than the $14$ bits of the message itself, so a message this short is too short for the code to save anything.

> **NOTE:**
>
> **Theorem 3 (The Lempel–Ziv code reaches the entropy)** Let $X_1, X_2, \ldots$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ that takes a finite number of values, and let ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ be its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm). Let ${\ell\mathopen{}\left(x\right)\mathclose{}}$ be the number of [bits](entropy.llms.md#def-bit) that the [Lempel–Ziv code](#def-lempel-ziv-code) uses for the message $x = (X_1, \ldots, X_n)$. Then with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) one,
>
> $$\lim_{n \to \infty} \frac{{\ell\mathopen{}\left(x\right)\mathclose{}}}{n} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. \tag{5}$$

> **NOTE:**
>
> *Proof*. Cover and Thomas ([2006, sec. 13.5](#ref-cover2006elements)) prove optimality for more general sources than [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copies of $X$. The proof is not reproduced here.

> **NOTE:**
>
> **Example 7 (Coding a hundred thousand flips of a loaded coin)** A coin lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $0.469$ [bits](entropy.llms.md#def-bit) per flip. [Figure 2](#fig-lempel-ziv-optimality) shows the length of the [Lempel–Ziv code](#def-lempel-ziv-code) for longer and longer messages of flips.
>
> Show code
>
> ``` downlit
> set.seed(271)
> n_flips <- 1e5
> prob_heads <- 0.9
> flips <- rbinom(n = n_flips, size = 1, prob = prob_heads)
> # children[i, j] is the phrase made by adding symbol j - 1 to phrase i - 1
> children <- matrix(data = 0, nrow = n_flips + 1, ncol = 2)
> n_phrases <- 0
> phrase <- 0
> phrases_so_far <- numeric(n_flips)
> for (i in seq_len(n_flips)) {
>   next_phrase <- children[phrase + 1, flips[i] + 1]
>   if (next_phrase == 0) {
>     n_phrases <- n_phrases + 1
>     children[phrase + 1, flips[i] + 1] <- n_phrases
>   }
>   phrase <- next_phrase
>   phrases_so_far[i] <- n_phrases
> }
> exponents <- seq(1, 5, by = 0.1)
> lengths_shown <- round(10^exponents)
> phrases_shown <- phrases_so_far[lengths_shown]
> position_bits <- ceiling(log2(phrases_shown))
> bits_per_flip <- phrases_shown * (position_bits + 1) / lengths_shown
> coin_entropy <- -prob_heads * log2(prob_heads) -
>   (1 - prob_heads) * log2(1 - prob_heads)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = lengths_shown,
>   y = bits_per_flip,
>   type = "l",
>   log = "x",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1.6),
>   xlab = "Flips in the message",
>   ylab = "Bits per flip"
> )
> abline(h = 1, lty = 3)
> abline(h = coin_entropy, lty = 2, col = "#D55E00")
> text(x = 1e5, y = 1.08, labels = "one bit per flip", adj = 1)
> text(x = 1e5, y = coin_entropy - 0.1, labels = "entropy", adj = 1)
> par(old_par)
> ```
>
> [![Bits per flip against the number of flips, from 10 to 100,000 on a logarithmic scale. A solid jagged curve starts at 1.2, peaks near 1.5, crosses a dotted line at 1 before 100 flips, and then falls slowly overall. At 100,000 flips it is still above a dashed line that marks the entropy, 0.469.](stream-codes_files/figure-html/lempel-ziv-optimality-1.svg)](stream-codes_files/figure-html/lempel-ziv-optimality-1.svg "Figure 2: The length of the Lempel–Ziv code per flip, for messages from one run of flips.")
>
> Figure 2: The length of the [Lempel–Ziv code](#def-lempel-ziv-code) per flip, for messages from one run of flips.
>
> Short messages take more than one [bit](entropy.llms.md#def-bit) per flip, as in [Example 6](#exm-lempel-ziv-code). At $100{,}000$ flips the [code](#def-lempel-ziv-code) uses 0.67 bits per flip. The curve falls toward $0.469$ slowly.

> **NOTE:**
>
> *Remark 2* (Where the Lempel–Ziv code comes from). Cover and Thomas ([2006, sec. 13.4](#ref-cover2006elements)) describe the [incremental parsing](#def-lempel-ziv-parsing) of this code, and a second form of the code that points back into the message instead. The code needs no knowledge of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), yet [Theorem 3](#thm-lempel-ziv-optimality) shows that it still reaches the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (A message of two values)** Take the source of [Example 1](#exm-arithmetic-code), with values $a$, $b$, and $c$ in that order and [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(0.5, 0.3, 0.2)$.
>
> What codeword does the [arithmetic code](#def-arithmetic-code) give the message $b, a$?

> **NOTE:**
>
> *Solution 1*. The [arithmetic code](#def-arithmetic-code) gives the codeword $1001$. In the first round $b$ owns the slice $[0.5, 0.8)$. In the second, $a$ owns the first half of that slice, $[0.5, 0.65)$. Its width is $0.3 \cdot 0.5 = 0.15$, so the codeword has
>
> $${\mathopen{}\left\lceil-\log_2 0.15\right\rceil\mathclose{}} + 1 = {\mathopen{}\left\lceil 2.74\right\rceil\mathclose{}} + 1 = 4 \tag{6}$$
>
> digits. The midpoint of the slice is $0.575 = \tfrac{1}{2} + \tfrac{1}{16} + 0.0125$. The last term is below $\tfrac{1}{16}$, so it does not reach the first four binary digits, which are $1001$.

> **NOTE:**
>
> **Exercise 2 (Ten copies of one letter)** A message is the letter $a$ ten times.
>
> Into how many phrases does the [incremental parsing](#def-lempel-ziv-parsing) cut it?

> **NOTE:**
>
> *Solution 2*. The [incremental parsing](#def-lempel-ziv-parsing) cuts the message into four phrases: $a$, $aa$, $aaa$, and $aaaa$. Each phrase is the shortest [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that is not an earlier phrase, so each is one letter longer than the last. Together they use up the message, since $1 + 2 + 3 + 4 = 10$.

## Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 13](#ref-cover2006elements)): [arithmetic codes](stream-codes.llms.md#def-arithmetic-code) and [Lempel–Ziv codes](stream-codes.llms.md#def-lempel-ziv-code).
> - MacKay ([2003, chap. 6](#ref-mackay2003information)): [arithmetic codes](stream-codes.llms.md#def-arithmetic-code) and [Lempel–Ziv codes](stream-codes.llms.md#def-lempel-ziv-code).

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
