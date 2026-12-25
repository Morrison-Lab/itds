# Testing between two distributions

Code

Published

Last modified: 2026-12-24 21:35:42 (PST)

Suppose we have some [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), such as the results of ten flips of one coin. One of two known [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) produced all of them, and we must decide which one. For the coin, we might know that it is either fair or lands heads 90% of the time. If the two distributions are similar, every method of deciding is often wrong unless we have many observations. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) describes how different they are: the smaller it is, the more observations a [test](#def-two-distribution-test) needs to tell them apart.

# 1 Tests and their errors

> **NOTE:**
>
> **Definition 1 (Test between two distributions)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **test** between $p$ and $q$ is a function that maps each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) to one of two choices, $0$ or $1$ ([Wikipedia contributors 2026b](#ref-wikipedia_statistical_hypothesis_test)):
>
> $$\Psi: {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}} \to {\mathopen{}\left\{0, 1\right\}\mathclose{}}.
> \tag{1}$$
>
> The test observes one outcome $k$, which came from $p$ or from $q$. It chooses $p$ if ${\Psi\mathopen{}\left(k\right)\mathclose{}} = 0$, and it chooses $q$ if ${\Psi\mathopen{}\left(k\right)\mathclose{}} = 1$.

> **NOTE:**
>
> **Example 1 (The four tests between two coins)**  
>
> A coin is either fair or biased, and it is flipped once. Let [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$ be heads and outcome $2$ be tails. A fair coin has [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p = (0.5, 0.5)$, and a biased coin has mass function $q = (0.9, 0.1)$. Each of the two outcomes gets one of two choices, so there are $2^2 = 4$ [tests](#def-two-distribution-test). [Figure 1](#fig-two-distribution-test) shows them.
>
> Show code
>
> ``` downlit
> # each row is a test: its choices (1 = biased) for heads and for tails
> choices <- rbind(
>   "biased if tails" = c(0, 1),
>   "always biased" = c(1, 1),
>   "always fair" = c(0, 0),
>   "biased if heads" = c(1, 0)
> )
> old_par <- par(mar = c(1, 8, 2.5, 1), las = 1)
> image(
>   x = 1:2,
>   y = 1:4,
>   z = t(choices),
>   col = c("#0072B2", "#E69F00"),
>   axes = FALSE,
>   xlab = "",
>   ylab = ""
> )
> abline(h = 1:3 + 0.5, v = 1.5, col = "white", lwd = 4)
> axis(side = 2, at = 1:4, labels = rownames(choices), tick = FALSE)
> axis(side = 3, at = 1:2, labels = c("heads", "tails"), tick = FALSE)
> text(
>   x = rep(1:2, each = 4),
>   y = rep(1:4, times = 2),
>   labels = ifelse(choices == 1, yes = "biased", no = "fair"),
>   col = ifelse(choices == 1, yes = "black", no = "white")
> )
> par(old_par)
> ```
>
> [![](testing-two-distributions_files/figure-html/two-distribution-test-1.svg)](testing-two-distributions_files/figure-html/two-distribution-test-1.svg "Figure 1: Choice of each test between a fair coin and a biased coin, for a flip that shows heads and for a flip that shows tails.")
>
> Figure 1: Choice of each [test between](#def-two-distribution-test) a fair coin and a biased coin, for a flip that shows heads and for a flip that shows tails.

> **NOTE:**
>
> **Definition 2 (Total error of a test)**  
>
> Let $\Psi$ be a [test between](#def-two-distribution-test) $p$ and $q$. The **total error** of the [test](#def-two-distribution-test) $\Psi$ is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong choice when the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) comes from $p$, plus the probability of a wrong choice when the outcome comes from $q$:
>
> $${{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{k : {\Psi\mathopen{}\left(k\right)\mathclose{}} = 1} p_k + \sum_{k : {\Psi\mathopen{}\left(k\right)\mathclose{}} = 0} q_k.
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Total errors of the four coin tests)**  
>
> [Figure 2](#fig-total-testing-error) shows the [total error](#def-total-testing-error) of each [test](#def-two-distribution-test) in [Example 1](#exm-two-distribution-test). The test “biased if heads” is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ when the coin is fair, and with probability $0.1$ when the coin is biased, so its total error is $0.5 + 0.1 = 0.6$. The two tests that ignore the flip are always wrong for one of the coins, so each has total error $1$.
>
> Show code
>
> ``` downlit
> # each test is the vector of its choices for heads and for tails
> fair <- c(0.5, 0.5)
> biased <- c(0.9, 0.1)
> tests <- list(
>   "biased if tails" = c(0, 1),
>   "always biased" = c(1, 1),
>   "always fair" = c(0, 0),
>   "biased if heads" = c(1, 0)
> )
> errors <- sapply(
>   X = tests,
>   FUN = function(choice) {
>     c(fair = sum(fair[choice == 1]), biased = sum(biased[choice == 0]))
>   }
> )
> old_par <- par(mar = c(4, 8, 2.5, 1), las = 1)
> barplot(
>   errors,
>   horiz = TRUE,
>   col = c("#0072B2", "#E69F00"),
>   xlim = c(0, 1.5),
>   xlab = "Total error"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.18),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   fill = c("#0072B2", "#E69F00"),
>   legend = c("wrong when the coin is fair", "wrong when the coin is biased")
> )
> par(old_par)
> ```
>
> [![](testing-two-distributions_files/figure-html/total-testing-error-1.svg)](testing-two-distributions_files/figure-html/total-testing-error-1.svg "Figure 2: Total error of each test between a fair coin and a coin that shows heads with probability 0.9, after one flip. Each bar adds the probability of a wrong choice for the fair coin and for the biased coin.")
>
> Figure 2: [Total error](#def-total-testing-error) of each [test between](#def-two-distribution-test) a fair coin and a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, after one flip. Each bar adds the probability of a wrong choice for the fair coin and for the biased coin.

> **NOTE:**
>
> *Remark 1* (The two kinds of wrong choice).
>
> If $p$ is the [null hypothesis](https://morrison-lab.github.io/sds/inference.html#def-null-hypothesis) and $q$ is the [alternative hypothesis](https://morrison-lab.github.io/sds/inference.html#def-alternative-hypothesis), then the first sum in [Equation 2](#eq-total-testing-error) is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a [type I error](https://en.wikipedia.org/wiki/Type_I_and_type_II_errors), and the second sum is the probability of a [type II error](https://en.wikipedia.org/wiki/Type_I_and_type_II_errors). The [total error](#def-total-testing-error) counts the two kinds equally. Half of the total error is the probability of a wrong choice when a fair coin flip chooses between $p$ and $q$ before the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is drawn.

> **NOTE:**
>
> **Theorem 1 (The least total error is one minus the total variation distance)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Over every [test between](#def-two-distribution-test) $p$ and $q$, the least [total error](#def-total-testing-error) ${{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}}$ is one minus the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$:
>
> $$\min_{\Psi} {{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}} = 1 - {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{3}$$
>
> The [test](#def-two-distribution-test) that chooses $q$ exactly when $q_k > p_k$ attains the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum).

> **NOTE:**
>
> *Proof*. Let $\Psi$ be a [test](#def-two-distribution-test), and let $A = {{\mathopen{}\left\{k : {\Psi\mathopen{}\left(k\right)\mathclose{}} = 1\right\}\mathclose{}}}$ be the [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) that it chooses $q$. Then
>
> $$\begin{aligned}
> {{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}}
> &= \sum_{k \in A} p_k + \sum_{k \notin A} q_k && \text{(definition of the total error)} \\
> &= \sum_{k \in A} p_k + 1 - \sum_{k \in A} q_k && \text{(} q \text{ sums to one)} \\
> &= 1 - \mathopen{}\left(\sum_{k \in A} q_k - \sum_{k \in A} p_k\right)\mathclose{}. && \text{(collect the sums over } A \text{)}
> \end{aligned}
> \tag{4}$$
>
> The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is the largest absolute difference between the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $p$ and $q$ give to one event, so the difference in parentheses is at most ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. Therefore the [total error](#def-total-testing-error) of every test satisfies
>
> $${{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}} \ge 1 - {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{5}$$
>
> The event ${{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$ [attains the largest absolute difference](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum). Exchanging $p$ and $q$ does not change the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), so the event $B = {{\mathopen{}\left\{k : q_k > p_k\right\}\mathclose{}}}$ attains it too. Its difference $\sum_{k \in B} q_k - \sum_{k \in B} p_k$ is not negative, so that difference equals ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. By [Equation 4](#eq-least-testing-error-proof) with $A = B$, the test that chooses $q$ exactly on $B$ has total error $1 - {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 3 (Testing for a loaded die)**  
>
> A die is either fair, with $p_k = 1/6$ for every face, or loaded, with $q_6 = 1/2$ and $q_k = 1/10$ for each other face. It is rolled once. Only the face $6$ has $q_k > p_k$, so the best [test](#def-two-distribution-test) in [Theorem 1](#thm-least-testing-error) chooses “loaded” exactly when the roll is a six. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is the difference at that face, $1/2 - 1/6 = 1/3$, so the least [total error](#def-total-testing-error) is $1 - 1/3 = 2/3$.
>
> At each face, the best test chooses the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) that gives the face the larger [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so it adds the smaller of $p_k$ and $q_k$ to the total error. [Figure 3](#fig-least-testing-error) shades those smaller probabilities, and their sum is $1/6 + 5 \times 1/10 = 2/3$ again.
>
> Show code
>
> ``` downlit
> # fill the smaller bar at each face, and leave the larger one white
> fair_die <- rep(1 / 6, 6)
> loaded_die <- c(rep(1 / 10, 5), 1 / 2)
> heights <- rbind(fair_die, loaded_die)
> smaller <- heights == rep(pmin(fair_die, loaded_die), each = 2)
> die_colors <- c("#0072B2", "#E69F00")
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> barplot(
>   heights,
>   beside = TRUE,
>   names.arg = 1:6,
>   ylim = c(0, 0.5),
>   col = ifelse(smaller, yes = die_colors, no = "white"),
>   border = rep(die_colors, times = 6),
>   xlab = "Face",
>   ylab = "Probability"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.15),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   fill = die_colors,
>   legend = c("fair die", "loaded die")
> )
> par(old_par)
> ```
>
> [![](testing-two-distributions_files/figure-html/least-testing-error-1.svg)](testing-two-distributions_files/figure-html/least-testing-error-1.svg "Figure 3: Probabilities of the six faces for a fair die and a loaded die. At each face the shorter bar is filled, and the filled heights add up to the least total error, 2/3.")
>
> Figure 3: [Probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the six faces for a fair die and a loaded die. At each face the shorter bar is filled, and the filled heights add up to the least [total error](#def-total-testing-error), $2/3$.

# 2 Distance and divergence

> **NOTE:**
>
> **Lemma 1 (Merging outcomes into two groups does not increase the divergence)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, where every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_k$ under $p$ also has a positive probability $q_k$ under $q$. Let $A$ be an [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event), and let $a = \sum_{k \in A} p_k$ and $b = \sum_{k \in A} q_k$ be its [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Then the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between $p$ and $q$ is at least the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the probabilities of the two groups:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge {{D_{\mathrm{KL}}}\mathopen{}\left((a, 1 - a) \,\Vert\, (b, 1 - b)\right)\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Every sum of [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) below runs only over [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with $p_k > 0$, because the other terms of [the divergence of two mass functions](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-discrete) are $0$. It is enough to show that
>
> $$\sum_{k \in A} p_k {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} \ge a {\ln\mathopen{}\left(\frac{a}{b}\right)\mathclose{}},
> \tag{7}$$
>
> because the same steps for the [complement](https://morrison-lab.github.io/pds/probability-basics.html#def-complement) of $A$ shows that the rest of the sum is at least $(1 - a) {\ln\mathopen{}\left(\frac{1 - a}{1 - b}\right)\mathclose{}}$, and adding the two [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) gives [Equation 6](#eq-kl-divergence-two-groups). The [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) loses no generality, since any other base divides both sides of [Equation 6](#eq-kl-divergence-two-groups) by the same positive number.
>
> If $a = 0$, both sides of [Equation 7](#eq-kl-divergence-two-groups-part) are $0$. If $a > 0$, some $k$ in $A$ has $p_k > 0$, so $q_k > 0$ and $b > 0$. Since $\ln t \le t - 1$ for every $t > 0$,
>
> $$\begin{aligned}
> a {\ln\mathopen{}\left(\frac{a}{b}\right)\mathclose{}} - \sum_{k \in A} p_k {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}
> &= \sum_{k \in A} p_k {\ln\mathopen{}\left(\frac{a}{b}\right)\mathclose{}} - \sum_{k \in A} p_k {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}} && \text{(definition of } a \text{)} \\
> &= \sum_{k \in A} p_k \mathopen{}\left({\ln\mathopen{}\left(\frac{a}{b}\right)\mathclose{}} - {\ln\mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}}\right)\mathclose{} && \text{(combine the sums)} \\
> &= \sum_{k \in A} p_k {\ln\mathopen{}\left(\frac{a \, q_k}{b \, p_k}\right)\mathclose{}} && \text{(difference of logarithms)} \\
> &\le \sum_{k \in A} p_k \mathopen{}\left(\frac{a \, q_k}{b \, p_k} - 1\right)\mathclose{} && \text{(} \ln t \le t - 1 \text{)} \\
> &= \frac{a}{b} \sum_{k \in A} q_k - \sum_{k \in A} p_k && \text{(multiply out)} \\
> &\le \frac{a}{b} \, b - a && \text{(the first sum is at most } b \text{)} \\
> &= 0,
> \end{aligned}
> \tag{8}$$
>
> which is [Equation 7](#eq-kl-divergence-two-groups-part).

> **NOTE:**
>
> **Example 4 (Even and odd sides of a loaded die)**  
>
> A loaded die shows six with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ and each other side with probability $0.1$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the loaded die from a fair one is
>
> $$\tfrac{5}{6} \ln \frac{1/6}{0.1} + \tfrac{1}{6} \ln \frac{1/6}{0.5} \approx 0.243 \text{ nats}. \tag{9}$$
>
> Now record only whether the side is even. The probability of an even side is $0.5$ for the fair die and $0.7$ for the loaded one, and the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) falls to
>
> $$0.5 \ln \frac{0.5}{0.7} + 0.5 \ln \frac{0.5}{0.3} \approx 0.087 \text{ nats}. \tag{10}$$
>
> The record no longer says which even side came up, and six is the only even side that is more likely on the loaded die.

> **NOTE:**
>
> **Lemma 2 (With two outcomes, the divergence is at least twice the squared difference)**  
>
> Let $a$ be in $\mathopen{}\left[0, 1\right]\mathclose{}$ and let $b$ be in $\mathopen{}\left(0, 1\right)\mathclose{}$. Measured in [nats](entropy.llms.md#def-nat), the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $(a, 1 - a)$ and $(b, 1 - b)$ is at least twice the squared difference of $a$ and $b$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left((a, 1 - a) \,\Vert\, (b, 1 - b)\right)\mathclose{}} \ge 2 {\mathopen{}\left(a - b\right)\mathclose{}}^2.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Let $g(b) \stackrel{\text{def}}{=}{{D_{\mathrm{KL}}}\mathopen{}\left((a, 1 - a) \,\Vert\, (b, 1 - b)\right)\mathclose{}} - 2 {\mathopen{}\left(a - b\right)\mathclose{}}^2$ for a fixed $a$. The part of the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) that depends on $b$ is $-a {\ln\mathopen{}\left(b\right)\mathclose{}} - (1 - a) {\ln\mathopen{}\left(1 - b\right)\mathclose{}}$, so the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $g$ is
>
> $$\begin{aligned}
> g'(b)
> &= -\frac{a}{b} + \frac{1 - a}{1 - b} + 4 {\mathopen{}\left(a - b\right)\mathclose{}} && \text{(differentiate each term)} \\
> &= \frac{b - a}{b (1 - b)} - 4 {\mathopen{}\left(b - a\right)\mathclose{}} && \text{(common denominator)} \\
> &= {\mathopen{}\left(b - a\right)\mathclose{}} \mathopen{}\left(\frac{1}{b (1 - b)} - 4\right)\mathclose{}. && \text{(factor out } b - a \text{)}
> \end{aligned}
> \tag{12}$$
>
> The product $b (1 - b) = \tfrac{1}{4} - {\mathopen{}\left(b - \tfrac{1}{2}\right)\mathclose{}}^2$ is at most $\tfrac{1}{4}$, so the last factor is never negative. Hence $g$ does not increase where $b < a$, and does not decrease where $b > a$.
>
> - If $a$ is in $\mathopen{}\left(0, 1\right)\mathclose{}$, then $g$ is smallest at $b = a$, where $g(a) = 0$.
> - If $a = 0$, then $g(b) = -{\ln\mathopen{}\left(1 - b\right)\mathclose{}} - 2 b^2$ does not decrease on $\mathopen{}\left(0, 1\right)\mathclose{}$, and its [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is $0$ as $b \to 0$.
> - If $a = 1$, then $g(b) = -{\ln\mathopen{}\left(b\right)\mathclose{}} - 2 (1 - b)^2$ does not increase on $\mathopen{}\left(0, 1\right)\mathclose{}$, and its limit is $0$ as $b \to 1$.
>
> In each case $g(b) \ge 0$ for every $b$ in $\mathopen{}\left(0, 1\right)\mathclose{}$, which is the claim.

> **NOTE:**
>
> **Example 5 (A fair coin and a coin with 70 heads in 100)**  
>
> One coin lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ and another with probability $0.7$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the second coin from the first is $0.087$ [nats](entropy.llms.md#def-nat), computed in [Example 4](#exm-kl-divergence-two-groups). The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Lemma 2](#lem-pinsker-two-outcomes) is
>
> $$2 \, (0.5 - 0.7)^2 = 0.08 \text{ nats}. \tag{13}$$
>
> The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is larger than the bound.

> **NOTE:**
>
> **Theorem 2 (Pinsker’s inequality: the total variation distance is at most the square root of half the divergence)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Their [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$ is at most the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of half their [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le \sqrt{\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. If $p = q$, both sides are $0$. If some [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) has a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $p$ and probability $0$ under $q$, the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is infinite, and there is nothing to prove. In the remaining case, let $A = {{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$, and let $a = \sum_{k \in A} p_k$ and $b = \sum_{k \in A} q_k$. The [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $A$ [attains the largest absolute difference](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) between the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $p$ and $q$, so
>
> $$a - b = {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{15}$$
>
> Since $p$ and $q$ are different, this [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is positive, and $a$ is larger than $b$.
>
> The number $b$ is in $\mathopen{}\left(0, 1\right)\mathclose{}$. It is less than $1$ because it is less than $a$, which is at most $1$. It is positive because $a$ is positive: some outcome in $A$ has a positive probability under $p$, and then also under $q$. Both [lemmas](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma) apply:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &\ge {{D_{\mathrm{KL}}}\mathopen{}\left((a, 1 - a) \,\Vert\, (b, 1 - b)\right)\mathclose{}} && \text{(merge the outcomes into two groups)} \\
> &\ge 2 {\mathopen{}\left(a - b\right)\mathclose{}}^2 && \text{(inequality for two outcomes)} \\
> &= 2 \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2. && \text{(} a - b \text{ is the distance)}
> \end{aligned}
> \tag{16}$$
>
> The first step is [Lemma 1](#lem-kl-divergence-two-groups), and the second is [Lemma 2](#lem-pinsker-two-outcomes). Dividing by $2$ and taking [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) gives [Equation 14](#eq-pinsker).

> **NOTE:**
>
> **Example 6 (Pinsker’s inequality for a fair coin and a second coin)**  
>
> Let $p = (0.5, 0.5)$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = (b, 1 - b)$ be the mass function of a second coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $b$. Their [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is $\mathopen{}\left|0.5 - b\right|\mathclose{}$. [Figure 4](#fig-pinsker) compares it with the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 2](#thm-pinsker).
>
> Show code
>
> ``` downlit
> # distance and bound between a fair coin and a coin with each heads probability
> heads_prob <- seq(0.001, 0.999, length.out = 999)
> tv_distance <- abs(0.5 - heads_prob)
> kl_nats <- 0.5 * log(0.5 / heads_prob) + 0.5 * log(0.5 / (1 - heads_prob))
> pinsker_bound <- sqrt(kl_nats / 2)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> plot(
>   x = heads_prob,
>   y = tv_distance,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1.2),
>   xlab = "Probability of heads of the second coin",
>   ylab = "Distance"
> )
> lines(x = heads_prob, y = pinsker_bound, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.14),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("total variation distance", "Pinsker's bound")
> )
> par(old_par)
> kl_example <- 0.5 * log(0.5 / 0.6) + 0.5 * log(0.5 / 0.4)
> ```
>
> [![](testing-two-distributions_files/figure-html/pinsker-1.svg)](testing-two-distributions_files/figure-html/pinsker-1.svg "Figure 4: Total variation distance between a fair coin and a second coin, and the upper bound on it from Pinsker’s inequality.")
>
> Figure 4: [Total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between a fair coin and a second coin, and the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on it from Pinsker’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is close to the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) when the coins are similar. At $b = 0.6$ the distance is $0.1$, and the bound is $0.1010$. When $b$ is near $0$ or $1$ the bound is larger than $1$, and it says nothing, because a [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is never larger than $1$.

# 3 Many observations

> **NOTE:**
>
> **Definition 3 (Mass function of independent observations)**  
>
> Let $p$ be a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The $n$-fold product of $p$ is the [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) of $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from $p$ ([Wikipedia contributors 2026a](#ref-wikipedia_product_measure)):
>
> $${p^{\otimes n}}(x_1, \ldots, x_n) \stackrel{\text{def}}{=}\prod_{i=1}^{n} p_{x_i}.
> \tag{17}$$

> **NOTE:**
>
> **Example 7 (Two flips of a biased coin)**  
>
> Let $q = (0.9, 0.1)$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, where [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$ is heads. Its [2-fold product](#def-n-fold-mass-function) gives each pair of flips a probability:
>
> | First flip | Second flip | Probability under ${q^{\otimes 2}}$ |
> |:-----------|:------------|:------------------------------------|
> | heads      | heads       | $0.9 \times 0.9 = 0.81$             |
> | heads      | tails       | $0.9 \times 0.1 = 0.09$             |
> | tails      | heads       | $0.1 \times 0.9 = 0.09$             |
> | tails      | tails       | $0.1 \times 0.1 = 0.01$             |
>
> The four probabilities add up to $1$. Number the four [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) from $1$ to $4$, and ${q^{\otimes 2}}$ is a [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, 4\right\}\mathclose{}}$. In the same way, ${q^{\otimes n}}$ is a probability mass function on $K^{n}$ outcomes, so every definition and result for $p$ and $q$ also applies to ${p^{\otimes n}}$ and ${q^{\otimes n}}$.

> **NOTE:**
>
> **Theorem 3 (The divergence grows in proportion to the number of observations)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, where every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_k$ under $p$ also has a positive probability $q_k$ under $q$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between their $n$-fold products is $n$ times the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between $p$ and $q$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}} = n\, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}.
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Let $X_1, \ldots, X_n$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable), each with [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p$, so that their [joint mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) is ${p^{\otimes n}}$. Each $p_{X_i}$ is positive with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, and so is each $q_{X_i}$, so every [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) below is finite. Then
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\log \frac{\prod_{i=1}^{n} p_{X_i}}{\prod_{i=1}^{n} q_{X_i}}\right]\mathclose{}} && \text{(definition of the divergence)} \\
> &= {\mathbb{E}\mathopen{}\left[\sum_{i=1}^{n} \log \frac{p_{X_i}}{q_{X_i}}\right]\mathclose{}} && \text{(logarithm of a product)} \\
> &= \sum_{i=1}^{n} {\mathbb{E}\mathopen{}\left[\log \frac{p_{X_i}}{q_{X_i}}\right]\mathclose{}} && \text{(linearity of expectation)} \\
> &= \sum_{i=1}^{n} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(each } X_i \text{ has mass function } p \text{)} \\
> &= n\, {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}. && \text{(} n\text{ equal terms)}
> \end{aligned}
> \tag{19}$$
>
> The third step is [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#lem-linearity-finite-sum).

> **NOTE:**
>
> **Example 8 (Ten flips of each coin)**  
>
> Flip one of the two coins in [Example 5](#exm-pinsker-two-outcomes) ten times. There are $2^{10} = 1024$ possible lists of results. By [Theorem 3](#thm-kl-divergence-n-fold), the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on these lists needs no sum over them. It is $10 \cdot 0.087 = 0.87$ [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> **Theorem 4 (A small divergence keeps the total error large)**  
>
> Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, where every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_k$ under $p$ also has a positive probability $q_k$ under $q$. Let $\Psi$ be a [test between](#def-two-distribution-test) the $n$-fold products ${p^{\otimes n}}$ and ${q^{\otimes n}}$. Its [total error](#def-total-testing-error) ${{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}}$ is at least one minus the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of $n/ 2$ times the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat):
>
> $${{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}} \ge 1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}}
> &\ge 1 - {{d_{\mathrm{TV}}}\mathopen{}\left({p^{\otimes n}}, {q^{\otimes n}}\right)\mathclose{}} && \text{(least total error)} \\
> &\ge 1 - \sqrt{\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left({p^{\otimes n}} \,\Vert\, {q^{\otimes n}}\right)\mathclose{}}} && \text{(Pinsker's inequality)} \\
> &= 1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}. && \text{(divergence of the products)}
> \end{aligned}
> \tag{21}$$
>
> The three steps are [Theorem 1](#thm-least-testing-error), [Theorem 2](#thm-pinsker), and [Theorem 3](#thm-kl-divergence-n-fold).

> **NOTE:**
>
> **Example 9 (Four flips cannot tell the coins apart)**  
>
> Flip one of the two coins in [Example 5](#exm-pinsker-two-outcomes) four times, and [guess](fano-inequality.llms.md#def-guess) which coin it was. With the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $0.087$ [nats](entropy.llms.md#def-nat) per flip, [Theorem 4](#thm-testing-sample-size) says that every [test](#def-two-distribution-test) has [total error](#def-total-testing-error) at least
>
> $$1 - \sqrt{\tfrac{4}{2} \cdot 0.087} \approx 0.58. \tag{22}$$
>
> A test that ignores the flips has total error $1$.

> **NOTE:**
>
> **Corollary 1 (A test with a small total error needs at least a constant over the divergence in observations)**  
>
> Let $p$ and $q$ be different [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, where every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_k$ under $p$ also has a positive probability $q_k$ under $q$. Let $\delta$ be in $\mathopen{}\left(0, 1\right)\mathclose{}$, and suppose that a [test between](#def-two-distribution-test) the $n$-fold products of $p$ and $q$ has [total error](#def-total-testing-error) at most $\delta$. The number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) $n$ is at least $2 (1 - \delta)^2$ divided by the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat):
>
> $$n\ge \frac{2 (1 - \delta)^2}{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}.
> \tag{23}$$

> **NOTE:**
>
> *Proof*. The [total error](#def-total-testing-error) is at most $\delta$, and by [Theorem 4](#thm-testing-sample-size) it is at least $1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$, so
>
> $$\sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}} \ge 1 - \delta.
> \tag{24}$$
>
> Both sides are nonnegative, so squaring keeps the order:
>
> $$\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge (1 - \delta)^2.
> \tag{25}$$
>
> The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is positive, [because](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative) $p$ and $q$ are different, so solving for $n$ gives [Equation 23](#eq-testing-sample-size-n).

> **NOTE:**
>
> **Example 10 (Flips needed to notice a slightly biased coin)**  
>
> A coin shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$, and it is flipped $n$ times. [Figure 5](#fig-testing-sample-size) shows the least [total error of a test](#def-total-testing-error), from [Theorem 1](#thm-least-testing-error), and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [total error](#def-total-testing-error) from [Theorem 4](#thm-testing-sample-size). Two [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of flips with the same number of heads have the same probability under each coin, so the least total error is the sum, over the possible numbers of heads, of the smaller of the two [binomial](https://morrison-lab.github.io/pds/distributions.html#def-binomial) probabilities.
>
> Show code
>
> ``` downlit
> # least total error of a test between coins with heads probability 0.5 and 0.6
> least_error <- function(n_flips) {
>   n_heads <- 0:n_flips
>   sum(pmin(
>     dbinom(n_heads, size = n_flips, prob = 0.5),
>     dbinom(n_heads, size = n_flips, prob = 0.6)
>   ))
> }
> flips <- 0:400
> exact_error <- sapply(X = flips, FUN = least_error)
> kl_coins <- 0.5 * log(0.5 / 0.6) + 0.5 * log(0.5 / 0.4)
> error_bound <- pmax(0, 1 - sqrt(flips * kl_coins / 2))
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> plot(
>   x = flips,
>   y = exact_error,
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Number of flips",
>   ylab = "Total error"
> )
> lines(x = flips, y = error_bound, lwd = 2, lty = 2, col = "#D55E00")
> legend(
>   x = "top",
>   inset = c(0, -0.14),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("least total error of any test", "lower bound")
> )
> par(old_par)
> max_error <- 0.1
> flips_bound <- ceiling(2 * (1 - max_error)^2 / kl_coins)
> flips_needed <- min(flips[exact_error <= max_error])
> ```
>
> [![](testing-two-distributions_files/figure-html/testing-sample-size-1.svg)](testing-two-distributions_files/figure-html/testing-sample-size-1.svg "Figure 5: Least total error of a test between a fair coin and a coin that shows heads with probability 0.6, and the lower bound on it from the Kullback–Leibler divergence. Where the formula for the bound is negative, the figure shows 0.")
>
> Figure 5: Least [total error of a test](#def-total-testing-error) between a fair coin and a coin that shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on it from the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence). Where the formula for the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is negative, the figure shows $0$.
>
> The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.0204$ [nats](entropy.llms.md#def-nat) per flip. By [Theorem 3](#thm-kl-divergence-n-fold), it is $80$ times as large, or about $1.63$ nats, for $80$ flips. For a [total error](#def-total-testing-error) of at most $0.1$, [Corollary 1](#cor-testing-sample-size) says that at least $80$ flips are needed. The best [test](#def-two-distribution-test) first reaches that total error at $267$ flips, so the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is correct, but it is less than the number of flips needed.

> **NOTE:**
>
> **Exercise 1 (Testing from one observation with three outcomes)**  
>
> Under $p$, the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$, $2$, and $3$ have [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$, $0.3$, and $0.2$. Under $q$, they have probabilities $0.2$, $0.3$, and $0.5$.
>
> What is the least [total error of a test](#def-total-testing-error) between $p$ and $q$ from one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)?

> **NOTE:**
>
> *Solution 1*.
>
> The least [total error](#def-total-testing-error) is $0.7$. By [Theorem 1](#thm-least-testing-error) it is one minus the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), which is half of the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [absolute differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value):
>
> $$\tfrac{1}{2} \mathopen{}\left(\mathopen{}\left|0.5 - 0.2\right|\mathclose{} + \mathopen{}\left|0.3 - 0.3\right|\mathclose{} + \mathopen{}\left|0.2 - 0.5\right|\mathclose{}\right)\mathclose{} = 0.3.
> \tag{26}$$
>
> The [test](#def-two-distribution-test) that chooses $q$ only for the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $3$ has total error $0.7$. It is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$ under $p$ and with probability $0.2 + 0.3 = 0.5$ under $q$. The choice for the outcome $2$ does not matter, because this outcome has the same probability under $p$ and $q$.

> **NOTE:**
>
> **Exercise 2 (The divergence between two coins is at most proportional to the squared difference)**  
>
> Let $p = \mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = \mathopen{}\left(\tfrac{1}{2} + \Delta, \tfrac{1}{2} - \Delta\right)\mathclose{}$ be the mass function of a coin that is biased toward heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$. The difference $\Delta$ is a positive number, at most $\tfrac{1}{4}$.
>
> Show that the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [nats](entropy.llms.md#def-nat) satisfies ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \tfrac{8}{3} \Delta^2$.

> **NOTE:**
>
> *Solution 2*.
>
> By [the divergence of two mass functions](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-discrete),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1/2}{1/2 + \Delta}\right)\mathclose{}} + \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1/2}{1/2 - \Delta}\right)\mathclose{}} && \text{(sum over the two outcomes)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1}{1 + 2 \Delta}\right)\mathclose{}} + \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1}{1 - 2 \Delta}\right)\mathclose{}} && \text{(multiply top and bottom by } 2 \text{)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1}{(1 + 2 \Delta)(1 - 2 \Delta)}\right)\mathclose{}} && \text{(logarithm of a product)} \\
> &= \tfrac{1}{2} {\ln\mathopen{}\left(\frac{1}{1 - 4 \Delta^2}\right)\mathclose{}} && \text{(difference of squares)} \\
> &\le \tfrac{1}{2} \mathopen{}\left(\frac{1}{1 - 4 \Delta^2} - 1\right)\mathclose{} && \text{(} \ln t \le t - 1 \text{)} \\
> &= \frac{2 \Delta^2}{1 - 4 \Delta^2} && \text{(common denominator)} \\
> &\le \tfrac{4}{3} \cdot 2 \Delta^2 && \text{(} 1 - 4 \Delta^2 \ge \tfrac{3}{4} \text{)} \\
> &= \tfrac{8}{3} \Delta^2. && \text{(multiply)}
> \end{aligned}
> \tag{27}$$
>
> The first [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is [a property of the logarithm](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent). The second holds because the difference is at most one quarter.

> **NOTE:**
>
> **Exercise 3 (A slightly biased coin needs many flips)**  
>
> Let $p = \mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = \mathopen{}\left(\tfrac{1}{2} + \Delta, \tfrac{1}{2} - \Delta\right)\mathclose{}$ be the mass function of a coin that is biased toward heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$. The difference $\Delta$ is a positive number, at most $\tfrac{1}{4}$. Let $\delta$ be in $\mathopen{}\left(0, 1\right)\mathclose{}$.
>
> Show from [Exercise 2](#exr-kl-divergence-small-bias) that a [test between](#def-two-distribution-test) ${p^{\otimes n}}$ and ${q^{\otimes n}}$ with [total error](#def-total-testing-error) at most $\delta$ needs at least $\tfrac{3}{4} (1 - \delta)^2 / \Delta^2$ flips.

> **NOTE:**
>
> *Solution 3*.
>
> $$\begin{aligned}
> n
> &\ge \frac{2 (1 - \delta)^2}{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}} && \text{(number of observations a test needs)} \\
> &\ge \frac{2 (1 - \delta)^2}{\tfrac{8}{3} \Delta^2} && \text{(the divergence is at most } \tfrac{8}{3} \Delta^2 \text{)} \\
> &= \frac{3 (1 - \delta)^2}{4 \Delta^2}. && \text{(simplify)}
> \end{aligned}
> \tag{28}$$
>
> The first step is [Corollary 1](#cor-testing-sample-size), and the second is [Exercise 2](#exr-kl-divergence-small-bias).

> **NOTE:**
>
> **Exercise 4 (Counting heads detects a slightly biased coin)**  
>
> Let $p = \mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = \mathopen{}\left(\tfrac{1}{2} + \Delta, \tfrac{1}{2} - \Delta\right)\mathclose{}$ be the mass function of a coin that is biased toward heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$. The difference $\Delta$ is a positive number, at most $\tfrac{1}{4}$. Let $\delta$ be in $\mathopen{}\left(0, 1\right)\mathclose{}$. Consider the [test between](#def-two-distribution-test) ${p^{\otimes n}}$ and ${q^{\otimes n}}$ that chooses ${q^{\otimes n}}$ exactly when the fraction of heads is more than $\tfrac{1}{2} + \tfrac{\Delta}{2}$.
>
> Show from [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-hoeffding) that this [test](#def-two-distribution-test) has [total error](#def-total-testing-error) at most $\delta$ whenever the number of flips $n$ is at least $\tfrac{2}{\Delta^2} {\ln\mathopen{}\left(\tfrac{2}{\delta}\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 4*.
>
> Let $X_i$ be $1$ if flip $i$ is heads and $0$ if it is tails, and let ${{\bar{X}}_{n}}$ be the fraction of heads.
>
> Under $p$ the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $X_i$ is $\tfrac{1}{2}$, and the [test](#def-two-distribution-test) is wrong when ${{\bar{X}}_{n}} - \tfrac{1}{2} > \tfrac{\Delta}{2}$. Hoeffding’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) says that the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of this [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) is at most $\text{e}^{-2 n(\Delta/ 2)^2} = \text{e}^{-n\Delta^2 / 2}$.
>
> Under $q$ the mean of $X_i$ is $\tfrac{1}{2} + \Delta$, and the test is wrong when $\mathopen{}\left(\tfrac{1}{2} + \Delta\right)\mathclose{} - {{\bar{X}}_{n}} \ge \tfrac{\Delta}{2}$. Hoeffding’s inequality for the variables $1 - X_i$ says that the probability of this event is also at most $\text{e}^{-n\Delta^2 / 2}$.
>
> The [total error](#def-total-testing-error) is the sum of the two probabilities:
>
> $$\begin{aligned}
> {{\operatorname{err}_{{p^{\otimes n}}, {q^{\otimes n}}}}\mathopen{}\left(\Psi\right)\mathclose{}}
> &\le 2 \text{e}^{-n\Delta^2 / 2} && \text{(add the two probabilities)} \\
> &\le 2 \text{e}^{-{\ln\mathopen{}\left(2 / \delta\right)\mathclose{}}} && \text{(} n\Delta^2 / 2 \ge {\ln\mathopen{}\left(2 / \delta\right)\mathclose{}} \text{)} \\
> &= \delta. && \text{(simplify)}
> \end{aligned}
> \tag{29}$$

> **NOTE:**
>
> **Corollary 2 (The number of flips needed is between two constants over the squared difference)**  
>
> Let $p = \mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a fair coin, and let $q = \mathopen{}\left(\tfrac{1}{2} + \Delta, \tfrac{1}{2} - \Delta\right)\mathclose{}$ be the mass function of a coin that is biased toward heads, which is [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $1$. The difference $\Delta$ is a positive number, at most $\tfrac{1}{4}$. Let $\delta$ be in $\mathopen{}\left(0, 1\right)\mathclose{}$, and let $n^*$ be the least number of flips for which some [test between](#def-two-distribution-test) ${p^{\otimes n}}$ and ${q^{\otimes n}}$ has [total error](#def-total-testing-error) at most $\delta$. For a fixed $\delta$, the number $n^*$ is between two multiples of $1 / \Delta^2$, up to rounding:
>
> $$\frac{3 (1 - \delta)^2}{4} \cdot\frac{1}{\Delta^2}
> \le n^* \le
> {\mathopen{}\left\lceil 2 {\ln\mathopen{}\left(\frac{2}{\delta}\right)\mathclose{}} \cdot\frac{1}{\Delta^2}\right\rceil\mathclose{}}.
> \tag{30}$$

> **NOTE:**
>
> *Proof*. The left [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) follows from [Corollary 1](#cor-testing-sample-size), as [Exercise 3](#exr-flips-needed-small-bias) shows. The right inequality follows from [Exercise 4](#exr-flips-enough-small-bias), because the [test](#def-two-distribution-test) there has [total error](#def-total-testing-error) at most $\delta$ at that number of flips.

> **NOTE:**
>
> **Example 11 (A coin with 55 heads in 100)**  
>
> One coin is fair, and another lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.55$, so $\Delta= 0.05$ and $1/\Delta^2 = 400$. Suppose that the [total error](#def-total-testing-error) must be at most $\delta= 0.1$. [Corollary 2](#cor-flips-small-bias) puts the number of flips needed between
>
> $$\frac{3 \cdot 0.9^2}{4} \cdot 400 = 243 \quad \text{and} \quad {\mathopen{}\left\lceil 2 \ln 20 \cdot 400\right\rceil\mathclose{}} = 2397. \tag{31}$$
>
> If $\Delta$ is half as large, both numbers are about four times as large.

> **NOTE:**
>
> *Remark 2* (Sources, and distributions with densities).
>
> Duchi ([2026](#ref-duchi2026information)) proves [Theorem 1](#thm-least-testing-error) and [Theorem 2](#thm-pinsker) for general [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). Proposition 2.3.1 there gives the least [total error](#def-total-testing-error), and credits it to Le Cam. Proposition 2.2.9 gives Pinsker’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality). Example 2.3.2 applies both to get a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the total error for $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from two [Gaussian distributions](https://morrison-lab.github.io/pds/random-variables.html#def-normal). Exercise 2.22 outlines a proof of Pinsker’s inequality that also merges the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) into two groups.
>
> For distributions with [probability density functions](https://morrison-lab.github.io/pds/random-variables.html#def-pdf), [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) replace the sums on this page. Take two Gaussian distributions with the same [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$ and with [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) that differ by $\Delta$. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between them is $\Delta^2 / (2 \sigma^2)$ [nats](entropy.llms.md#def-nat). By the integral version of [Theorem 4](#thm-testing-sample-size), every [test between](#def-two-distribution-test) them has a total error of at least $\tfrac{1}{2}$ when $n$ is at most $\sigma^2/ \Delta^2$.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.3.1](#ref-duchi2026information)): the least error of a [test between two distributions](testing-two-distributions.llms.md#def-two-distribution-test). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, secs. 11.7–11.9](#ref-cover2006elements)): [tests](testing-two-distributions.llms.md#def-two-distribution-test) from many [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Wikipedia contributors. 2026a. *Product Measure — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Product_measure>.

Wikipedia contributors. 2026b. *Statistical Hypothesis Test — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Statistical_hypothesis_test>.

Back to top
