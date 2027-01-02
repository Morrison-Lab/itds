# Channel capacity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 05:03:28 (PST)

A channel carries symbols from a sender to a receiver, and some of them are corrupted along the way. This page asks how much information a channel can carry, using the [mutual information](mutual-information.llms.md#sec-mutual-information) between what goes in and what comes out.

## 1 Channels

> **NOTE:**
>
> **Definition 1 (Discrete memoryless channel)** A **discrete memoryless channel** is a [collection](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection) of [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p(y \mid x)$ on a finite *output alphabet* $\mathcal{Y}$, one for each [input](#def-channel) $x$ in a finite *input alphabet* $\mathcal{X}$. The value $p(y \mid x)$ is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the channel outputs $y$ when it is sent $x$. It is *memoryless*: over $n$ uses, each output depends only on the input sent at that use:
>
> $$\mathbb{P}(Y_1 = y_1, \dots, Y_n = y_n \mid X_1 = x_1, \dots, X_n = x_n)
> = \prod_{i=1}^{n} p(y_i \mid x_i).
> \tag{1}$$
>
> Cover and Thomas ([2006, chap. 7](#ref-cover2006elements)) model a channel the same way.

> **NOTE:**
>
> **Example 1 (A keyboard with sticky keys)**  
>
> A keyboard has three keys, A, B, and C. Half of the time a key prints its own letter, and half of the time it prints the next one, with A after C. The keyboard is a [channel](#def-channel), and [Table 1](#tbl-channel) gives its [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
>
> | Key pressed | A printed | B printed | C printed |
> |:------------|----------:|----------:|----------:|
> | A           |       0.5 |       0.5 |         0 |
> | B           |         0 |       0.5 |       0.5 |
> | C           |       0.5 |         0 |       0.5 |
>
> Table 1: The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of each printed letter, given the key.
>
> Whether one press sticks is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of every other press, so the [channel](#def-channel) is memoryless. Pressing A and then B prints BB with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5 \cdot 0.5 = 0.25$.

> **NOTE:**
>
> **Definition 2 (Binary symmetric channel)** The **binary symmetric channel** with *crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)* $\epsilon\in [0, 1]$ is the [discrete memoryless channel](#def-channel) with $\mathcal{X}= \{0, 1\}$ and $\mathcal{Y}= \{0, 1\}$ that flips its [input](#def-channel) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$:
>
> $$p(y \mid x) =
> \begin{cases}
> 1 - \epsilon& \text{if } y = x, \\
> \epsilon& \text{if } y \ne x.
> \end{cases}
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Four digits, one flipped)** Send the digits $0110$ through the [binary symmetric channel](#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, drawn in [Figure 1](#fig-binary-symmetric-channel). They arrive as $0100$ when the third digit is flipped and the others are not. The probability of that output is
>
> $$0.9 \cdot 0.9 \cdot 0.1 \cdot 0.9 = 0.0729. \tag{3}$$
>
> Show code
>
> ``` downlit
> draw_channel <- function(arrows_table, outputs) {
>   heights <- seq(1, 0, length.out = length(outputs))
>   names(heights) <- outputs
>   input_height <- c("0" = 1, "1" = 0)
>   plot(
>     x = NULL,
>     xlim = c(-0.35, 1.35),
>     ylim = c(-0.15, 1.2),
>     axes = FALSE,
>     ann = FALSE
>   )
>   text(x = c(-0.1, 1.1), y = 1.18, labels = c("sent", "received"))
>   from <- input_height[arrows_table$sent]
>   to <- heights[arrows_table$received]
>   arrows(
>     x0 = 0.02,
>     y0 = from,
>     x1 = 0.97,
>     y1 = to,
>     length = 0.12,
>     lwd = 2.5,
>     lty = ifelse(arrows_table$right, yes = 1, no = 2),
>     col = ifelse(arrows_table$right, yes = "#0072B2", no = "#D55E00")
>   )
>   outward <- ifelse(arrows_table$sent == "0", yes = 1, no = -1)
>   gap <- ifelse(arrows_table$right, yes = 0.07, no = 0.09)
>   text(
>     x = 0.35,
>     y = 0.65 * from + 0.35 * to + outward * gap,
>     labels = arrows_table$prob
>   )
>   text(x = -0.1, y = input_height, labels = names(input_height), font = 2)
>   text(x = 1.1, y = heights, labels = outputs, font = 2)
> }
> flips <- data.frame(
>   sent = c("0", "0", "1", "1"),
>   received = c("0", "1", "1", "0"),
>   prob = c(0.9, 0.1, 0.9, 0.1),
>   right = c(TRUE, FALSE, TRUE, FALSE)
> )
> old_par <- par(mar = c(0, 0, 0, 0))
> draw_channel(flips, outputs = c("0", "1"))
> par(old_par)
> ```
>
> [![Two dots on the left, the inputs 0 and 1, and two on the right, the outputs 0 and 1. Solid arrows from each input to the same output are labeled 0.9. Dashed arrows from each input to the other output are labeled 0.1.](channel-capacity_files/figure-html/binary-symmetric-channel-1.svg)](channel-capacity_files/figure-html/binary-symmetric-channel-1.svg "Figure 1: The binary symmetric channel with crossover probability 0.1.")
>
> Figure 1: The [binary symmetric channel](#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$.

> **NOTE:**
>
> **Exercise 1 (The first length where a flip is likely)**  
>
> Send $n$ digits through the [binary symmetric channel](#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$.
>
> What is the smallest $n$ for which at least one flip is more likely than none?

> **NOTE:**
>
> *Solution 1*.
>
> The [channel is memoryless](#def-channel), so the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that all $n$ digits arrive without a flip is $0.9^n$. At least one flip is more likely than none when $0.9^n < 0.5$. Take [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of both sides, and divide by the negative number $\log 0.9$:
>
> $$n > \frac{\log 0.5}{\log 0.9} \approx 6.58.
> \tag{4}$$
>
> The smallest such whole number is $n = 7$. Seven digits arrive without a flip with probability $0.9^7 \approx 0.478$, and six digits with probability $0.9^6 \approx 0.531$. [Figure 2](#fig-first-likely-flip) shows both.
>
> Show code
>
> ``` downlit
> digits_sent <- 1:20
> no_flip_prob <- 0.9^digits_sent
> is_likely <- no_flip_prob > 0.5
> old_par <- par(mar = c(4, 4, 1, 1))
> plot(
>   digits_sent,
>   no_flip_prob,
>   pch = ifelse(is_likely, yes = 19, no = 17),
>   col = ifelse(is_likely, yes = "#0072B2", no = "#D55E00"),
>   las = 1,
>   ylim = c(0, 1),
>   xlab = "Digits sent",
>   ylab = "Probability of no flip"
> )
> abline(h = 0.5, lty = "dashed")
> legend(
>   "topright",
>   legend = c("no flip more likely", "a flip more likely"),
>   pch = c(19, 17),
>   col = c("#0072B2", "#D55E00"),
>   bty = "n"
> )
> par(old_par)
> ```
>
> [![Twenty points that fall from 0.9 for 1 digit to about 0.12 for 20 digits. The points for 1 to 6 digits are above the dashed line at 0.5. The point for 7 digits is just below it, at about 0.48.](channel-capacity_files/figure-html/fig-first-likely-flip-1.png)](channel-capacity_files/figure-html/fig-first-likely-flip-1.png "Figure 2: The probability that every digit arrives without a flip, for a channel that flips one digit in ten. The dashed line is at one half.")
>
> Figure 2: The probability that every digit arrives without a flip, for a channel that flips one digit in ten. The dashed line is at one half.

> **NOTE:**
>
> **Definition 3 (Binary erasure channel)** The **binary erasure channel** with *erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)* $\alpha\in [0, 1]$ is the [discrete memoryless channel](#def-channel) with $\mathcal{X}= \{0, 1\}$ and $\mathcal{Y}= \{0, \mathrm{e}, 1\}$ that delivers its [input](#def-channel) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \alpha$ and otherwise outputs the erasure symbol $\mathrm{e}$:
>
> $$p(y \mid x) =
> \begin{cases}
> 1 - \alpha& \text{if } y = x, \\
> \alpha& \text{if } y = \mathrm{e}, \\
> 0 & \text{otherwise}.
> \end{cases}
> \tag{5}$$

> **NOTE:**
>
> **Example 3 (Four digits, one erased)** Send the digits $0110$ through the [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, drawn in [Figure 3](#fig-binary-erasure-channel). The second digit is erased, and the others arrive, with probability
>
> $$0.8 \cdot 0.2 \cdot 0.8 \cdot 0.8 = 0.1024. \tag{6}$$
>
> The receiver sees which digit is missing, so only $0010$ and $0110$ are possible.
>
> Show code
>
> ``` downlit
> # draw_channel() comes from the binary symmetric channel example
> erasures <- data.frame(
>   sent = c("0", "0", "1", "1"),
>   received = c("0", "e", "1", "e"),
>   prob = c(0.8, 0.2, 0.8, 0.2),
>   right = c(TRUE, FALSE, TRUE, FALSE)
> )
> old_par <- par(mar = c(0, 0, 0, 0))
> draw_channel(erasures, outputs = c("0", "e", "1"))
> par(old_par)
> ```
>
> [![Two dots on the left, the inputs 0 and 1, and three on the right, the outputs 0, e, and 1. Solid arrows from each input to the same output are labeled 0.8. Dashed arrows from both inputs to e are labeled 0.2.](channel-capacity_files/figure-html/binary-erasure-channel-1.svg)](channel-capacity_files/figure-html/binary-erasure-channel-1.svg "Figure 3: The binary erasure channel with erasure probability 0.2.")
>
> Figure 3: The [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$.

> **NOTE:**
>
> *Remark 1* (Erasures are visible). On the [binary erasure channel](#def-binary-erasure-channel) the receiver knows which symbols were lost, but not what they were. On the [binary symmetric channel](#def-binary-symmetric-channel) the receiver cannot tell which symbols were flipped.

## 2 Capacity

> **NOTE:**
>
> **Definition 4 (Channel capacity)**  
>
> Send one [input](#def-channel) $X$ through a [discrete memoryless channel](#def-channel), and let $Y$ be the output. The [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) of $(X, Y)$ is $\mathbb{P}(X = x, Y = y) = \mathbb{P}(X = x) \, p(y \mid x)$, so the [mutual information](mutual-information.llms.md#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ depends on the channel and on the input [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). The **capacity** of the channel is the largest mutual information any choice of $X$ achieves:
>
> $$C \stackrel{\text{def}}{=}\max_{\mathbb{P}(X = \cdot)} {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}, \tag{7}$$
>
> where the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) runs over all [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on $\mathcal{X}$ ([Cover and Thomas 2006, chap. 7](#ref-cover2006elements)). With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), $C$ is measured in [bits](entropy.llms.md#def-bit) per channel use.

> **NOTE:**
>
> **Example 4 (The capacity of the sticky keyboard)**  
>
> Press a key on the keyboard of [Example 1](#exm-channel). Given the key, the printed letter is one of two equally likely letters, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $1$ [bit](entropy.llms.md#def-bit). Before the key is known, the entropy of the letter is [at most the logarithm of the number of values](mutual-information.llms.md#thm-entropy-at-most-log-values), $\log_2 3$. By the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction), the mutual information is at most
>
> $$\log_2 3 - 1 \approx 0.585 \text{ bits}. \tag{8}$$
>
> A [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) choice of key makes the three letters equally likely, and reaches this number. So $\log_2 3 - 1$ bits is the [capacity](#def-channel-capacity) of the keyboard.

> **NOTE:**
>
> *Remark 2* (What capacity measures). ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$ ([mutual information as a reduction in entropy](mutual-information.llms.md#thm-mutual-information-reduction)) is the uncertainty about the [input](#def-channel), minus the uncertainty about the input left after seeing the output. So ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ is how much one output tells the receiver about the input, on average, and the [capacity](channel-capacity.llms.md#def-channel-capacity) is that amount when the sender chooses how often to send each input as well as possible.

> **NOTE:**
>
> **Definition 5 (Binary entropy function)** With [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to base 2, the **binary entropy function** $h$ is, for $\pi\in (0, 1)$,
>
> $${h\mathopen{}\left(\pi\right)\mathclose{}} \stackrel{\text{def}}{=}-\pi\log_2 \pi- (1 - \pi) \log_2 (1 - \pi). \tag{9}$$
>
> Its value is defined to be $0$ at $\pi= 0$ and at $\pi= 1$.

> **NOTE:**
>
> **Example 5 (The entropy of a loaded coin)**  
>
> A coin that lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.25$ has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy)
>
> $$\begin{aligned}
> -0.25 \log_2 0.25 - 0.75 \log_2 0.75
> &\approx 0.5 + 0.311 \\
> &= 0.811 \text{ bits}.
> \end{aligned}
> \tag{10}$$
>
> This number is the value of the [binary entropy function](#def-binary-entropy) at $0.25$. Its value at $0.75$ is the same, because exchanging heads and tails only swaps the two terms of the sum.

> **NOTE:**
>
> *Remark 3* (Binary entropy is the entropy of a coin). ${h\mathopen{}\left(\pi\right)\mathclose{}}$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), in [bits](entropy.llms.md#def-bit), of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) that takes one of two values, one of them with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\pi$. It is $0$ when the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is certain and largest, $1$ [bit](entropy.llms.md#def-bit), at $\pi= 1/2$.

> **NOTE:**
>
> **Theorem 1 (Capacity of the binary symmetric channel)** The [binary symmetric channel](#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$ has [capacity](channel-capacity.llms.md#def-channel-capacity)
>
> $$C = 1 - {h\mathopen{}\left(\epsilon\right)\mathclose{}} \text{ bits per channel use}, \tag{11}$$
>
> where $h$ is the [binary entropy function](#def-binary-entropy). A uniform [input](#def-channel) achieves it.

> **NOTE:**
>
> *Proof*. Fix any [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for $X$. By [mutual information as a reduction in entropy](mutual-information.llms.md#thm-mutual-information-reduction),
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{12}$$
>
> Given $X = x$, the output equals $x$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \epsilon$ and differs from it with probability $\epsilon$, so the [entropy of](entropy.llms.md#def-entropy-given-value) $Y$ given $X = x$ is ${h\mathopen{}\left(\epsilon\right)\mathclose{}}$ for both values of $x$. Averaging over $x$, the [conditional entropy](entropy.llms.md#def-conditional-entropy) is ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = {h\mathopen{}\left(\epsilon\right)\mathclose{}}$, whatever $X$ is.
>
> $Y$ takes two values, so ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} \le \log_2 2 = 1$ [bit](entropy.llms.md#def-bit) ([Cover and Thomas 2006, sec. 2.6](#ref-cover2006elements)). Therefore
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {h\mathopen{}\left(\epsilon\right)\mathclose{}} \\
> &\le 1 - {h\mathopen{}\left(\epsilon\right)\mathclose{}}.
> \end{aligned}
> \tag{13}$$
>
> If $X$ is uniform on $\{0, 1\}$, then
>
> $$\begin{aligned}
> \mathbb{P}(Y = 1)
> &= \mathbb{P}(X = 0) \, \epsilon+ \mathbb{P}(X = 1) \, (1 - \epsilon) \\
> &= \tfrac{1}{2} \epsilon+ \tfrac{1}{2} (1 - \epsilon) \\
> &= \tfrac{1}{2},
> \end{aligned}
> \tag{14}$$
>
> so ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1$ bit and ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 1 - {h\mathopen{}\left(\epsilon\right)\mathclose{}}$. This value is attained, so it is the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) $C$.

> **NOTE:**
>
> **Example 6 (A channel that flips one bit in ten)** For a [binary symmetric channel](#def-binary-symmetric-channel) with $\epsilon= 0.1$,
>
> $$\begin{aligned}
> {h\mathopen{}\left(0.1\right)\mathclose{}}
> &= -0.1 \log_2 0.1 - 0.9 \log_2 0.9 && \text{(definition of } h\text{)} \\
> &\approx 0.332 + 0.137 && \text{(evaluate)} \\
> &\approx 0.469 \text{ bits}, && \text{(add)}
> \end{aligned}
> \tag{15}$$
>
> so by [Theorem 1](#thm-bsc-capacity) the [capacity](channel-capacity.llms.md#def-channel-capacity) is
>
> $$C \approx 1 - 0.469 = 0.531 \text{ bits per channel use}. \tag{16}$$
>
> Each use carries one [bit](entropy.llms.md#def-bit), but on average only about half a bit of it gets through. At a crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $1/2$, the capacity is $0$: the output is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the [input](#def-channel). At a crossover probability of $1$, the capacity is $1$ bit per use again, since the receiver can flip every bit back.
>
> [Figure 4](#fig-bsc-capacity) shows the capacity at every crossover probability.
>
> Show code
>
> ``` downlit
> crossover_prob <- seq(0.001, 0.999, length.out = 400)
> binary_entropy <- function(prob) {
>   heads_part <- prob * log2(prob)
>   tails_part <- (1 - prob) * log2(1 - prob)
>   -(heads_part + tails_part)
> }
> capacity <- 1 - binary_entropy(crossover_prob)
> marked_capacity <- 1 - binary_entropy(0.1)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = crossover_prob,
>   y = capacity,
>   type = "l",
>   lwd = 2.5,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   bty = "l",
>   xlab = "Crossover probability",
>   ylab = "Capacity (bits per use)"
> )
> points(x = 0.1, y = marked_capacity, pch = 19, cex = 1.3, col = "#D55E00")
> par(old_par)
> ```
>
> [![Line chart of capacity in bits per use against the crossover probability from 0 to 1. The curve is a symmetric valley. It starts at 1, falls to 0 at one half, and climbs back to 1. A dot marks about 0.53 bits at a crossover probability of 0.1.](channel-capacity_files/figure-html/bsc-capacity-figure-1.svg)](channel-capacity_files/figure-html/bsc-capacity-figure-1.svg "Figure 4: Capacity of the binary symmetric channel, with a dot at the channel of this example.")
>
> Figure 4: [Capacity](#def-channel-capacity) of the [binary symmetric channel](#def-binary-symmetric-channel), with a dot at the channel of this example.

> **NOTE:**
>
> **Exercise 2 (Entropy left in the output of the binary erasure channel)** Send $X$ through the [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\alpha$, and let $Y$ be the output. Let $h$ be the [binary entropy function](#def-binary-entropy).
>
> Show that the [conditional entropy](entropy.llms.md#def-conditional-entropy) of $Y$ given $X$ is ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = {h\mathopen{}\left(\alpha\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 2*.
>
> Given $X = x$, the output takes two values: it is $x$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \alpha$, and it is $\mathrm{e}$ with probability $\alpha$. The [binary entropy function](#def-binary-entropy) gives the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of two such values:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X = x\right)\mathclose{}} = {h\mathopen{}\left(\alpha\right)\mathclose{}}. \tag{17}$$
>
> The [conditional entropy](entropy.llms.md#def-conditional-entropy) is the [average of the entropies given each value](entropy.llms.md#thm-conditional-entropy-average):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &= \sum_{x} \mathbb{P}(X = x) \, {\mathbb{H}\mathopen{}\left(Y \mid X = x\right)\mathclose{}} && \text{(average over the inputs)} \\
> &= \sum_{x} \mathbb{P}(X = x) \, {h\mathopen{}\left(\alpha\right)\mathclose{}} && \text{(substitute the entropy)} \\
> &= {h\mathopen{}\left(\alpha\right)\mathclose{}}. && \text{(probabilities sum to 1)}
> \end{aligned}
> \tag{18}$$

> **NOTE:**
>
> **Exercise 3 (Entropy of the output of the binary erasure channel)** Send $X$ through the [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\alpha\in (0, 1)$. Let $\pi\stackrel{\text{def}}{=}\mathbb{P}(X = 1)$, let $Y$ be the output, and let $h$ be the [binary entropy function](#def-binary-entropy). Let $E$ be $1$ if $Y$ is the erasure symbol $\mathrm{e}$, and $0$ otherwise. The [chain rule for entropy](entropy.llms.md#thm-entropy-chain-rule) applies to $(Y, E)$ in both orders.
>
> Show that the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the output is
>
> $${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {h\mathopen{}\left(\alpha\right)\mathclose{}} + (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}}. \tag{19}$$

> **NOTE:**
>
> *Solution 3*.
>
> The [chain rule for entropy](entropy.llms.md#thm-entropy-chain-rule) in both orders gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y, E\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(E \mid Y\right)\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(Y, E\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid E\right)\mathclose{}}.
> \end{aligned}
> \tag{20}$$
>
> The output shows whether an erasure happened:
>
> $${\mathbb{H}\mathopen{}\left(E \mid Y\right)\mathclose{}} = 0. \tag{21}$$
>
> Equating the two expansions then gives
>
> $${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid E\right)\mathclose{}}. \tag{22}$$
>
> An erasure has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\alpha$ for every [input](#def-channel):
>
> $${\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} = {h\mathopen{}\left(\alpha\right)\mathclose{}}. \tag{23}$$
>
> After an erasure, the output is certain:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid E = 1\right)\mathclose{}} = 0. \tag{24}$$
>
> The erasure probability is the same for every input, so the erasure is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the input. Without an erasure, the output equals the input:
>
> $$\begin{aligned}
> \mathbb{P}(Y = 1 \mid E = 0)
> &= \mathbb{P}(X = 1 \mid E = 0) \\
> &= \mathbb{P}(X = 1) && \text{(independence)} \\
> &= \pi.
> \end{aligned}
> \tag{25}$$
>
> The output then has the entropy of the input:
>
> $${\mathbb{H}\mathopen{}\left(Y \mid E = 0\right)\mathclose{}} = {h\mathopen{}\left(\pi\right)\mathclose{}}. \tag{26}$$
>
> Substituting the entropies into [Equation 22](#eq-sol-bec-output-entropy-3) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + \mathbb{P}(E = 1) \, {\mathbb{H}\mathopen{}\left(Y \mid E = 1\right)\mathclose{}} + \mathbb{P}(E = 0) \, {\mathbb{H}\mathopen{}\left(Y \mid E = 0\right)\mathclose{}} && \text{(average over } E \text{)} \\
> &= {h\mathopen{}\left(\alpha\right)\mathclose{}} + \alpha\cdot 0 + (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}} && \text{(substitute)} \\
> &= {h\mathopen{}\left(\alpha\right)\mathclose{}} + (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}}. && \text{(simplify)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Exercise 4 (Capacity of the binary erasure channel)** The [binary erasure channel](#def-binary-erasure-channel) of [Exercise 3](#exr-bec-output-entropy) has erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\alpha\in (0, 1)$.
>
> Find the [capacity](channel-capacity.llms.md#def-channel-capacity) of this [channel](#def-channel) in [bits](entropy.llms.md#def-bit) per use.

> **NOTE:**
>
> *Solution 4*. Let $X$ be the [input](#def-channel), let $Y$ be the output, and let $\pi\stackrel{\text{def}}{=}\mathbb{P}(X = 1)$. Let $h$ be the [binary entropy function](#def-binary-entropy) with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm). [Exercise 3](#exr-bec-output-entropy) and [Exercise 2](#exr-bec-conditional-entropy) give the two [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in the [mutual information](mutual-information.llms.md#def-mutual-information):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} && \text{(reduction in entropy)} \\
> &= {h\mathopen{}\left(\alpha\right)\mathclose{}} + (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}} - {h\mathopen{}\left(\alpha\right)\mathclose{}} && \text{(the two exercises)} \\
> &= (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}}. && \text{(cancel)}
> \end{aligned}
> \tag{28}$$
>
> The binary entropy function is at most $1$, and it equals $1$ at $\pi= 1/2$. The [capacity](channel-capacity.llms.md#def-channel-capacity) is the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over all $\pi$:
>
> $$\begin{aligned}
> C
> &= \max_{\pi} \, (1 - \alpha) \, {h\mathopen{}\left(\pi\right)\mathclose{}} && \text{(definition of capacity)} \\
> &= 1 - \alpha. && \text{(the largest binary entropy is 1)}
> \end{aligned}
> \tag{29}$$
>
> The receiver loses a [share](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) $\alpha$ of the [bits](entropy.llms.md#def-bit) and learns the rest exactly. Cover and Thomas ([2006, sec. 7.1](#ref-cover2006elements)) find the same capacity.

> **NOTE:**
>
> **Exercise 5 (A rapid test as a channel)**  
>
> Pray et al. ([2021](#ref-pray2021performance)) compared a rapid antigen [test](https://morrison-lab.github.io/sds/classification.html#def-diagnostic-test) for the coronavirus with a laboratory test. The table counts the results of $227$ people with symptoms at two universities:
>
> Show code
>
> ``` downlit
> antigen <- matrix(
>   c(32, 8, 2, 185),
>   nrow = 2,
>   dimnames = list(
>     rapid = c("positive", "negative"),
>     laboratory = c("positive", "negative")
>   )
> )
> antigen
> #>           laboratory
> #> rapid      positive negative
> #>   positive       32        2
> #>   negative        8      185
> ```
>
> Treat the rapid test as a [channel](#def-channel). Its [input](#def-channel) $X$ is the laboratory result. Its output $Y$ is the rapid result.
>
> Compute the [capacity](#def-channel-capacity) of this channel in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Solution 5*.
>
> Dividing each [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of the counts in [Exercise 5](#exr-antigen-test-capacity) by its sum gives the [channel](#def-channel). A positive laboratory result gives a positive rapid result with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $a = 32 / 40$. A negative laboratory result gives one with probability $b = 2 / 187$. Let $\pi$ be the probability that the laboratory result is positive. Then the rapid result is positive with probability $r = \pi a + (1 - \pi) b$.
>
> Let $h$ be the [binary entropy function](#def-binary-entropy). The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$ is ${h\mathopen{}\left(r\right)\mathclose{}}$. The [conditional entropy](entropy.llms.md#def-conditional-entropy) ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$ is $\pi{h\mathopen{}\left(a\right)\mathclose{}} + (1 - \pi) {h\mathopen{}\left(b\right)\mathclose{}}$. [The mutual information is their difference](mutual-information.llms.md#thm-mutual-information-reduction):
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {h\mathopen{}\left(r\right)\mathclose{}} - \pi{h\mathopen{}\left(a\right)\mathclose{}} - (1 - \pi) {h\mathopen{}\left(b\right)\mathclose{}}.
> \tag{30}$$
>
> The function [`optimize()`](https://rdrr.io/r/stats/optimize.html) finds the $\pi$ that makes this largest:
>
> Show code
>
> ``` downlit
> entropy_bits <- function(prob) {
>   -(prob * log2(prob) + (1 - prob) * log2(1 - prob))
> }
> positive_rate <- antigen["positive", ] / colSums(antigen)
> rapid_bits <- function(share) {
>   output_prob <- share * positive_rate[["positive"]] +
>     (1 - share) * positive_rate[["negative"]]
>   entropy_bits(output_prob) -
>     share * entropy_bits(positive_rate[["positive"]]) -
>     (1 - share) * entropy_bits(positive_rate[["negative"]])
> }
> best_share <- optimize(
>   rapid_bits,
>   interval = c(0.001, 0.999),
>   maximum = TRUE
> )
> study_share <- sum(antigen[, "positive"]) / sum(antigen)
> round(unlist(best_share), 3)
> #>   maximum objective 
> #>     0.447     0.576
> ```
>
> The [capacity](#def-channel-capacity) is about 0.58 [bits](entropy.llms.md#def-bit), and $\pi\approx 0.45$ achieves it. [Figure 5](#fig-antigen-test-capacity) marks both numbers with a triangle.
>
> In this study, 18% of the people had a positive laboratory result. At that $\pi$ one rapid result gives about 0.41 bits.
>
> Show code
>
> ``` downlit
> share_grid <- seq(0.001, 0.999, length.out = 400)
> old_par <- par(mar = c(4, 4, 1, 1))
> plot(
>   share_grid,
>   rapid_bits(share_grid),
>   type = "l",
>   lwd = 2.5,
>   las = 1,
>   ylim = c(0, 0.7),
>   xlab = "Probability of a positive laboratory result",
>   ylab = "Mutual information (bits)"
> )
> marked_share <- c(best_share$maximum, study_share)
> mark_color <- c("#0072B2", "#D55E00")
> points(
>   marked_share,
>   rapid_bits(marked_share),
>   pch = c(17, 19),
>   cex = 1.4,
>   col = mark_color
> )
> legend(
>   "topright",
>   legend = c("capacity", "this study"),
>   pch = c(17, 19),
>   col = mark_color,
>   bty = "n"
> )
> par(old_par)
> ```
>
> [![A curve that rises from 0 bits at probability 0 to a peak of about 0.58 bits at probability 0.45, marked with a triangle, and falls back to 0 at probability 1. A dot on the rising side marks the study, at probability 0.18 and about 0.41 bits.](channel-capacity_files/figure-html/fig-antigen-test-capacity-1.png)](channel-capacity_files/figure-html/fig-antigen-test-capacity-1.png "Figure 5: The mutual information of the laboratory result and the rapid result, for each probability of a positive laboratory result.")
>
> Figure 5: The mutual information of the laboratory result and the rapid result, for each probability of a positive laboratory result.

## 3 The noisy-channel coding theorem

> **NOTE:**
>
> **Definition 6 (Channel code)** An $(M, n)$ **channel code** for a [discrete memoryless channel](#def-channel) sends one of $M$ messages, $w \in \{1, \dots, M\}$, in $n$ uses of the channel. It has
>
> - an *encoder*, which assigns each message $w$ to a *codeword* $(x_1(w), \dots, x_n(w))$ of $n$ symbols sent through the channel, and
> - a *decoder*, which sends each list of $n$ outputs to a guess at $w$.
>
> Cover and Thomas ([2006, sec. 7.5](#ref-cover2006elements)) define a channel code the same way.

> **NOTE:**
>
> **Definition 7 (Rate of a channel code)** The **rate** of an $(M, n)$ [channel code](#def-channel-code) is
>
> $$R \stackrel{\text{def}}{=}\frac{\log_2 M}{n} \text{ bits per channel use}. \tag{31}$$
>
> It is a [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) in the general sense of a [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) of two quantities. Cover and Thomas ([2006, sec. 7.5](#ref-cover2006elements)) use the same formula for the rate.

> **NOTE:**
>
> **Definition 8 (Maximal probability of error)**  
>
> For an $(M, n)$ [channel code](#def-channel-code), let $\lambda_{w}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the decoder is wrong when message $w$ is sent. The **maximal probability of error** $\lambda^{\mathopen{}\left(n\right)\mathclose{}}$ of the [channel code](#def-channel-code) is the largest of these $M$ probabilities:
>
> $$\lambda^{\mathopen{}\left(n\right)\mathclose{}} \stackrel{\text{def}}{=}\max_w \lambda_{w}. \tag{32}$$
>
> Cover and Thomas ([2006, sec. 7.5](#ref-cover2006elements)) define the maximal probability of error the same way.

> **NOTE:**
>
> **Example 7 (Sending each bit three times)**  
>
> To send one [bit](entropy.llms.md#def-bit) over the [binary symmetric channel](#def-binary-symmetric-channel) with $\epsilon= 0.1$, send it three times and decode by majority vote. Together these two steps form a $(2, 3)$ [channel code](#def-channel-code), with [rate](#def-code-rate) $R = 1/3$. The decoder is wrong when two or three of the copies are flipped, so the [maximal probability of error](#def-maximal-probability-of-error) is
>
> $$\begin{aligned}
> \lambda^{\mathopen{}\left(3\right)\mathclose{}}
> &= 3 \epsilon^2 (1 - \epsilon) + \epsilon^3 && \text{(two flips, or three)} \\
> &= 3 (0.01)(0.9) + 0.001 && \text{(substitute } \epsilon= 0.1 \text{)} \\
> &= 0.028, && \text{(arithmetic)}
> \end{aligned}
> \tag{33}$$
>
> down from $0.1$ for sending the bit once. Repeating more often lowers the error further, but the rate falls toward $0$ as it does. MacKay ([2003, chap. 1](#ref-mackay2003information)) works through this code.

> **NOTE:**
>
> **Theorem 2 (Noisy-channel coding theorem)** Let $C$ be the [capacity](#def-channel-capacity) of a [discrete memoryless channel](#def-channel).
>
> 1.  For every [rate](#def-code-rate) $R < C$ there is a [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) of $(\lceil 2^{nR} \rceil, n)$ [channel codes](#def-channel-code), for $n = 1, 2, \dots$, whose [maximal probability of error](#def-maximal-probability-of-error) [tends to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$:
>
>     $$\lambda^{\mathopen{}\left(n\right)\mathclose{}} \to 0. \tag{34}$$
>
> 2.  Conversely, any sequence of $(\lceil 2^{nR} \rceil, n)$ codes whose maximal probability of error tends to $0$ has a rate that is at most the capacity:
>
>     $$R \le C. \tag{35}$$

> **NOTE:**
>
> **Example 8 (Two rates for one channel)**  
>
> The [binary symmetric channel](#def-binary-symmetric-channel) of [Example 6](#exm-bsc-capacity) has [capacity](#def-channel-capacity) about $0.531$ [bits](entropy.llms.md#def-bit) per use.
>
> - At [rate](#def-code-rate) $0.5$, part 1 of [Theorem 2](#thm-channel-coding) applies. Long [codes](#def-channel-code) can send $500$ digits in every $1000$ uses, with as small a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a mistake as we like.
> - At rate $0.6$, part 2 applies. No [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of codes has a [maximal probability of error](#def-maximal-probability-of-error) that tends to $0$.
>
> The repetition code of [Example 7](#exm-repetition-code) has rate $1/3$ and is wrong with probability $0.028$. Long enough codes have a smaller probability of a mistake at a larger rate.

> **NOTE:**
>
> **Exercise 6 (Channels that allow a rate of one half)**  
>
> For which crossover [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$ does the [noisy-channel coding theorem](#thm-channel-coding) give [codes](#def-channel-code) of [rate](#def-code-rate) $1/2$ for the [binary symmetric channel](#def-binary-symmetric-channel) whose [maximal probability of error](#def-maximal-probability-of-error) [tends to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$?

> **NOTE:**
>
> *Solution 6*.
>
> Part 1 of [Theorem 2](#thm-channel-coding) needs the [rate](#def-code-rate) to be below the [capacity](#def-channel-capacity) $C$. [The capacity of this channel is](#thm-bsc-capacity) $1 - {h\mathopen{}\left(\epsilon\right)\mathclose{}}$, where $h$ is the [binary entropy function](#def-binary-entropy). So the condition is
>
> $$\frac{1}{2} < 1 - {h\mathopen{}\left(\epsilon\right)\mathclose{}},
> \quad\text{that is,}\quad
> {h\mathopen{}\left(\epsilon\right)\mathclose{}} < \frac{1}{2}.
> \tag{36}$$
>
> The function $h$ rises from $0$ at $\epsilon= 0$ to $1$ at $\epsilon= 1/2$. The function [`uniroot()`](https://rdrr.io/r/stats/uniroot.html) finds where it crosses $1/2$ on the way up:
>
> Show code
>
> ``` downlit
> flip_entropy <- function(prob) {
>   -(prob * log2(prob) + (1 - prob) * log2(1 - prob))
> }
> entropy_gap <- function(prob) flip_entropy(prob) - 0.5
> crossing <- uniroot(entropy_gap, interval = c(0.001, 0.5), tol = 1e-8)
> round(crossing$root, 3)
> #> [1] 0.11
> ```
>
> Swapping $\epsilon$ and $1 - \epsilon$ does not change $h$, so $h$ also crosses $1/2$ near $0.890$ on the way down. [Theorem 2](#thm-channel-coding) therefore gives [codes](#def-channel-code) of rate $1/2$ for $\epsilon$ below about $0.110$ and for $\epsilon$ above about $0.890$, the shaded parts of [Figure 6](#fig-crossover-for-rate-half). Between the two crossings the capacity is below $1/2$, and part 2 rules such codes out.
>
> Show code
>
> ``` downlit
> flip_grid <- seq(0.001, 0.999, length.out = 400)
> old_par <- par(mar = c(4, 4, 1, 1))
> plot(
>   x = NULL,
>   xlim = c(0, 1),
>   ylim = c(0, 1),
>   las = 1,
>   xlab = "Crossover probability",
>   ylab = "Capacity (bits per use)"
> )
> rect(
>   xleft = c(0, 1 - crossing$root),
>   ybottom = 0,
>   xright = c(crossing$root, 1),
>   ytop = 1,
>   col = "#cfe3f2",
>   border = NA
> )
> lines(flip_grid, 1 - flip_entropy(flip_grid), lwd = 2.5, col = "#0072B2")
> abline(h = 0.5, lty = "dashed")
> box()
> par(old_par)
> ```
>
> [![A curve of the capacity against the crossover probability. It falls from 1 at probability 0 to 0 at probability one half, and climbs back to 1. The dashed line at one half meets the curve near 0.11 and 0.89. The regions left of 0.11 and right of 0.89 are shaded.](channel-capacity_files/figure-html/fig-crossover-for-rate-half-1.png)](channel-capacity_files/figure-html/fig-crossover-for-rate-half-1.png "Figure 6: The capacity of the binary symmetric channel. The dashed line is a rate of one half, and the shaded parts are where the capacity is above it.")
>
> Figure 6: The capacity of the binary symmetric channel. The dashed line is a rate of one half, and the shaded parts are where the capacity is above it.

> **NOTE:**
>
> *Remark 4* (Reliable communication at a positive rate). [Example 7](#exm-repetition-code) makes fewer decoding mistakes, at a smaller [rate](#def-code-rate), and repetition alone drives the chance of a mistake to $0$ only as the rate falls to $0$. [Theorem 2](#thm-channel-coding) says that this trade-off is not forced: over the channel of [Example 6](#exm-bsc-capacity), long enough codes send about $0.53$ [bits](entropy.llms.md#def-bit) per channel use with a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of decoding mistakes as small as we like. Above [capacity](channel-capacity.llms.md#def-channel-capacity), no code can.
>
> Shannon ([1948](#ref-shannon1948mathematical)) stated this result and sketched its proof. The [Random codes](random-codes.llms.md) page proves part 1. Cover and Thomas ([2006, sec. 7.7](#ref-cover2006elements)) also prove it by choosing codewords randomly. [Fano’s inequality](fano-inequality.llms.md#sec-fano-channel) gives part 2, as in Cover and Thomas ([2006, sec. 7.9](#ref-cover2006elements)). MacKay ([2003, chap. 9](#ref-mackay2003information) and 10) gives another account.

## Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 7](#ref-cover2006elements)): [channel capacity](channel-capacity.llms.md#def-channel-capacity) and the [channel coding theorem](channel-capacity.llms.md#thm-channel-coding).
> - MacKay ([2003, chap. 9](#ref-mackay2003information)): [channel capacity](channel-capacity.llms.md#def-channel-capacity), with many small examples of a [channel](channel-capacity.llms.md#def-channel).

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Pray, Ian W., Laura Ford, Devlin Cole, et al. 2021. “Performance of an Antigen-Based Test for Asymptomatic and Symptomatic SARS-CoV-2 Testing at Two University Campuses — Wisconsin, September–October 2020.” *MMWR. Morbidity and Mortality Weekly Report* 69 (5152): 1642–47. <https://doi.org/10.15585/mmwr.mm695152a3>.

Shannon, C. E. 1948. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27 (3): 379–423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>.

Back to top
