# Lossy compression

Code

Published

Last modified: 2027-01-01 02:02:51 (PST)

Photos, songs, and videos are stored as copies that are close to the original, not equal to it. A copy without mistakes needs at least the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), as the [source coding theorem](source-coding.llms.md#thm-source-coding) shows. Rough copies need fewer [bits](entropy.llms.md#def-bit), and [mutual information](mutual-information.llms.md#def-mutual-information) says how many.

# 1 Scoring a copy

> **NOTE:**
>
> **Definition 1 (Distortion measure)**  
>
> A **distortion measure** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $d$ that gives a nonnegative number to each [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x$ and each copy $\hat{x}$ of it:
>
> $$d(x, \hat{x}) \ge 0. \tag{1}$$
>
> It says how bad the copy $\hat{x}$ is when the true value is $x$ ([Cover and Thomas 2006, chap. 10](#ref-cover2006elements)).

> **NOTE:**
>
> **Example 1 (Two ways to score a copy)**  
>
> A pixel has brightness $x = 7$, and the compressed picture shows $\hat{x} = 5$. The [squared error](https://morrison-lab.github.io/pds/loss-risk.html#def-squared-error-loss) is $d(7, 5) = (7 - 5)^2 = 4$. A [distortion measure](#def-distortion-measure) that asks only whether the copy is right gives $d(7, 5) = 1$.

> **NOTE:**
>
> **Definition 2 (Hamming distortion)**  
>
> The **Hamming distortion** is the [distortion measure](#def-distortion-measure) that is $1$ when the copy is wrong and $0$ when it is right:
>
> $$d(x, \hat{x}) \stackrel{\text{def}}{=}{\mathbb{1}\mathopen{}\left(\hat{x} \ne x\right)\mathclose{}}. \tag{2}$$
>
> Its [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the copy is wrong. Summed over the digits of two lists, it is their [Hamming distance](error-correcting-codes.llms.md#def-hamming-distance).

> **NOTE:**
>
> **Example 2 (Keeping one digit of every three)**  
>
> A file holds [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits. Split it into groups of three, and store only the digit that most of the group share. Each group is one of eight equally likely lists. The lists $000$ and $111$ are copied without a mistake. Each of the other six gets one wrong digit. The mean [Hamming distortion](#def-hamming-distortion) per digit is a third of the mean number of wrong digits:
>
> $$\frac{1}{3} \cdot \frac{6}{8} = 0.25. \tag{3}$$
>
> The stored file is a third as long.

# 2 The rate-distortion function

> **NOTE:**
>
> **Definition 3 (Rate-distortion function)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $d$ be a [distortion measure](#def-distortion-measure). The **rate-distortion function** at $D$ is the least [mutual information](mutual-information.llms.md#def-mutual-information) between $X$ and a copy $\hat{X}$ whose [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) distortion is at most $D$:
>
> $$R(D) \stackrel{\text{def}}{=}\min_{{\mathbb{E}\mathopen{}\left[d(X, \hat{X})\right]\mathclose{}} \le D} {\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}}. \tag{4}$$
>
> The [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) runs over the [conditional probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) of $\hat{X}$ given $X$, on a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of possible copies ([Cover and Thomas 2006, chap. 10](#ref-cover2006elements)). $R(D)$ is defined when some copy meets the condition.

> **NOTE:**
>
> **Example 3 (No digits wrong, or half of them)**  
>
> Let $X$ be a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digit, with the [Hamming distortion](#def-hamming-distortion). At $D = 0$ the copy has to equal the digit, so the [rate-distortion function](#def-rate-distortion-function) there is the whole [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the digit:
>
> $$R(0) = {\mathbb{I}\mathopen{}\left(X ; X\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 1 \text{ bit}. \tag{5}$$
>
> At $D = 1/2$ the copy $\hat{X} = 0$ is allowed, because it is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$. A constant says nothing about the digit, so $R(1/2) = 0$.

> **NOTE:**
>
> **Theorem 1 (A binary copy with mistakes needs fewer bits by the entropy of the mistakes)**  
>
> Let $X$ be a [Bernoulli](https://morrison-lab.github.io/pds/distributions.html#def-bernoulli) variable that is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p \le 1/2$, and let the copy also be $0$ or $1$, with the [Hamming distortion](#def-hamming-distortion). For an allowed distortion $D$ from $0$ to $p$, the [rate-distortion function](#def-rate-distortion-function) is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ minus the entropy of a digit that is $1$ with probability $D$, in [bits](entropy.llms.md#def-bit):
>
> $$R(D) = {h\mathopen{}\left(p\right)\mathclose{}} - {h\mathopen{}\left(D\right)\mathclose{}}. \tag{6}$$
>
> For $D \ge p$ it is $0$. Here $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy).

> **NOTE:**
>
> *Proof*. **When** $D$ is at least $p$. The copy that is always $0$ is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p$, and it carries no [information](mutual-information.llms.md#def-mutual-information) about $X$. So let $D < p$.
>
> **No copy needs less.** Let $\hat{X}$ be wrong with probability $q$ at most $D$, and let $E$ be $1$ when $\hat{X}$ is wrong and $0$ otherwise. Given $\hat{X}$, either of $X$ and $E$ determines the other, so they have the same [conditional entropy](entropy.llms.md#def-conditional-entropy):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid\hat{X}\right)\mathclose{}} && \text{(information as a reduction in entropy)} \\
> &= {h\mathopen{}\left(p\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(E \mid\hat{X}\right)\mathclose{}} && \text{(the same uncertainty)} \\
> &\ge {h\mathopen{}\left(p\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} && \text{(conditioning reduces entropy)} \\
> &= {h\mathopen{}\left(p\right)\mathclose{}} - {h\mathopen{}\left(q\right)\mathclose{}} && \text{(probability of a mistake)} \\
> &\ge {h\mathopen{}\left(p\right)\mathclose{}} - {h\mathopen{}\left(D\right)\mathclose{}}. && \text{(} h\text{ grows up to } 1/2 \text{)}
> \end{aligned}
> \tag{7}$$
>
> The first step is the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction), and the third is because [conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy).
>
> **Some copy needs no more.** Run a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) backward: draw $\hat{X}$ first, with probability $r$ of being $1$, and let $X$ be $\hat{X}$ with its digit flipped with probability $D$, whatever $\hat{X}$ is. Then $X$ is $1$ with probability $r (1 - D) + (1 - r) D$, which is $p$ when
>
> $$r = \frac{p - D}{1 - 2D}. \tag{8}$$
>
> This $r$ is a probability, because $D < p$ and $p \le 1/2$. The mistakes are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the copy, so knowing the copy leaves their entropy unchanged:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(E \mid\hat{X}\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(E\right)\mathclose{}} && \text{(independence)} \\
> &= {h\mathopen{}\left(D\right)\mathclose{}}. && \text{(probability of a mistake)}
> \end{aligned}
> \tag{9}$$
>
> So every step of [Equation 7](#eq-binary-rate-distortion-lower) is an equality.

> **NOTE:**
>
> **Example 4 (Copying a quarter of the digits wrong)**  
>
> The rule of [Example 2](#exm-hamming-distortion) stores $1/3$ of a [bit](entropy.llms.md#def-bit) per digit, and gets a quarter of the digits wrong. For [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) digits, [Theorem 1](#thm-binary-rate-distortion) gives
>
> $$R(0.25) = 1 - {h\mathopen{}\left(0.25\right)\mathclose{}} \approx 0.189 \tag{10}$$
>
> bits per digit. [Figure 1](#fig-binary-rate-distortion) shows the whole curve.
>
> Show code
>
> ``` downlit
> binary_entropy <- function(prob) {
>   ifelse(
>     prob %in% c(0, 1),
>     yes = 0,
>     no = -prob * log2(prob) - (1 - prob) * log2(1 - prob)
>   )
> }
> binary_rate <- function(distortion, prob) {
>   ifelse(
>     distortion < prob,
>     yes = binary_entropy(prob) - binary_entropy(distortion),
>     no = 0
>   )
> }
> distortions <- seq(0, 0.5, by = 0.002)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = distortions,
>   y = binary_rate(distortions, prob = 0.5),
>   type = "l",
>   lwd = 2.5,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   bty = "l",
>   xlab = "Allowed share of wrong digits",
>   ylab = "Bits per digit"
> )
> skewed_rate <- binary_rate(distortions, prob = 0.2)
> lines(x = distortions, y = skewed_rate, lwd = 2.5, lty = 2, col = "#D55E00")
> points(x = 0.25, y = 1 / 3, pch = 19, cex = 1.2)
> text(x = 0.25, y = 1 / 3, labels = "majority of three", pos = 4)
> legend(
>   x = "topright",
>   bty = "n",
>   lwd = 2.5,
>   lty = 1:2,
>   col = c("#0072B2", "#D55E00"),
>   legend = c("uniform digits", "1 with probability 0.2")
> )
> par(old_par)
> ```
>
> [![Two falling curves of bits per digit against the allowed share of wrong digits, from 0 to 0.5. The curve for uniform digits starts at 1, falls steeply at first, and reaches 0 at 0.5. The curve for digits that are 1 with probability 0.2 starts at about 0.72 and reaches 0 at 0.2. A point labeled majority of three is at 0.25 and one third, above the curve for uniform digits.](lossy-compression_files/figure-html/binary-rate-distortion-1.svg)](lossy-compression_files/figure-html/binary-rate-distortion-1.svg "Figure 1: The rate-distortion function of a binary digit with the Hamming distortion.")
>
> Figure 1: The [rate-distortion function](#def-rate-distortion-function) of a binary digit with the [Hamming distortion](#def-hamming-distortion).
>
> Allowing a few mistakes saves a lot: the curves fall fastest near $0$.

# 3 A limit for every code

> **NOTE:**
>
> **Definition 4 (Lossy code)**  
>
> An $(M, n)$ **lossy code** replaces each list of $n$ values by one of $M$ lists of $n$ copies. Storing which of the $M$ lists was used takes $\log_2 M$ [bits](entropy.llms.md#def-bit) with a fixed length, rounded up.

> **NOTE:**
>
> **Example 5 (One digit in place of three)**  
>
> The copies in [Example 2](#exm-hamming-distortion) come from a [lossy code](#def-lossy-code). Every list of $n = 3$ binary digits is replaced by $000$ or by $111$, whichever repeats the digit that most of the three share. There are $M = 2$ lists of copies, so it is a $(2, 3)$ lossy code. Storing which list was used takes $\log_2 2 = 1$ [bit](entropy.llms.md#def-bit).

> **NOTE:**
>
> **Definition 5 (Expected distortion of a lossy code)**  
>
> Let a [lossy code](#def-lossy-code) replace the [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) values $X_1, \ldots, X_n$ by the copies $\hat{X}_1, \ldots, \hat{X}_n$, and let $d$ be a [distortion measure](#def-distortion-measure). The **expected distortion** of the lossy code is the average over the positions of the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $d$:
>
> $$D \stackrel{\text{def}}{=}\frac{1}{n}\sum_{j=1}^{n} {\mathbb{E}\mathopen{}\left[d(X_j, \hat{X}_j)\right]\mathclose{}}. \tag{11}$$

> **NOTE:**
>
> **Example 6 (Each position is wrong a quarter of the time)**  
>
> Use the [code](#def-lossy-code) of [Example 5](#exm-lossy-code) on [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits, with the [Hamming distortion](#def-hamming-distortion). A position is wrong when its digit differs from the other two digits of its group. Two of the eight possible groups differ there, so each position is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2/8$. The [expected distortion](#def-lossy-code-distortion) of the code is the average over its three positions:
>
> $$\frac{1}{3} \mathopen{}\left(\frac{2}{8} + \frac{2}{8} + \frac{2}{8}\right)\mathclose{} = 0.25. \tag{12}$$

> **NOTE:**
>
> **Lemma 1 (The rate-distortion function is convex)**  
>
> The [rate-distortion function](#def-rate-distortion-function) $R$ of $X$ with a [distortion measure](#def-distortion-measure) $d$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). For allowed distortions $D_1, \ldots, D_m$ at which $R$ is defined, and for numbers $w_1, \ldots, w_m$ in $[0, 1]$ that add up to $1$:
>
> $$R\mathopen{}\left(\sum_{j=1}^{m} w_j D_j\right)\mathclose{} \le \sum_{j=1}^{m} w_j R(D_j). \tag{13}$$

> **NOTE:**
>
> *Proof*. For each $j$, choose a way to copy $X$ that attains the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) $R(D_j)$. Draw $J$ [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $X$, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $w_j$ for each value $j$. When $J = j$, make the copy $\hat{X}$ in the $j$th way. Its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) distortion is at most $\sum_{j=1}^{m} w_j D_j$, so
>
> $$\begin{aligned}
> R\mathopen{}\left(\sum_{j=1}^{m} w_j D_j\right)\mathclose{}
> &\le {\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}} && \text{(the copy is allowed)} \\
> &\le {\mathbb{I}\mathopen{}\left(X ; \hat{X}, J\right)\mathclose{}} && \text{(}J\text{ cannot remove information)} \\
> &= {\mathbb{I}\mathopen{}\left(X ; J\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(X ; \hat{X} \mid J\right)\mathclose{}} && \text{(chain rule)} \\
> &= 0 + \sum_{j=1}^{m} w_j R(D_j). && \text{(choice of } J \text{ and of the copies)}
> \end{aligned}
> \tag{14}$$
>
> The second and third lines use the [chain rule for mutual information](chain-rules.llms.md#thm-mutual-information-chain-rule) and the fact that [conditional mutual information](chain-rules.llms.md#def-conditional-mutual-information) is [never negative](chain-rules.llms.md#thm-conditional-mutual-information-nonnegative). With $m = 2$, [Equation 13](#eq-rate-distortion-convex) says that $R$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function).

> **NOTE:**
>
> **Example 7 (Keeping every second digit)**  
>
> Store every second digit of a list of [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits, and [guess](fano-inequality.llms.md#def-guess) the others. The stored positions have mean [Hamming distortion](#def-hamming-distortion) $D_1 = 0$ and need $R(0) = 1$ [bit](entropy.llms.md#def-bit) each. The guessed positions have $D_2 = 1/2$ and need $R(1/2) = 0$ bits. Together they use half a bit per digit, and a quarter of the digits are wrong. Spreading the same number of mistakes evenly needs far less:
>
> $$R(1/4) \approx 0.189 \le 0.5 = \frac{R(0) + R(1/2)}{2}. \tag{15}$$

> **NOTE:**
>
> **Theorem 2 (No lossy code beats the rate-distortion function)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) copies of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), and let $d$ be a [distortion measure](#def-distortion-measure) for copies from a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set). Let $R$ be the [rate-distortion function](#def-rate-distortion-function) of $X$ with this $d$ and these copies. If an $(M, n)$ [lossy code](#def-lossy-code) takes its copies from the same set and has [expected distortion](#def-lossy-code-distortion) at most $D$, then the [bits](entropy.llms.md#def-bit) it uses are at least $n$ times $R(D)$:
>
> $$\log_2 M \ge n R(D). \tag{16}$$

> **NOTE:**
>
> *Proof*. Let $\hat{X}_1, \ldots, \hat{X}_n$ be the copies, and let $D_j \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[d(X_j, \hat{X}_j)\right]\mathclose{}}$.
>
> **The size of the [code](#def-lossy-code).** The code has $M$ lists of copies to choose from. So the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the list that it uses is [at most the logarithm of that number](mutual-information.llms.md#thm-entropy-at-most-log-values):
>
> $$\begin{aligned}
> \log_2 M
> &\ge {\mathbb{H}\mathopen{}\left(\hat{X}_1, \ldots, \hat{X}_n\right)\mathclose{}} \\
> &\ge {\mathbb{I}\mathopen{}\left(X_1, \ldots, X_n ; \hat{X}_1, \ldots, \hat{X}_n\right)\mathclose{}}.
> \end{aligned}
> \tag{17}$$
>
> The second line holds because [mutual information](mutual-information.llms.md#def-mutual-information) is the entropy minus a [conditional entropy](entropy.llms.md#def-conditional-entropy), which is never negative.
>
> **One position at a time.** Expand both entropies of $X_1, \ldots, X_n$ with the [chain rule for entropy](chain-rules.llms.md#thm-entropy-chain-rule-n). The $X_j$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so in the first one the earlier positions change nothing:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X_1, \ldots, X_n ; \hat{X}_1, \ldots, \hat{X}_n\right)\mathclose{}}
> &= \sum_{j=1}^n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X_j\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_j \mid\hat{X}_1, \ldots, \hat{X}_n, X_1, \ldots, X_{j-1}\right)\mathclose{}}\right)\mathclose{} \\
> &\ge \sum_{j=1}^n\mathopen{}\left({\mathbb{H}\mathopen{}\left(X_j\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X_j \mid\hat{X}_j\right)\mathclose{}}\right)\mathclose{} \\
> &= \sum_{j=1}^n{\mathbb{I}\mathopen{}\left(X_j ; \hat{X}_j\right)\mathclose{}}.
> \end{aligned}
> \tag{18}$$
>
> The second line is because [conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy).
>
> **The distortions.** The copy $\hat{X}_j$ is one of those that [Definition 3](#def-rate-distortion-function) compares at $D_j$:
>
> $${\mathbb{I}\mathopen{}\left(X_j ; \hat{X}_j\right)\mathclose{}} \ge R(D_j). \tag{19}$$
>
> Adding up over the positions gives
>
> $$\begin{aligned}
> \log_2 M
> &\ge \sum_{j=1}^nR(D_j) \\
> &\ge n R\mathopen{}\left(\frac{1}{n} \sum_{j=1}^nD_j\right)\mathclose{} && \text{(the lemma)} \\
> &\ge n R(D),
> \end{aligned}
> \tag{20}$$
>
> where the second line is [Lemma 1](#lem-rate-distortion-convex) with every $w_j = 1/n$. The last line holds because the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the $D_j$ is at most $D$, and a larger allowed distortion never raises the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum).

> **NOTE:**
>
> **Example 8 (A million digits with 11 in 100 wrong)**  
>
> A file holds a million [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits, and a copy may get $11\%$ of them wrong on average. By [Theorem 2](#thm-lossy-code-size) and [Theorem 1](#thm-binary-rate-distortion), every [lossy code](#def-lossy-code) for the job needs at least
>
> $$10^6 \, \mathopen{}\left(1 - {h\mathopen{}\left(0.11\right)\mathclose{}}\right)\mathclose{} \approx 500{,}084 \tag{21}$$
>
> [bits](entropy.llms.md#def-bit), where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). So a copy that gets $11\%$ of the digits wrong can save at most half of the file.

# 4 Codes that reach the limit

> **NOTE:**
>
> **Lemma 2 (Some lossy code does at least as well as a random one)**  
>
> Let $X_1, \ldots, X_n$ be [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) copies of a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization). Choose a way to copy $X$, and let $\hat{X}_j$ copy $X_j$ in that way, separately for each $j$. Let the [distortion measure](#def-distortion-measure) $d$ be at most $d_{\max}$, and let $i$ be the [information density](random-codes.llms.md#def-information-density) of the copy as an output of the [channel](channel-capacity.llms.md#def-channel) that takes $X$ to $\hat{X}$. [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $D \ge 0$ and $t$, let $\delta$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a large distortion or a large information density:
>
> $$\delta \stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(\frac{1}{n} \sum_{j=1}^nd(X_j, \hat{X}_j) > D \text{ or } \sum_{j=1}^ni(X_j; \hat{X}_j) > t\right)\mathclose{}}. \tag{22}$$
>
> Then for every [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) $M$ some $(M, n)$ [lossy code](#def-lossy-code) has [expected distortion](#def-lossy-code-distortion) at most
>
> $$D + d_{\max} \mathopen{}\left(\delta + {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t}\right\}\mathclose{}}\right)\mathclose{}. \tag{23}$$

> **NOTE:**
>
> *Proof*. **The [code](#def-lossy-code).** Draw $M$ lists of $n$ copies. They are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of each other and of the $X_j$, each with the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) as $(\hat{X}_1, \ldots, \hat{X}_n)$. Replace a list of [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x = (x_1, \ldots, x_n)$ by the first drawn list whose average distortion from $x$ is at most $D$, or by the first list of all if there is none.
>
> **One drawn list.** Fix a list $x$ of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $G$ hold the lists of copies $\hat{x}$ that $(\hat{X}_1, \ldots, \hat{X}_n)$ can equal, whose average distortion from $x$ is at most $D$, and whose sum $\sum_{j=1}^ni(x_j; \hat{x}_j)$ is at most $t$. Each [information density](random-codes.llms.md#def-information-density) is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio), and the positions are independent, so for each $\hat{x}$ in $G$
>
> $$\frac{\mathbb{P}(\hat{X} = \hat{x} \mid X = x)}{\mathbb{P}(\hat{X} = \hat{x})} \le 2^t, \tag{24}$$
>
> where $X$ and $\hat{X}$ stand for the whole lists. Let $p_x$ be the probability that $\hat{X}$ is in $G$ given $X = x$. Summing over $G$, a drawn list is in $G$ with probability at least $2^{-t} p_x$. So $2^{-t} p_x$ is at most $1$ as well.
>
> **All the drawn lists.** The $M$ lists are independent, so the probability that none is in $G$ is at most
>
> $$\begin{aligned}
> \mathopen{}\left(1 - 2^{-t} p_x\right)\mathclose{}^M
> &\le {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t} p_x\right\}\mathclose{}} && \text{(} 1 - u \le \text{e}^{-u} \text{)} \\
> &\le 1 - p_x + p_x {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t}\right\}\mathclose{}} && \text{(convexity)} \\
> &\le 1 - p_x + {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t}\right\}\mathclose{}}.
> \end{aligned}
> \tag{25}$$
>
> The second line holds because a [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) curve lies under its [chords](https://morrison-lab.github.io/mds/algebra-convexity.html#def-chord): it compares $u \mapsto {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t} u\right\}\mathclose{}}$ with its chord from $u = 0$ to $u = 1$.
>
> **One code.** Average over $x$. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $1 - p_x$ is $\delta$, so the probability that no drawn list is good enough is at most $\delta + {\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t}\right\}\mathclose{}}$. The average distortion is at most $D$ when some list is good enough, and at most $d_{\max}$ always. Because $D$ is not negative, its mean is at most [Equation 23](#eq-random-lossy-code). The mean distortion is an average over the [random](https://morrison-lab.github.io/pds/notation.html#def-random) codes, so at least one code is no worse.

> **NOTE:**
>
> **Example 9 (Copying 2000 digits with 1200 bits)**  
>
> Take $n = 2000$ [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits, with the [Hamming distortion](#def-hamming-distortion), so $d_{\max} = 1$. Copy each digit wrongly with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.11$. Use [Lemma 2](#lem-random-lossy-code) with these choices:
>
> $$\begin{aligned}
> D &= 0.13, \\
> t &= 1120, \\
> M &= 2^{1200}.
> \end{aligned}
> \tag{26}$$
>
> When $k$ digits are wrong, the average distortion is $k / 2000$, and the [information densities](random-codes.llms.md#def-information-density) add up to $(2000 - k) \log_2 1.78 + k \log_2 0.22$. The average distortion is more than $0.13$ when $k$ is more than $260$, and the sum is more than $1120$ when $k$ is less than $181$. The number $k$ is [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial), and it is that large or that small with probability $\delta \approx 0.0042$. The other term is ${\operatorname{exp}\mathopen{}\left\{-2^{80}\right\}\mathclose{}}$, which is negligible. So some [lossy code](#def-lossy-code) stores the digits in $1200$ [bits](entropy.llms.md#def-bit) with at most this share wrong on average:
>
> $$0.13 + \delta \approx 0.1342. \tag{27}$$
>
> By [Theorem 2](#thm-lossy-code-size), every [code](#def-lossy-code) with that share of mistakes needs at least $2000 \, R(0.1342) \approx 862$ bits, where $R$ is the [rate-distortion function](#def-rate-distortion-function).

> **NOTE:**
>
> **Theorem 3 (Some long lossy code is as close as we like to the rate-distortion function)**  
>
> Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), with a [distortion measure](#def-distortion-measure) and a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of possible copies, and let $R$ be its [rate-distortion function](#def-rate-distortion-function), defined at $D$. Let $\varepsilon$ be a positive number. When $n$ is large enough, some $(M, n)$ [lossy code](#def-lossy-code) for [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) copies of $X$ has [expected distortion](#def-lossy-code-distortion) at most $D + \varepsilon$ and uses at most $\varepsilon$ [bits](entropy.llms.md#def-bit) per copy more than the rate-distortion function:
>
> $$\log_2 M \le n \mathopen{}\left(R(D) + \varepsilon\right)\mathclose{}. \tag{28}$$

> **NOTE:**
>
> *Proof*. Choose a way to copy $X$ that attains the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) $R(D)$, and let $\hat{X}$ be the copy. Use it in [Lemma 2](#lem-random-lossy-code) with allowed distortion $D + \varepsilon/2$ and with
>
> $$\begin{aligned}
> t &= n \mathopen{}\left(R(D) + \varepsilon/3\right)\mathclose{}, \\
> M &= \mathopen{}\left\lfloor 2^{n (R(D) + \varepsilon)}\right\rfloor\mathclose{}.
> \end{aligned}
> \tag{29}$$
>
> Two terms have to shrink to $0$ as $n$ grows.
>
> **The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)** $\delta$. The $d(X_j, \hat{X}_j)$ are [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) at most $D$, and the [information densities](random-codes.llms.md#def-information-density) are IID with [mean](random-codes.llms.md#prp-mean-information-density) ${\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}} = R(D)$. By the [weak law of large numbers](https://morrison-lab.github.io/pds/limit-theorems.html#thm-wlln), the average distortion exceeds $D + \varepsilon/2$, or the average information density exceeds $R(D) + \varepsilon/3$, with a probability that tends to $0$.
>
> **The [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) term.** Rounding down takes off less than $1$, and $2^{-t}$ is at most $1$:
>
> $$\begin{aligned}
> M \, 2^{-t}
> &\ge \mathopen{}\left(2^{n (R(D) + \varepsilon)} - 1\right)\mathclose{} \, 2^{-n (R(D) + \varepsilon/3)} \\
> &\ge 2^{2 n \varepsilon/ 3} - 1.
> \end{aligned}
> \tag{30}$$
>
> The last line grows past every number, so ${\operatorname{exp}\mathopen{}\left\{-M \, 2^{-t}\right\}\mathclose{}}$ tends to $0$.
>
> The distortion in [Equation 23](#eq-random-lossy-code) is then below $D + \varepsilon$ when $n$ is large enough.

> **NOTE:**
>
> **Example 10 (Half the bits for 11 wrong digits in 100)**  
>
> For [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digits with the [Hamming distortion](#def-hamming-distortion), [Example 8](#exm-lossy-code-size) found
>
> $$R(0.11) \approx 0.5. \tag{31}$$
>
> By [Theorem 3](#thm-rate-distortion), long [lossy codes](#def-lossy-code) with a little more than $R(0.11)$ [bits](entropy.llms.md#def-bit) per digit get a share of the digits wrong that is as close to $0.11$ as we like. Storing every second digit and guessing the rest uses half a bit per digit, and gets a share $0.25$ wrong.

> **NOTE:**
>
> *Remark 1* (Copies without mistakes, and where the proofs come from). With the [Hamming distortion](#def-hamming-distortion), an allowed distortion of $0$ asks for a copy that is always right, and then ${\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$. So $R(0)$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), which is also the fewest [bits](entropy.llms.md#def-bit) per value in the [source coding theorem](source-coding.llms.md#thm-source-coding).
>
> Cover and Thomas ([2006, chap. 10](#ref-cover2006elements)) prove that no [code](#def-lossy-code) beats the [rate-distortion function](#def-rate-distortion-function), and that long codes approach it. They choose the copies with typical lists instead of [information densities](random-codes.llms.md#def-information-density).

# 5 Exercises

> **NOTE:**
>
> **Exercise 1 (Bits for a skewed digit)** A sensor reports a binary digit that is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) each time. A copy may get $5\%$ of the digits wrong on average.
>
> How many [bits](entropy.llms.md#def-bit) per digit does the best [lossy code](#def-lossy-code) need?

> **NOTE:**
>
> *Solution 1*.
>
> Here $p = 0.2$ and $D = 0.05 \le p$, so [Theorem 1](#thm-binary-rate-distortion) gives
>
> $$\begin{aligned}
> R(0.05)
> &= {h\mathopen{}\left(0.2\right)\mathclose{}} - {h\mathopen{}\left(0.05\right)\mathclose{}} && \text{(the formula of the theorem)} \\
> &\approx 0.7219 - 0.2864 && \text{(evaluate)} \\
> &= 0.4355 && \text{(subtract)}
> \end{aligned}
> \tag{32}$$
>
> [bits](entropy.llms.md#def-bit) per digit. [Theorem 2](#thm-lossy-code-size) says that no [lossy code](#def-lossy-code) needs less, and [Theorem 3](#thm-rate-distortion) that long ones come as close as we like. A copy without mistakes would need ${h\mathopen{}\left(0.2\right)\mathclose{}} \approx 0.722$ bits per digit.

> **NOTE:**
>
> **Exercise 2 (Free copies)** A fair die is copied with the [Hamming distortion](#def-hamming-distortion).
>
> Find the smallest $D$ at which the [rate-distortion function](#def-rate-distortion-function) $R(D)$ is $0$.

> **NOTE:**
>
> *Solution 2*.
>
> By [Definition 3](#def-rate-distortion-function), $R(D) = 0$ exactly when some allowed copy $\hat{X}$ has no [mutual information](mutual-information.llms.md#def-mutual-information) with the roll $X$. That copy is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $X$. Such a copy matches the roll with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $1/6$, whatever its [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution):
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(\hat{X} = X\right)\mathclose{}}
> &= \sum_{x=1}^{6} {\mathbb{P}\mathopen{}\left(\hat{X} = x\right)\mathclose{}} \, {\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}} \\
> &= \frac{1}{6}\sum_{x=1}^{6} {\mathbb{P}\mathopen{}\left(\hat{X} = x\right)\mathclose{}} \\
> &\le \frac{1}{6}.
> \end{aligned}
> \tag{33}$$
>
> The last line is an equality when every copy is one of the six faces. So the smallest $D$ is $5/6$.

# Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 10](#ref-cover2006elements)): the [rate-distortion function](lossy-compression.llms.md#def-rate-distortion-function).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Back to top
