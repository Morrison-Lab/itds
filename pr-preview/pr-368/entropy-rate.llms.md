# Entropy rate

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 21:25:43 (PST)

The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a long [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) usually grows with the length of the list. This page finds how much each new variable adds in the long run.

# 1 Entropy per variable

> **NOTE:**
>
> **Definition 1 (Entropy rate)**  
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy). The **entropy rate** $r$ of the sequence is the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) of the [joint entropy](#def-joint-entropy) per variable ([Cover and Thomas 2006, sec. 4.2](#ref-cover2006elements); [Wikipedia contributors 2026a](#ref-wikipedia_entropy_rate)):
>
> $$r \stackrel{\text{def}}{=}\lim_{n \to \infty} \frac{1}{n} \, {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}
> \tag{1}$$
>
> Some sequences have no such limit, and then they have no entropy rate.

> **NOTE:**
>
> **Example 1 (Independent tosses have the entropy of one toss as their entropy rate)**  
>
> Toss a coin again and again, and let $X_1, X_2, \ldots$ be the tosses. Each toss is heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. Conditioning on the other tosses [leaves the entropy the same](#cor-conditioning-reduces-entropy), so the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of each toss given the earlier ones is the entropy ${\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}$ of one toss. For $n$ tosses, the [chain rule](#thm-entropy-chain-rule-n) adds $n$ of these equal terms:
>
> $$\begin{aligned}
> \frac{1}{n} \, {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}
> &= \frac{1}{n} \cdot n \, {\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}
> && \text{(chain rule)} \\
> &= {\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}
> && \text{(cancel } n \text{)} \\
> &= -0.1 \log_2 0.1 - 0.9 \log_2 0.9
> && \text{(entropy)} \\
> &\approx 0.469 \text{ bits}
> && \text{(evaluate)}
> \end{aligned}
> \tag{2}$$
>
> The entropy per toss does not change with $n$, so the [entropy rate](#def-entropy-rate) is about $0.469$ [bits](#def-bit) per toss.

# 2 Stationary sequences

> **NOTE:**
>
> **Theorem 1 (In a stationary sequence, a longer past never raises the entropy of the next variable)**  
>
> Let $X_1, X_2, \ldots$ be a [stationary sequence](#def-stationary-sequence) with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Then a longer past never raises the [conditional entropy](#def-conditional-entropy) of the next variable ([Cover and Thomas 2006, sec. 4.2](#ref-cover2006elements)). For every number of variables $n \ge 2$:
>
> $${\mathbb{H}\mathopen{}\left(X_{n+1} \mid X_1, \ldots, X_n\right)\mathclose{}}
> \le {\mathbb{H}\mathopen{}\left(X_n \mid X_1, \ldots, X_{n-1}\right)\mathclose{}}
> \tag{3}$$
>
> Also, ${\mathbb{H}\mathopen{}\left(X_2 \mid X_1\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. The [conditional mutual information is never negative](#thm-conditional-mutual-information-nonnegative), so conditioning on $X_1$ as well as $X_2, \ldots, X_n$ cannot raise the [conditional entropy](#def-conditional-entropy) of $X_{n+1}$. Then shift every variable back by one place:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_{n+1} \mid X_1, \ldots, X_n\right)\mathclose{}}
> &\le {\mathbb{H}\mathopen{}\left(X_{n+1} \mid X_2, \ldots, X_n\right)\mathclose{}}
> && \text{(drop } X_1 \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(X_n \mid X_1, \ldots, X_{n-1}\right)\mathclose{}}
> && \text{(stationary sequence)}
> \end{aligned}
> \tag{4}$$
>
> The second line holds because a conditional entropy depends only on the [joint probability mass function](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-pmf) of its variables, and the shift leaves that function the same.
>
> For two variables, [conditioning reduces entropy](#cor-conditioning-reduces-entropy), so ${\mathbb{H}\mathopen{}\left(X_2 \mid X_1\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(X_2\right)\mathclose{}}$, and ${\mathbb{H}\mathopen{}\left(X_2\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}$ because the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) is stationary.

> **NOTE:**
>
> **Example 2 (A longer past helps to predict a noisy reading of the sticky coin)**  
>
> A scanner reads the tosses of the [sticky coin](#exm-stationary-sequence). It reads each toss wrongly with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of everything else. The tosses form a [stationary sequence](#def-stationary-sequence) and the scanner works the same way at every toss, so the readings $X_1, X_2, \ldots$ form a stationary sequence too.
>
> One earlier reading may be wrong, so older readings still tell something about the next one. For each number of readings up to ten, the chunk finds the probability of every possible [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of readings. These probabilities give the [joint entropies](#def-joint-entropy). Each joint entropy minus the one before it is the [conditional entropy](#def-conditional-entropy) of the last reading given the earlier ones, in [bits](#def-bit).
>
> Show code
>
> ``` downlit
> sticky <- matrix(c(0.9, 0.1, 0.1, 0.9), nrow = 2)
> reading <- matrix(c(0.9, 0.1, 0.1, 0.9), nrow = 2)
> n_max <- 10
>
> # Row r of `forward` belongs to one possible list of readings so far.
> # Its two entries are the probabilities of that list together with
> # each value of the latest toss.
> forward <- matrix(c(0.5, 0.5), nrow = 1)
> joint_bits <- numeric(n_max)
> for (n in seq_len(n_max)) {
>   if (n > 1) {
>     forward <- forward %*% sticky
>   }
>   read_zero <- sweep(forward, 2, reading[, 1], `*`)
>   read_one <- sweep(forward, 2, reading[, 2], `*`)
>   forward <- rbind(read_zero, read_one)
>   list_probs <- rowSums(forward)
>   joint_bits[n] <- -sum(list_probs * log2(list_probs))
> }
> next_bits <- diff(c(0, joint_bits))
> mean_bits <- joint_bits / seq_len(n_max)
> ```
>
> Show code
>
> ``` downlit
> round(next_bits[1:6], 3)
> #> [1] 1.000 0.802 0.775 0.768 0.767 0.767
> ```
>
> Show code
>
> ``` downlit
> plot(
>   seq_len(n_max) - 1,
>   next_bits,
>   pch = 19,
>   ylim = c(0, 1),
>   las = 1,
>   xlab = "Number of earlier readings",
>   ylab = "Entropy of the next reading (bits)",
>   panel.first = grid()
> )
> ```
>
> [![Ten points that never rise from left to right. The entropy is 1 bit with no earlier reading, about 0.80 bits with one, and about 0.77 bits with two or more.](entropy-rate_files/figure-html/fig-next-reading-bits-1.png)](entropy-rate_files/figure-html/fig-next-reading-bits-1.png "Figure 1: The entropy of the next reading of the noisy sticky coin, for each number of earlier readings.")
>
> Figure 1: The entropy of the next reading of the noisy sticky coin, for each number of earlier readings.
>
> As [Theorem 1](#thm-next-entropy-stationary) says, the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) in [Figure 1](#fig-next-reading-bits) never go up. They settle near 0.767 bits.

> **NOTE:**
>
> **Theorem 2 (The entropy rate of a stationary sequence is the limiting entropy of the next variable)**  
>
> Let $X_1, X_2, \ldots$ be a [stationary sequence](#def-stationary-sequence) with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Then $X_1, X_2, \ldots$ has an [entropy rate](#def-entropy-rate) $r$. The entropy rate equals the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) of the [conditional entropies](#def-conditional-entropy) of the next variable ([Cover and Thomas 2006, sec. 4.2](#ref-cover2006elements)):
>
> $$r = \lim_{n \to \infty} {\mathbb{H}\mathopen{}\left(X_n \mid X_1, \ldots, X_{n-1}\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $a_1 \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}$, and let $a_i \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(X_i \mid X_1, \ldots, X_{i-1}\right)\mathclose{}}$ for each $i \ge 2$.
>
> *The [conditional entropies](#def-conditional-entropy) have a [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit).* The numbers $a_1, a_2, \ldots$ never go up, as [Theorem 1](#thm-next-entropy-stationary) says. A conditional entropy of [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) is at least $0$, since [no surprisal of a discrete value is negative](https://morrison-lab.github.io/pds/entropy.html#cor-surprisal-discrete-nonnegative). Numbers that never go up and stay at least $0$ have a limit ([Wikipedia contributors 2026b](#ref-wikipedia_monotone_convergence_theorem)). Let $L$ be that limit. Since the numbers never go up, no $a_i$ is less than $L$.
>
> *The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) per variable has the same limit.* The [chain rule](#thm-entropy-chain-rule-n) turns the entropy per variable into an average of the conditional entropies:
>
> $$\begin{aligned}
> \frac{1}{n} \, {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}} - L
> &= \frac{1}{n}\sum_{i=1}^{n} a_i - L
> && \text{(chain rule)} \\
> &= \frac{1}{n}\sum_{i=1}^{n} (a_i - L)
> && \text{(move } L \text{ into the sum)}
> \end{aligned}
> \tag{6}$$
>
> Every term $a_i - L$ is at least $0$, so the average is at least $0$ too.
>
> Take any $\epsilon > 0$. Since $a_i$ has the limit $L$, there is a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $s$ with $a_i - L \le \epsilon$ for every $i > s$. For every $n > s$, split the sum at $s$:
>
> $$\begin{aligned}
> \frac{1}{n}\sum_{i=1}^{n} (a_i - L)
> &= \frac{1}{n} \sum_{i=1}^{s} (a_i - L) + \frac{1}{n} \sum_{i=s+1}^{n} (a_i - L)
> && \text{(split the sum)} \\
> &\le \frac{1}{n} \sum_{i=1}^{s} (a_i - L) + \frac{n - s}{n} \, \epsilon
> && \text{(} a_i - L \le \epsilon \text{ for } i > s \text{)} \\
> &\le \frac{1}{n} \sum_{i=1}^{s} (a_i - L) + \epsilon
> && \text{(} n - s \le n \text{)}
> \end{aligned}
> \tag{7}$$
>
> The sum up to $s$ does not depend on $n$, so dividing it by a large enough $n$ makes it at most $\epsilon$. From then on, the average is between $0$ and $2 \epsilon$. The same is true for every $\epsilon > 0$, so the average of the $a_i - L$ has the limit $0$, and $\frac{1}{n} \, {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}$ has the limit $L$. Both sides of [Equation 5](#eq-entropy-rate-stationary) are therefore equal to $L$.

> **NOTE:**
>
> **Example 3 (Two ways to approach the entropy rate of the noisy sticky coin)**  
>
> [Figure 2](#fig-entropy-rate-noisy-coin) returns to the readings of [Example 2](#exm-next-entropy-noisy-coin). For each number $n$ of readings, the figure shows two quantities:
>
> - the [joint entropy](#def-joint-entropy) of $n$ readings, divided by $n$
> - the [conditional entropy](#def-conditional-entropy) of reading $n$ given the ones before it
>
> Show code
>
> ``` downlit
> plot(
>   seq_len(n_max),
>   mean_bits,
>   pch = 19,
>   ylim = c(0, 1),
>   las = 1,
>   xlab = "Number of readings (n)",
>   ylab = "Entropy (bits)",
>   panel.first = grid()
> )
> points(seq_len(n_max), next_bits, pch = 1)
> legend(
>   "bottomright",
>   legend = c("Per reading", "Last reading, given the earlier ones"),
>   pch = c(19, 1),
>   bty = "n"
> )
> ```
>
> [![Two series of points that start together at 1 bit. The entropy of the last reading drops to about 0.77 bits by the third reading and stays there. The entropy per reading falls more slowly and is about 0.79 bits at ten readings.](entropy-rate_files/figure-html/fig-entropy-rate-noisy-coin-1.png)](entropy-rate_files/figure-html/fig-entropy-rate-noisy-coin-1.png "Figure 2: The entropy per reading and the entropy of the last reading given the earlier ones, for one to ten readings of the noisy sticky coin. With one reading, the two are the same point.")
>
> Figure 2: The entropy per reading and the entropy of the last reading given the earlier ones, for one to ten readings of the noisy sticky coin. With one reading, the two are the same point.
>
> As [Theorem 2](#thm-entropy-rate-stationary) says, both have the [entropy rate](#def-entropy-rate) as their [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit). The conditional entropy comes close to the limit much sooner: its value at $n = 10$ is 0.767 [bits](#def-bit), and the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) per reading is still 0.794 bits. The entropy per reading is the average of the conditional entropies of all $n$ readings. The first readings have the highest ones, so they keep the average above the limit.

# 3 Markov chains

> **NOTE:**
>
> **Exercise 1 (Find the entropy rate of a Markov chain)**  
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](https://morrison-lab.github.io/pds/markov-chains.html#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](https://morrison-lab.github.io/pds/markov-chains.html#def-transition-matrix) $\mathbf{P}$, whose entries are $p_{ij}$. Suppose that the chain starts in a [stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#def-stationary-distribution) $\pi_1, \ldots, \pi_m$ of $\mathbf{P}$, so that ${\Pr\mathopen{}\left(X_1 = i\right)\mathclose{}} = \pi_i$ for every value $i$.
>
> Find the [entropy rate](#def-entropy-rate) of the chain in terms of $\pi_1, \ldots, \pi_m$ and the entries of $\mathbf{P}$.

> **NOTE:**
>
> *Solution 1*.
>
> *One [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row).* Take a value $i$ with $\pi_i > 0$. If the present value is $i$, then the next value is $j$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_{ij}$. So the [entropy given the value](#def-entropy-given-value) $i$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the probabilities $p_{i1}, \ldots, p_{im}$ in that row:
>
> $${\mathbb{H}\mathopen{}\left(X_2 \mid X_1 = i\right)\mathclose{}}
> = -\sum_{j : p_{ij} > 0} p_{ij} \log p_{ij}
> \tag{8}$$
>
> *The next value.* Take any $n \ge 1$. In a [Markov chain](https://morrison-lab.github.io/pds/markov-chains.html#def-markov-chain), the probabilities of the next value depend on the history only through the present value. Take a whole history that has positive probability and ends in the value $i$. Given that history, the entropy of the next value is still the entropy of row $i$. A chain that starts in a [stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#def-stationary-distribution) [keeps it](https://morrison-lab.github.io/pds/markov-chains.html#cor-stationary-stays), so ${\Pr\mathopen{}\left(X_n = i\right)\mathclose{}} = \pi_i$. The [conditional entropy is an average](#thm-conditional-entropy-average) over the histories:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X_{n+1} \mid X_1, \ldots, X_n\right)\mathclose{}}
> &= \sum_{i : \pi_i > 0} {\Pr\mathopen{}\left(X_n = i\right)\mathclose{}} \, {\mathbb{H}\mathopen{}\left(X_2 \mid X_1 = i\right)\mathclose{}}
> && \text{(group the histories by } i \text{)} \\
> &= \sum_{i : \pi_i > 0} \pi_i \, {\mathbb{H}\mathopen{}\left(X_2 \mid X_1 = i\right)\mathclose{}}
> && \text{(stationary distribution)}
> \end{aligned}
> \tag{9}$$
>
> The last line does not depend on $n$. Let $c$ be its value.
>
> *All of the values.* The [chain rule](#thm-entropy-chain-rule-n) adds the entropy of $X_1$ and $n - 1$ terms that all equal $c$:
>
> $$\begin{aligned}
> \frac{1}{n} \, {\mathbb{H}\mathopen{}\left(X_1, \ldots, X_n\right)\mathclose{}}
> &= \frac{1}{n} \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}} + (n - 1) \, c\right]\mathclose{}
> && \text{(chain rule)} \\
> &= c + \frac{{\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}} - c}{n}
> && \text{(collect the terms with } c \text{)}
> \end{aligned}
> \tag{10}$$
>
> The second term has the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $n$ grows, so the [entropy rate](#def-entropy-rate) is $r = c$.

> **NOTE:**
>
> **Theorem 3 (The entropy rate of a stationary Markov chain is the average entropy of its rows)**  
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](https://morrison-lab.github.io/pds/markov-chains.html#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](https://morrison-lab.github.io/pds/markov-chains.html#def-transition-matrix) $\mathbf{P}$, whose entries are $p_{ij}$. Suppose that the chain starts in a [stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#def-stationary-distribution) $\pi_1, \ldots, \pi_m$ of $\mathbf{P}$. Then the [entropy rate](#def-entropy-rate) $r$ is the average of the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [rows of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) $\mathbf{P}$, and the stationary distribution gives the [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) ([Cover and Thomas 2006, sec. 4.2](#ref-cover2006elements)):
>
> $$\begin{aligned}
> r
> &= \sum_{i : \pi_i > 0} \pi_i \, {\mathbb{H}\mathopen{}\left(X_2 \mid X_1 = i\right)\mathclose{}} \\
> &= -\sum_{i : \pi_i > 0} \pi_i \sum_{j : p_{ij} > 0} p_{ij} \log p_{ij}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. [Solution 1](#sol-entropy-rate-markov) gives both lines: [Equation 10](#eq-sol-entropy-rate-markov-all) finds the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), [Equation 9](#eq-sol-entropy-rate-markov-step) writes it as the average in the first line, and [Equation 8](#eq-sol-entropy-rate-markov-row) turns the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of each [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) into the inner sum.

> **NOTE:**
>
> **Example 4 (The sticky coin has the entropy rate of independent tosses with probability 0.1)**  
>
> The [sticky coin](#exm-stationary-sequence) is a [Markov chain](https://morrison-lab.github.io/pds/markov-chains.html#def-markov-chain) with two values. The tosses are coded $0$ and $1$. Here, let $0$ be value $1$ of the chain, and let $1$ be value $2$. Every toss repeats the one before it with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, so the chain is [time-homogeneous](https://morrison-lab.github.io/pds/markov-chains.html#def-time-homogeneous). Its [transition matrix](https://morrison-lab.github.io/pds/markov-chains.html#def-transition-matrix) is
>
> $$\mathbf{P} = \begin{bmatrix}
> 0.9 & 0.1 \\
> 0.1 & 0.9
> \end{bmatrix}
> \tag{12}$$
>
> The first toss takes each value with probability $1/2$, so the chain starts in the [stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#def-stationary-distribution) $\frac{1}{2}, \frac{1}{2}$. Both [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) hold the numbers $0.9$ and $0.1$, so they have the same [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Their average is that entropy too. So the [entropy rate](#def-entropy-rate) $r$ in [Theorem 3](#thm-entropy-rate-markov) is
>
> $$\begin{aligned}
> r
> &= -\sum_{i : \pi_i > 0} \pi_i \sum_{j : p_{ij} > 0} p_{ij} \log_2 p_{ij}
> && \text{(entropy rate)} \\
> &= -0.1 \log_2 0.1 - 0.9 \log_2 0.9
> && \text{(equal rows)} \\
> &\approx 0.469 \text{ bits}
> && \text{(evaluate)}
> \end{aligned}
> \tag{13}$$
>
> One toss alone has $1$ [bit](#def-bit) of entropy, because it is fair. Each toss after the first adds only about $0.469$ bits, as much as a toss of the coin in [Example 1](#exm-entropy-rate-independent).

> **NOTE:**
>
> **Example 5 (In a storm model, the past removes most of the entropy of the next record)**  
>
> The pds notes build a [Markov chain model of a storm](https://morrison-lab.github.io/pds/markov-chains.html#exm-markov-chain). Every six hours, the storm is recorded as weaker (value $1$) or as a hurricane (value $2$). Its [transition matrix](https://morrison-lab.github.io/pds/markov-chains.html#exm-transition-matrix), rounded from the records of past storms, and its [stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#exm-stationary-distribution) are
>
> $$\begin{aligned}
> \mathbf{P} &= \begin{bmatrix}
> 0.96 & 0.04 \\
> 0.07 & 0.93
> \end{bmatrix} \\
> (\pi_1, \pi_2) &= \mathopen{}\left(\tfrac{7}{11}, \tfrac{4}{11}\right)\mathclose{}
> \end{aligned}
> \tag{14}$$
>
> Suppose that the first record is a hurricane with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $4/11$, so that the chain [starts in its stationary distribution](https://morrison-lab.github.io/pds/markov-chains.html#exm-stationary-stays).
>
> The chunk finds the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of each [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), in [bits](#def-bit), and [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) them as in [Theorem 3](#thm-entropy-rate-markov).
>
> Show code
>
> ``` downlit
> bits_of <- function(p) -sum(p * log2(p))
> storm_steps <- matrix(c(0.96, 0.04, 0.07, 0.93), nrow = 2, byrow = TRUE)
> storm_start <- c(7, 4) / 11
> row_bits <- apply(storm_steps, 1, bits_of)
> storm_rate <- sum(storm_start * row_bits)
> one_record <- bits_of(storm_start)
> storm_bits <- c(
>   weaker = row_bits[1],
>   hurricane = row_bits[2],
>   rate = storm_rate,
>   one_record = one_record
> )
> round(storm_bits, 3)
> #>     weaker  hurricane       rate one_record 
> #>      0.242      0.366      0.287      0.946
> ```
>
> The [entropy rate](#def-entropy-rate) is about 0.287 bits per record. A single record, with nothing known about the past, has 0.946 bits. So in this model, the present strength of the storm removes [on average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) about 70% of the entropy of the next record.
>
> Show code
>
> ``` downlit
> n_records <- 1:40
> per_record <- (one_record + (n_records - 1) * storm_rate) / n_records
> plot(
>   n_records,
>   per_record,
>   pch = 19,
>   ylim = c(0, 1),
>   las = 1,
>   xlab = "Number of records (n)",
>   ylab = "Entropy per record (bits)"
> )
> abline(h = storm_rate, lty = 2)
> abline(h = one_record, col = "grey50")
> ```
>
> [![Points fall from about 0.95 bits for one record toward a dashed line at about 0.29 bits, and are near 0.30 bits at forty records. A gray line stays level at about 0.95 bits.](entropy-rate_files/figure-html/fig-entropy-rate-storm-1.png)](entropy-rate_files/figure-html/fig-entropy-rate-storm-1.png "Figure 3: The entropy per record of the storm model, for one to forty records. The dashed line is the entropy rate. The gray line is the entropy per record if the records were independent, with the same probabilities 7/11 and 4/11.")
>
> Figure 3: The entropy per record of the storm model, for one to forty records. The dashed line is the entropy rate. The gray line is the entropy per record if the records were independent, with the same probabilities 7/11 and 4/11.
>
> [Figure 3](#fig-entropy-rate-storm) uses [Equation 10](#eq-sol-entropy-rate-markov-all). The first record adds 0.946 bits. Every later record adds 0.287 bits, so the average falls toward the entropy rate as the first record counts for less.

# Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 4](#ref-cover2006elements)): the [entropy rate](entropy-rate.llms.md#def-entropy-rate) and its [formula for a Markov chain](entropy-rate.llms.md#thm-entropy-rate-markov).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Wikipedia contributors. 2026a. *Entropy Rate — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Entropy_rate>.

Wikipedia contributors. 2026b. *Monotone Convergence Theorem — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Monotone_convergence_theorem>.

Back to top
