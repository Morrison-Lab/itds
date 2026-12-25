# Channel capacity

Code

Published

Last modified: 2026-12-24 18:13:32 (PST)

A channel carries symbols from a sender to a receiver, and some of them are corrupted along the way. This page asks how much information a channel can carry, using the [mutual information](mutual-information.llms.md#sec-mutual-information) between what goes in and what comes out.

## 1 Channels

> **NOTE:**
>
> **Definition 1 (Discrete memoryless channel)** A **discrete channel** has a finite *[input](#def-channel) alphabet* $\mathcal{X}$, a finite *output alphabet* $\mathcal{Y}$, and, for each [input](#def-channel) $x \in \mathcal{X}$, a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p(y \mid x)$ on $\mathcal{Y}$: the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the channel outputs $y$ when it is sent $x$. The channel is **memoryless** if, over $n$ uses, each output depends only on the input sent at that use:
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
> A keyboard has three keys, A, B, and C. Half of the time a key prints its own letter, and half of the time it prints the next one, with A after C. The keyboard is a [discrete channel](#def-channel), and [Table 1](#tbl-channel) gives its [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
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
> **Definition 2 (Binary symmetric channel)** The **binary symmetric channel** with *crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)* $\epsilon \in [0, 1]$ is the [discrete memoryless channel](#def-channel) with $\mathcal{X} = \mathcal{Y} = \{0, 1\}$ that flips its [input](#def-channel) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$:
>
> $$p(y \mid x) =
> \begin{cases}
> 1 - \epsilon & \text{if } y = x, \\
> \epsilon & \text{if } y \ne x.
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
> **Definition 3 (Binary erasure channel)** The **binary erasure channel** with *erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)* $\alpha \in [0, 1]$ is the [discrete memoryless channel](#def-channel) with $\mathcal{X} = \{0, 1\}$ and $\mathcal{Y} = \{0, \mathrm{e}, 1\}$ that delivers its [input](#def-channel) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \alpha$ and otherwise outputs the erasure symbol $\mathrm{e}$:
>
> $$p(y \mid x) =
> \begin{cases}
> 1 - \alpha & \text{if } y = x, \\
> \alpha & \text{if } y = \mathrm{e}, \\
> 0 & \text{otherwise}.
> \end{cases}
> \tag{4}$$

> **NOTE:**
>
> **Example 3 (Four digits, one erased)** Send the digits $0110$ through the [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, drawn in [Figure 2](#fig-binary-erasure-channel). The second digit is erased, and the others arrive, with probability
>
> $$0.8 \cdot 0.2 \cdot 0.8 \cdot 0.8 = 0.1024. \tag{5}$$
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
> [![Two dots on the left, the inputs 0 and 1, and three on the right, the outputs 0, e, and 1. Solid arrows from each input to the same output are labeled 0.8. Dashed arrows from both inputs to e are labeled 0.2.](channel-capacity_files/figure-html/binary-erasure-channel-1.svg)](channel-capacity_files/figure-html/binary-erasure-channel-1.svg "Figure 2: The binary erasure channel with erasure probability 0.2.")
>
> Figure 2: The [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$.

> **NOTE:**
>
> *Remark 1* (Erasures are visible). On the [binary erasure channel](#def-binary-erasure-channel) the receiver knows which symbols were lost, but not what they were. On the [binary symmetric channel](#def-binary-symmetric-channel) the receiver cannot tell which symbols were flipped.

## 2 Capacity

> **NOTE:**
>
> **Definition 4 (Channel capacity)** Send one [input](#def-channel) $X$ through a [discrete memoryless channel](#def-channel), and let $Y$ be the output. The [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution) of $(X, Y)$ is $\mathbb{P}(X = x, Y = y) = \mathbb{P}(X = x) \, p(y \mid x)$, so the [mutual information](mutual-information.llms.md#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ depends on the channel and on the input [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). The **capacity** of the channel is the largest mutual information any choice of $X$ achieves:
>
> $$C \stackrel{\text{def}}{=}\max_{\mathbb{P}(X = \cdot)} {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}, \tag{6}$$
>
> where the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) runs over all [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on $\mathcal{X}$ ([Cover and Thomas 2006, chap. 7](#ref-cover2006elements)). With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), $C$ is measured in [bits](entropy.llms.md#def-bit) per channel use.

> **NOTE:**
>
> **Example 4 (The capacity of the sticky keyboard)**  
>
> Press a key on the keyboard of [Example 1](#exm-channel). Given the key, the printed letter is one of two equally likely letters, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $1$ [bit](entropy.llms.md#def-bit). Before the key is known, the entropy of the letter is [at most the logarithm of the number of values](mutual-information.llms.md#thm-entropy-at-most-log-values), $\log_2 3$. By the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction), the mutual information is at most
>
> $$\log_2 3 - 1 \approx 0.585 \text{ bits}. \tag{7}$$
>
> A [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) choice of key makes the three letters equally likely, and reaches this number. So $\log_2 3 - 1$ bits is the [capacity](#def-channel-capacity) of the keyboard.

> **NOTE:**
>
> *Remark 2* (What capacity measures). ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$ ([mutual information as a reduction in entropy](mutual-information.llms.md#thm-mutual-information-reduction)) is the uncertainty about the [input](#def-channel), minus the uncertainty about the input left after seeing the output. So ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ is how much one output tells the receiver about the input, on average, and the [capacity](channel-capacity.llms.md#def-channel-capacity) is that amount when the sender chooses how often to send each input as well as possible.

> **NOTE:**
>
> **Definition 5 (Binary entropy function)** The **binary entropy function** is
>
> $$h(\epsilon) \stackrel{\text{def}}{=}-\epsilon \log_2 \epsilon - (1 - \epsilon) \log_2 (1 - \epsilon) \tag{8}$$
>
> for $0 < \epsilon < 1$, with $h(0) = h(1) \stackrel{\text{def}}{=}0$.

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
> \tag{9}$$
>
> This number is the value of the [binary entropy function](#def-binary-entropy) at $0.25$. Its value at $0.75$ is the same, because exchanging heads and tails only swaps the two terms of the sum.

> **NOTE:**
>
> *Remark 3* (Binary entropy is the entropy of a coin). $h(\epsilon)$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), in [bits](entropy.llms.md#def-bit), of a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) that takes one of two values, one of them with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$. It is $0$ when the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is certain and largest, $1$ [bit](entropy.llms.md#def-bit), at $\epsilon = 1/2$.

> **NOTE:**
>
> **Theorem 1 (Capacity of the binary symmetric channel)** The [binary symmetric channel](#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\epsilon$ has [capacity](channel-capacity.llms.md#def-channel-capacity)
>
> $$C = 1 - h(\epsilon) \text{ bits per channel use}, \tag{10}$$
>
> where $h$ is the [binary entropy function](#def-binary-entropy). A uniform [input](#def-channel) achieves it.

> **NOTE:**
>
> *Proof*. Fix any [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for $X$. By [mutual information as a reduction in entropy](mutual-information.llms.md#thm-mutual-information-reduction),
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{11}$$
>
> Given $X = x$, the output equals $x$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \epsilon$ and differs from it with probability $\epsilon$, so the [entropy of](entropy.llms.md#def-entropy-given-value) $Y$ given $X = x$ is $h(\epsilon)$ for both values of $x$. Averaging over $x$, the [conditional entropy](entropy.llms.md#def-conditional-entropy) is ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = h(\epsilon)$, whatever $X$ is.
>
> $Y$ takes two values, so ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} \le \log_2 2 = 1$ [bit](entropy.llms.md#def-bit) ([Cover and Thomas 2006, sec. 2.6](#ref-cover2006elements)). Therefore
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - h(\epsilon) \\
> &\le 1 - h(\epsilon).
> \end{aligned}
> \tag{12}$$
>
> If $X$ is uniform on $\{0, 1\}$, then
>
> $$\begin{aligned}
> \mathbb{P}(Y = 1)
> &= \mathbb{P}(X = 0) \, \epsilon + \mathbb{P}(X = 1) \, (1 - \epsilon) \\
> &= \tfrac{1}{2} \epsilon + \tfrac{1}{2} (1 - \epsilon) \\
> &= \tfrac{1}{2},
> \end{aligned}
> \tag{13}$$
>
> so ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1$ bit and ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 1 - h(\epsilon)$. This value is attained, so it is the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) $C$.

> **NOTE:**
>
> **Example 6 (A channel that flips one bit in ten)** For a [binary symmetric channel](#def-binary-symmetric-channel) with $\epsilon = 0.1$,
>
> $$\begin{aligned}
> h(0.1)
> &= -0.1 \log_2 0.1 - 0.9 \log_2 0.9 \\
> &\approx 0.332 + 0.137 \\
> &\approx 0.469 \text{ bits},
> \end{aligned}
> \tag{14}$$
>
> so by [Theorem 1](#thm-bsc-capacity) the [capacity](channel-capacity.llms.md#def-channel-capacity) is
>
> $$C \approx 1 - 0.469 = 0.531 \text{ bits per channel use}. \tag{15}$$
>
> Each use carries one [bit](entropy.llms.md#def-bit), but on average only about half a bit of it gets through. At $\epsilon = 1/2$, $h(1/2) = 1$ and $C = 0$: the output is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the [input](#def-channel). At $\epsilon = 1$, $C = 1$ again, since the receiver can flip every bit back.
>
> [Figure 3](#fig-bsc-capacity) shows the capacity at every crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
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
> [![Line chart of capacity in bits per use against the crossover probability from 0 to 1. The curve is a symmetric valley. It starts at 1, falls to 0 at one half, and climbs back to 1. A dot marks about 0.53 bits at a crossover probability of 0.1.](channel-capacity_files/figure-html/bsc-capacity-figure-1.svg)](channel-capacity_files/figure-html/bsc-capacity-figure-1.svg "Figure 3: Capacity of the binary symmetric channel, with a dot at the channel of this example.")
>
> Figure 3: [Capacity](#def-channel-capacity) of the [binary symmetric channel](#def-binary-symmetric-channel), with a dot at the channel of this example.

> **NOTE:**
>
> **Exercise 1 (Capacity of the binary erasure channel)** Send $X$ through the [binary erasure channel](#def-binary-erasure-channel) with erasure [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\alpha$, where $0 < \alpha < 1$, and write $\pi \stackrel{\text{def}}{=}\mathbb{P}(X = 1)$. Let $E$ be $1$ if the output $Y$ is the erasure symbol $\mathrm{e}$, and $0$ otherwise. Use base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) and the [binary entropy function](#def-binary-entropy) $h$.
>
> 1.  Show that ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = h(\alpha)$.
>
> 2.  $E$ is a function of $Y$. Use the [chain rule for entropy](entropy.llms.md#thm-entropy-chain-rule), expanded in both orders, to show that ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid E\right)\mathclose{}}$.
>
> 3.  Show that ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = h(\alpha) + (1 - \alpha) \, h(\pi)$.
>
> 4.  Conclude that the [capacity](channel-capacity.llms.md#def-channel-capacity) is $C = 1 - \alpha$ [bits](entropy.llms.md#def-bit) per channel use.

> **NOTE:**
>
> *Solution 1*.
>
> 1.  Given $X = x$, the output is $x$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \alpha$ and $\mathrm{e}$ with probability $\alpha$, so ${\mathbb{H}\mathopen{}\left(Y \mid X = x\right)\mathclose{}} = h(\alpha)$ for both values of $x$, and averaging over $x$ gives ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = h(\alpha)$.
>
> 2.  The chain rule gives
>
>     $${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(E \mid Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y, E\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid E\right)\mathclose{}}. \tag{16}$$
>
>     Each value $y$ of $Y$ fixes $E$, so ${\mathbb{H}\mathopen{}\left(E \mid Y = y\right)\mathclose{}} = 0$ for every $y$, and ${\mathbb{H}\mathopen{}\left(E \mid Y\right)\mathclose{}} = 0$. Hence ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid E\right)\mathclose{}}$.
>
> 3.  The channel erases with probability $\alpha$ whatever the [input](#def-channel), so $E$ is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $X$ and ${\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} = h(\alpha)$. Given $E = 1$, $Y = \mathrm{e}$ for certain, so ${\mathbb{H}\mathopen{}\left(Y \mid E = 1\right)\mathclose{}} = 0$. Given $E = 0$, $Y = X$, and since $E$ is independent of $X$, $\mathbb{P}(Y = 1 \mid E = 0) = \mathbb{P}(X = 1) = \pi$, so ${\mathbb{H}\mathopen{}\left(Y \mid E = 0\right)\mathclose{}} = h(\pi)$. Therefore
>
>     $$\begin{aligned}
>     {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
>     &= {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} + \mathbb{P}(E = 1) \, {\mathbb{H}\mathopen{}\left(Y \mid E = 1\right)\mathclose{}} + \mathbb{P}(E = 0) \, {\mathbb{H}\mathopen{}\left(Y \mid E = 0\right)\mathclose{}} \\
>     &= h(\alpha) + \alpha \cdot 0 + (1 - \alpha) \, h(\pi) \\
>     &= h(\alpha) + (1 - \alpha) \, h(\pi).
>     \end{aligned}
>     \tag{17}$$
>
> 4.  Combining parts 1 and 3,
>
>     $$\begin{aligned}
>     {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
>     &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \\
>     &= h(\alpha) + (1 - \alpha) \, h(\pi) - h(\alpha) \\
>     &= (1 - \alpha) \, h(\pi).
>     \end{aligned}
>     \tag{18}$$
>
>     Since $h(\pi) \le 1$, with equality at $\pi = 1/2$, the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over input [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) is $C = 1 - \alpha$. The receiver loses a share $\alpha$ of the [bits](entropy.llms.md#def-bit) and learns the rest exactly; Cover and Thomas ([2006, sec. 7.1](#ref-cover2006elements)) reach the same [capacity](channel-capacity.llms.md#def-channel-capacity).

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
> $$R \stackrel{\text{def}}{=}\frac{\log_2 M}{n} \text{ bits per channel use}. \tag{19}$$
>
> It is a [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) in the general sense of a [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) of two quantities. Cover and Thomas ([2006, sec. 7.5](#ref-cover2006elements)) use the same formula for the rate.

> **NOTE:**
>
> **Definition 8 (Maximal probability of error)** The **maximal probability of error** $\lambda^{(n)}$ of an $(M, n)$ [channel code](#def-channel-code) is the largest, over messages $w$, of the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the decoder’s guess is wrong when $w$ is sent. Cover and Thomas ([2006, sec. 7.5](#ref-cover2006elements)) define the maximal probability of error the same way.

> **NOTE:**
>
> **Example 7 (Sending each bit three times)**  
>
> To send one [bit](entropy.llms.md#def-bit) over the [binary symmetric channel](#def-binary-symmetric-channel) with $\epsilon = 0.1$, send it three times and decode by majority vote. Together these two steps form a $(2, 3)$ [channel code](#def-channel-code), with [rate](#def-code-rate) $R = 1/3$. The decoder is wrong when two or three of the copies are flipped, so the [maximal probability of error](#def-maximal-probability-of-error) is
>
> $$\begin{aligned}
> \lambda^{(3)}
> &= 3 \epsilon^2 (1 - \epsilon) + \epsilon^3 \\
> &= 3 (0.01)(0.9) + 0.001 \\
> &= 0.028,
> \end{aligned}
> \tag{20}$$
>
> down from $0.1$ for sending the bit once. Repeating more often lowers the error further, but the rate falls toward $0$ as it does. MacKay ([2003, chap. 1](#ref-mackay2003information)) works through this code.

> **NOTE:**
>
> **Theorem 2 (Noisy-channel coding theorem)** Let $C$ be the [capacity](#def-channel-capacity) of a [discrete memoryless channel](#def-channel).
>
> 1.  For every [rate](#def-code-rate) $R < C$ there is a [sequence](https://morrison-lab.github.io/mcs/chapters/induction.html#def-sequence) of $(\lceil 2^{nR} \rceil, n)$ [channel codes](#def-channel-code), for $n = 1, 2, \dots$, whose [maximal probability of error](#def-maximal-probability-of-error) $\lambda^{(n)}$ tends to $0$.
>
> 2.  Conversely, any sequence of $(\lceil 2^{nR} \rceil, n)$ codes with $\lambda^{(n)} \to 0$ has $R \le C$.

> **NOTE:**
>
> **Example 8 (Two rates for one channel)**  
>
> The [binary symmetric channel](#def-binary-symmetric-channel) of [Example 6](#exm-bsc-capacity) has [capacity](#def-channel-capacity) about $0.531$ [bits](entropy.llms.md#def-bit) per use.
>
> - At [rate](#def-code-rate) $0.5$, part 1 of [Theorem 2](#thm-channel-coding) applies. Long [codes](#def-channel-code) can send $500$ digits in every $1000$ uses, with as small a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a mistake as we like.
> - At rate $0.6$, part 2 applies. No [sequence](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence) of codes has a [maximal probability of error](#def-maximal-probability-of-error) that tends to $0$.
>
> The repetition code of [Example 7](#exm-repetition-code) has rate $1/3$ and is wrong with probability $0.028$. Long enough codes have a smaller probability of a mistake at a larger rate.

> **NOTE:**
>
> *Remark 4* (Reliable communication at a positive rate). [Example 7](#exm-repetition-code) makes fewer decoding mistakes, at a smaller [rate](#def-code-rate), and repetition alone drives the chance of a mistake to $0$ only as the rate falls to $0$. [Theorem 2](#thm-channel-coding) says that this trade-off is not forced: over the channel of [Example 6](#exm-bsc-capacity), long enough codes send about $0.53$ [bits](entropy.llms.md#def-bit) per channel use with a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of decoding mistakes as small as we like. Above [capacity](channel-capacity.llms.md#def-channel-capacity), no code can.
>
> Shannon ([1948](#ref-shannon1948mathematical)) stated this result and sketched its proof. The [Random codes](random-codes.llms.md) page proves part 1. Cover and Thomas ([2006, sec. 7.7](#ref-cover2006elements)) also prove it by choosing codewords randomly. [Fano’s inequality](fano-inequality.llms.md#sec-fano-channel) gives part 2, as in Cover and Thomas ([2006, sec. 7.9](#ref-cover2006elements)). MacKay ([2003, chap. 9](#ref-mackay2003information) and 10) gives another account.

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Shannon, C. E. 1948. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27 (3): 379–423. <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x>.

Back to top
