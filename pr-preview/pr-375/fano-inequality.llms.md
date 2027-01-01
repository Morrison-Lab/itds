# Fano’s inequality

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

Suppose that one of many possibilities is true, such as which one of $1024$ treatments works, and that we [guess](#def-guess) which one from some [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). If the observations carry little [information](mutual-information.llms.md#def-mutual-information) about it, the guess is often wrong, whatever method we use. Fano’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) gives a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on how often. [Testing between two distributions](testing-two-distributions.llms.md) covers the case of two possibilities.

# 1 Guesses and their errors

> **NOTE:**
>
> **Definition 1 (Guess from data)** Let $X$ and $Y$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv). A **guess** of $X$ from $Y$ is a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $\hat{X} = g(Y)$, where $g$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the values of $Y$ to the values of $X$. If there is a list of variables to guess from, number the possible lists, and let $Y$ be the number of the list.

> **NOTE:**
>
> **Example 1 (Reading a noisy gauge)**  
>
> A machine is in one of $8$ settings, and a gauge shows one of the numbers $1, \ldots, 8$. The setting is $X$, and the reading is $Y$. The gauge is sometimes wrong. Taking the reading at face value is the [guess](#def-guess) $\hat{X} = Y$, where the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is $g(y) = y$. Another guess is $\hat{X} = 1$ for every reading. It ignores the gauge.

> **NOTE:**
>
> **Definition 2 (Error probability of a guess)** The **error probability** of a [guess](#def-guess) $\hat{X}$ of $X$ is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that it is wrong ([Duchi 2026, sec. 2.3.2](#ref-duchi2026information)):
>
> $$\delta\stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 2 (Two guesses of a setting from a noisy gauge)**  
>
> In [Example 1](#exm-guess), let each of the $8$ settings have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/8$. The gauge shows the right setting with probability $0.6$, and otherwise it shows one of the $7$ wrong ones, each with the same probability. The [guess](#def-guess) $\hat{X} = Y$ has [error probability](#def-guess-error) $\delta= 1 - 0.6 = 0.4$. The guess that is always $1$ is wrong whenever the setting is not $1$, so its error probability is $\delta= 7/8 = 0.875$.

# 2 Fano’s inequality

> **NOTE:**
>
> **Lemma 1 (The entropy is small if one value is nearly certain)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes one of $m \ge 2$ values, and let $a$ be one of those values. Let $\delta$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mathbb{P}\mathopen{}\left(X \ne a\right)\mathclose{}}$ of the other values together. With $h$ the [binary entropy function](channel-capacity.llms.md#def-binary-entropy), the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ in [bits](entropy.llms.md#def-bit) satisfies
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le {h\mathopen{}\left(\delta\right)\mathclose{}} + \delta\log_2 (m - 1).
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $Z = {\mathbb{1}\mathopen{}\left(X \ne a\right)\mathclose{}}$, which is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\delta$ and $0$ otherwise. Its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}} = {h\mathopen{}\left(\delta\right)\mathclose{}}.
> \tag{3}$$
>
> The value of $X$ determines $Z$, so nothing about $Z$ is uncertain once $X$ is known:
>
> $${\mathbb{H}\mathopen{}\left(Z \mid X\right)\mathclose{}} = 0.
> \tag{4}$$
>
> The [chain rule for entropy](entropy.llms.md#thm-entropy-chain-rule) and its [version in the other order](entropy.llms.md#cor-entropy-chain-rule-reversed) give
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Z \mid X\right)\mathclose{}} && \text{(} {\mathbb{H}\mathopen{}\left(Z \mid X\right)\mathclose{}} = 0 \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(X, Z\right)\mathclose{}} && \text{(chain rule)} \\
> &= {\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X \mid Z\right)\mathclose{}} && \text{(chain rule, other order)} \\
> &= {h\mathopen{}\left(\delta\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X \mid Z\right)\mathclose{}}. && \text{(entropy of } Z \text{)}
> \end{aligned}
> \tag{5}$$
>
> If $\delta$ is $0$ or $1$, then $Z$ is constant, and only one of the two terms below is present. By the [formula for conditional entropy as an average](entropy.llms.md#thm-conditional-entropy-average),
>
> $${\mathbb{H}\mathopen{}\left(X \mid Z\right)\mathclose{}} = (1 - \delta) \, {\mathbb{H}\mathopen{}\left(X \mid Z = 0\right)\mathclose{}} + \delta\, {\mathbb{H}\mathopen{}\left(X \mid Z = 1\right)\mathclose{}}.
> \tag{6}$$
>
> The first [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) on the right is $0$, because $X$ has only the value $a$ there. At most $m - 1$ values have positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) in the second, so it is [at most the logarithm](mutual-information.llms.md#thm-entropy-at-most-log-values) of $m - 1$. So
>
> $${\mathbb{H}\mathopen{}\left(X \mid Z\right)\mathclose{}} \le \delta\log_2 (m - 1).
> \tag{7}$$
>
> Substituting this result into [Equation 5](#eq-entropy-one-value-chain) gives the claim.

> **NOTE:**
>
> **Example 3 (A plan that works nine times in ten)**  
>
> Someone takes the bus to work with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$. Otherwise they walk, cycle, drive, or take the train. With the bus, there are five ways to travel, and the four rarer ones have probability $\delta= 0.1$ together.
>
> - If the other four ways each have probability $0.025$, the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $0.669$ [bits](entropy.llms.md#def-bit).
> - If the only other way ever used is the train, the entropy is ${h\mathopen{}\left(0.1\right)\mathclose{}} \approx 0.469$ bits.
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Lemma 1](#lem-entropy-one-value) is
>
> $${h\mathopen{}\left(0.1\right)\mathclose{}} + 0.1 \log_2 4 \approx 0.669 \text{ bits}, \tag{8}$$
>
> where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). The first case reaches the bound, because its rare ways are equally likely.

> **NOTE:**
>
> **Theorem 1 (Fano’s inequality: The uncertainty left by a guess is small if the guess is rarely wrong)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) that takes one of $m \ge 2$ values, let $\hat{X}$ be a [guess](#def-guess) of $X$, and let $\delta$ be its [error probability](#def-guess-error). With $h$ the [binary entropy function](channel-capacity.llms.md#def-binary-entropy), the [conditional entropy](entropy.llms.md#def-conditional-entropy) of $X$ given the guess, in [bits](entropy.llms.md#def-bit), satisfies
>
> $${\mathbb{H}\mathopen{}\left(X \mid\hat{X}\right)\mathclose{}} \le {h\mathopen{}\left(\delta\right)\mathclose{}} + \delta\log_2 (m - 1).
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Let $Z = {\mathbb{1}\mathopen{}\left(\hat{X} \ne X\right)\mathclose{}}$, which is $1$ exactly when the [guess](#def-guess) is wrong. For each value $a$ with ${\mathbb{P}\mathopen{}\left(\hat{X} = a\right)\mathclose{}} > 0$, let $\delta_a = {{\Pr\mathopen{}\left(X \ne a \mid\hat{X} = a\right)\mathclose{}}}$. The average of the $\delta_a$ is the [error probability](#def-guess-error):
>
> $$\sum_a {\mathbb{P}\mathopen{}\left(\hat{X} = a\right)\mathclose{}} \, \delta_a = \delta.
> \tag{10}$$
>
> Given $\hat{X} = a$, the variable $Z$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\delta_a$, so its [entropy given that value](entropy.llms.md#def-entropy-given-value) is ${h\mathopen{}\left(\delta_a\right)\mathclose{}}$. Then
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X \mid\hat{X}\right)\mathclose{}}
> &= \sum_a {\mathbb{P}\mathopen{}\left(\hat{X} = a\right)\mathclose{}} \, {\mathbb{H}\mathopen{}\left(X \mid\hat{X} = a\right)\mathclose{}} && \text{(average over the guesses)} \\
> &\le \sum_a {\mathbb{P}\mathopen{}\left(\hat{X} = a\right)\mathclose{}} \mathopen{}\left[{h\mathopen{}\left(\delta_a\right)\mathclose{}} + \delta_a \log_2 (m - 1)\right]\mathclose{} && \text{(one likely value)} \\
> &= \sum_a {\mathbb{P}\mathopen{}\left(\hat{X} = a\right)\mathclose{}} \, {h\mathopen{}\left(\delta_a\right)\mathclose{}} + \delta\log_2 (m - 1) && \text{(average of the } \delta_a \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(Z \mid\hat{X}\right)\mathclose{}} + \delta\log_2 (m - 1) && \text{(average over the guesses)} \\
> &\le {\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}} + \delta\log_2 (m - 1) && \text{(conditioning reduces entropy)} \\
> &= {h\mathopen{}\left(\delta\right)\mathclose{}} + \delta\log_2 (m - 1). && \text{(} Z \text{ is } 1 \text{ with probability } \delta\text{)}
> \end{aligned}
> \tag{11}$$
>
> The first and fourth steps are the [formula for conditional entropy as an average](entropy.llms.md#thm-conditional-entropy-average), the second is [Lemma 1](#lem-entropy-one-value) for the [conditional mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) of $X$ given $\hat{X} = a$, the third is [Equation 10](#eq-fano-average), and the fifth holds because [conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy).

> **NOTE:**
>
> **Example 4 (The uncertainty left by a noisy gauge)** In [Example 2](#exm-guess-error), there are $m = 8$ settings. [Figure 1](#fig-fano) shows the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 1](#thm-fano), in [bits](entropy.llms.md#def-bit), for every [error probability](#def-guess-error).
>
> Show code
>
> ``` downlit
> # Fano's bound, in bits, for a guess among n_values values
> binary_entropy <- function(prob) {
>   ifelse(
>     prob %in% c(0, 1),
>     yes = 0,
>     no = -prob * log2(prob) - (1 - prob) * log2(1 - prob)
>   )
> }
> fano_bound <- function(error_prob, n_values) {
>   binary_entropy(error_prob) + error_prob * log2(n_values - 1)
> }
> error_probs <- seq(0, 1, length.out = 401)
> gauge_bound <- fano_bound(error_prob = 0.4, n_values = 8)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = error_probs,
>   y = fano_bound(error_prob = error_probs, n_values = 8),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 3.2),
>   xlab = "Error probability of the guess",
>   ylab = "Conditional entropy (bits)"
> )
> points(x = 0.4, y = gauge_bound, pch = 19, cex = 1.3, col = "#D55E00")
> text(x = 0.42, y = gauge_bound - 0.15, labels = "noisy gauge", pos = 4)
> par(old_par)
> ```
>
> [![](fano-inequality_files/figure-html/fano-1.svg)](fano-inequality_files/figure-html/fano-1.svg "Figure 1: Fano’s bound on the conditional entropy of a variable with 8 values, given a guess with each error probability.")
>
> Figure 1: Fano’s [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on the [conditional entropy](entropy.llms.md#def-conditional-entropy) of a variable with $8$ values, given a [guess](#def-guess) with each [error probability](#def-guess-error).
>
> The gauge reaches the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound). The settings are equally likely, and so are the readings. So given a reading, the setting is the one shown with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, and it is each of the other $7$ with probability $0.4 / 7$. The [conditional entropy](entropy.llms.md#def-conditional-entropy) of the setting is
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X \mid\hat{X}\right)\mathclose{}}
> &= -0.6 \log_2 0.6 - 7 \cdot \tfrac{0.4}{7} \log_2 \tfrac{0.4}{7} && \text{(entropy)} \\
> &= -0.6 \log_2 0.6 - 0.4 \log_2 0.4 + 0.4 \log_2 7 && \text{(log of a ratio)} \\
> &= {h\mathopen{}\left(0.4\right)\mathclose{}} + 0.4 \log_2 7 && \text{(definition of } h\text{)} \\
> &\approx 2.09 \text{ bits}. && \text{(evaluate)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Corollary 1 (With little information about many possibilities, every guess is often wrong)** Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on $m \ge 2$ values, and let $Y$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with finite [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). Every [guess](#def-guess) $\hat{X} = g(Y)$ has [error probability](#def-guess-error)
>
> $$\delta\ge 1 - \frac{{\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + 1}{\log_2 m},
> \tag{13}$$
>
> where the [mutual information](mutual-information.llms.md#def-mutual-information) is in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Proof*. Given $Y = y$, the [guess](#def-guess) is the constant $g(y)$, so $X$ and $\hat{X}$ are [conditionally independent given](https://morrison-lab.github.io/pds/independence.html#def-cind) $Y$, and $X \to Y \to \hat{X}$ is a [Markov chain](chain-rules.llms.md#def-markov-chain). The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ is $\log_2 m$, because [a uniform variable has the largest possible entropy](mutual-information.llms.md#thm-entropy-at-most-log-values). Then
>
> $$\begin{aligned}
> \log_2 m - {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &\le \log_2 m - {\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}} && \text{(data processing inequality)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{I}\mathopen{}\left(X ; \hat{X}\right)\mathclose{}} && \text{(} X \text{ is uniform)} \\
> &= {\mathbb{H}\mathopen{}\left(X \mid\hat{X}\right)\mathclose{}} && \text{(information as a reduction in entropy)} \\
> &\le {h\mathopen{}\left(\delta\right)\mathclose{}} + \delta\log_2 (m - 1) && \text{(Fano's inequality)} \\
> &\le 1 + \delta\log_2 m. && \text{(} {h\mathopen{}\left(\delta\right)\mathclose{}} \le 1 \text{ and } m - 1 \le m \text{)}
> \end{aligned}
> \tag{14}$$
>
> The first step is the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality), the third is the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction), and the fourth is [Theorem 1](#thm-fano). In the last step, ${h\mathopen{}\left(\delta\right)\mathclose{}}$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a variable with at most two values, so it is at most $\log_2 2 = 1$. Subtract $1$ from both ends of the chain, and divide by $\log_2 m$, which is positive:
>
> $$1 - \frac{{\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + 1}{\log_2 m} \le \delta.
> \tag{15}$$

> **NOTE:**
>
> **Example 5 (One bit about 1024 possibilities)**  
>
> Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on $m = 1024$ values, so $\log_2 m = 10$. If $Y$ carries ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 1$ [bit](entropy.llms.md#def-bit) about $X$, then by [Corollary 1](#cor-fano-uniform) every [guess](#def-guess) has [error probability](#def-guess-error) at least $1 - (1 + 1)/10 = 0.8$. For an error probability of at most $0.1$, $Y$ must carry at least $0.9 \cdot 10 - 1 = 8$ bits.

# 3 Many distributions and many observations

> **NOTE:**
>
> **Lemma 2 (Similar distributions give little information about which one is in use)**  
>
> Let $p_1, \ldots, p_m$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to the same [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$, and let $Y$ have [conditional mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) $p_x$ given $X = x$. The [mutual information](mutual-information.llms.md#def-mutual-information) of $X$ and $Y$ is at most the average [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) over all $m^2$ choices of $x$ and $z$:
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \le \frac{1}{m^2} \sum_{x=1}^{m} \sum_{z=1}^{m} {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}.
> \tag{16}$$

> **NOTE:**
>
> *Proof*. The [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $Y$ is the average $\bar{p}(y) = \frac{1}{m}\sum_{z=1}^{m} p_z(y)$. That average is an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) $z$ on ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$. The function $-\log_2$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) the positive numbers, so [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) applies to each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $y$ of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$-\log_2 \bar{p}(y) \le -\frac{1}{m}\sum_{z=1}^{m} \log_2 p_z(y).
> \tag{17}$$
>
> The sums over $y$ below run over the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Then
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= \sum_{x=1}^{m} \sum_y \frac{p_x(y)}{m} \log_2 \frac{p_x(y) / m}{\bar{p}(y) / m} && \text{(information as a divergence)} \\
> &= \frac{1}{m}\sum_{x=1}^{m} \sum_y p_x(y) \mathopen{}\left[\log_2 p_x(y) - \log_2 \bar{p}(y)\right]\mathclose{} && \text{(logarithm of a ratio)} \\
> &\le \frac{1}{m}\sum_{x=1}^{m} \sum_y p_x(y) \mathopen{}\left[\log_2 p_x(y) - \frac{1}{m}\sum_{z=1}^{m} \log_2 p_z(y)\right]\mathclose{} && \text{(Jensen's inequality)} \\
> &= \frac{1}{m^2} \sum_{x=1}^{m} \sum_{z=1}^{m} \sum_y p_x(y) \log_2 \frac{p_x(y)}{p_z(y)} && \text{(average over } z \text{ outside)} \\
> &= \frac{1}{m^2} \sum_{x=1}^{m} \sum_{z=1}^{m} {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}. && \text{(definition of the divergence)}
> \end{aligned}
> \tag{18}$$
>
> The first step is the [formula for mutual information as a divergence](mutual-information.llms.md#thm-mutual-information-kl), where the [joint mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) is $p_x(y) / m$.

> **NOTE:**
>
> **Example 6 (Telling two coins apart by one flip)**  
>
> A bag holds a fair coin and a coin that lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.75$. Let $X$ be the coin drawn, each with probability $1/2$, and let $Y$ be the result of one flip. The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of one coin from the other is $0.208$ [bits](entropy.llms.md#def-bit) in one direction and $0.189$ bits in the other, and that of a coin from itself is $0$. The average over the four choices is
>
> $$\frac{0.208 + 0.189 + 0 + 0}{4} \approx 0.099 \text{ bits}. \tag{19}$$
>
> By [Lemma 2](#lem-mutual-information-pairwise), one flip gives at most $0.099$ bits about which coin was drawn. The [mutual information](mutual-information.llms.md#def-mutual-information) is $0.049$ bits.

> **NOTE:**
>
> **Theorem 2 (Few observations cannot tell many similar distributions apart)**  
>
> Let $p_1, \ldots, p_m$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that give positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to the same [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), where $m$ is at least $2$. The subscript of $p_x$ says which [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) it is. Suppose that every [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}$ is at most $d$ [bits](entropy.llms.md#def-bit). Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$, and given $X = x$, let $Y$ be $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) from $p_x$. Every [guess](#def-guess) of $X$ from $Y$ has [error probability](#def-guess-error)
>
> $$\delta\ge 1 - \frac{nd + 1}{\log_2 m}.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. Given $X = x$, the [joint mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) of the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is the $n$-fold product ${p_x^{\otimes n}}$. These products give positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to the same lists of [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), so
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &\le \frac{1}{m^2} \sum_{x=1}^{m} \sum_{z=1}^{m} {{D_{\mathrm{KL}}}\mathopen{}\left({p_x^{\otimes n}} \,\Vert\, {p_z^{\otimes n}}\right)\mathclose{}} && \text{(average over pairs)} \\
> &= \frac{1}{m^2} \sum_{x=1}^{m} \sum_{z=1}^{m} n\, {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}} && \text{(divergence of the products)} \\
> &\le nd. && \text{(each divergence is at most } d \text{)}
> \end{aligned}
> \tag{21}$$
>
> The first step is [Lemma 2](#lem-mutual-information-pairwise), applied to the [finitely many](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) lists of $n$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome), and the second is the [divergence of products](testing-two-distributions.llms.md#thm-kl-divergence-n-fold). The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Corollary 1](#cor-fano-uniform) gets smaller as the [mutual information](mutual-information.llms.md#def-mutual-information) grows, so it still holds with $nd$ in place of the mutual information.

> **NOTE:**
>
> **Example 7 (Sixteen loaded dice)**  
>
> A box holds $16$ dice, each with $16$ sides. Each die has one side that comes up twice as often as each of its other sides, and it is a different side for each die. So the more likely side has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2/17$, and each other side has probability $1/17$. Two dice differ on two sides only, so the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of one from another is
>
> $$\frac{2}{17} \log_2 2 + \frac{1}{17} \log_2 \frac{1}{2} = \frac{1}{17} \text{ bits}. \tag{22}$$
>
> Draw a die, each with the same probability, and roll it $17$ times. By [Theorem 2](#thm-fano-observations), every [guess](#def-guess) of which die it is has [error probability](#def-guess-error) at least
>
> $$1 - \frac{17 \cdot \frac{1}{17} + 1}{\log_2 16} = \frac{1}{2}. \tag{23}$$

> **NOTE:**
>
> **Corollary 2 (The observations needed grow with the logarithm of the number of distributions)**  
>
> In [Theorem 2](#thm-fano-observations), let the largest [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) $d$ be positive. The number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that a [guess](#def-guess) with [error probability](#def-guess-error) $\delta$ needs satisfies
>
> $$n\ge \frac{(1 - \delta) \log_2 m - 1}{d}.
> \tag{24}$$

> **NOTE:**
>
> *Proof*. Rearranging [Equation 20](#eq-fano-observations) gives
>
> $$nd + 1 \ge (1 - \delta) \log_2 m.
> \tag{25}$$
>
> Subtract $1$ from both sides, and divide by $d$.

> **NOTE:**
>
> **Example 8 (Finding the one biased coin among many)**  
>
> One of $m$ coins shows heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, and the others are fair. Each is equally likely to be the biased one. One [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is a round in which every coin is flipped once, so a round has $K = 2^m$ possible [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). For example, the coins could be treatments, of which only one works better than the rest.
>
> Let $p_x$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a round when coin $x$ is the biased one. The coins are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so each mass function is a product with one factor for each coin, and the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $p_x / p_z$ is a sum with one term for each coin. If $x \ne z$, then every coin other than $x$ and $z$ has the same factor in both products, and its term is $\log_2 1 = 0$. The terms for coins $x$ and $z$ are left:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_x \,\Vert\, p_z\right)\mathclose{}}
> &= \mathopen{}\left[0.6 \log_2 \tfrac{0.6}{0.5} + 0.4 \log_2 \tfrac{0.4}{0.5}\right]\mathclose{} + \mathopen{}\left[0.5 \log_2 \tfrac{0.5}{0.6} + 0.5 \log_2 \tfrac{0.5}{0.4}\right]\mathclose{} \\
> &= 0.1 \log_2 \tfrac{0.6}{0.5} - 0.1 \log_2 \tfrac{0.4}{0.5} \\
> &= 0.1 \log_2 1.5 \\
> &\approx 0.0585 \text{ bits}.
> \end{aligned}
> \tag{26}$$
>
> This [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is the same for every $x \ne z$, so it is the largest one, $d$.
>
> The more heads a coin shows, the more likely it is to be the biased one. So the best [guess](#def-guess) is the coin with the most heads. Tied coins are equally likely to be the biased one, so it does not matter which of them the guess names. [Figure 2](#fig-fano-sample-size) compares its [error probability](#def-guess-error) with the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Theorem 2](#thm-fano-observations).
>
> Show code
>
> ``` downlit
> # error probability of guessing the coin with the most heads
> best_guess_error <- function(n_rounds, n_coins) {
>   heads <- 0:n_rounds
>   fair_pmf <- dbinom(heads, size = n_rounds, prob = 0.5)
>   fair_cdf <- pbinom(heads, size = n_rounds, prob = 0.5)
>   fair_below <- pmax(0, fair_cdf - fair_pmf)
>   # chance that the guess is the biased coin when it has this many heads
>   win_prob <- ifelse(
>     fair_pmf > 1e-10,
>     yes = (fair_cdf^n_coins - fair_below^n_coins) / (n_coins * fair_pmf),
>     no = fair_cdf^(n_coins - 1)
>   )
>   1 - sum(dbinom(heads, size = n_rounds, prob = 0.6) * win_prob)
> }
> kl_round <- 0.1 * log2(1.5)
> fano_error <- function(n_rounds, n_coins) {
>   pmax(0, 1 - (n_rounds * kl_round + 1) / log2(n_coins))
> }
> rounds <- 0:600
> error_few <- vapply(
>   X = rounds, FUN = best_guess_error, FUN.VALUE = numeric(1), n_coins = 16
> )
> error_many <- vapply(
>   X = rounds, FUN = best_guess_error, FUN.VALUE = numeric(1), n_coins = 1024
> )
> old_par <- par(mar = c(4, 4, 3.5, 1), las = 1)
> plot(
>   x = rounds,
>   y = error_many,
>   type = "l",
>   lwd = 2,
>   col = "#D55E00",
>   ylim = c(0, 1),
>   xlab = "Number of rounds",
>   ylab = "Error probability"
> )
> lines(x = rounds, y = error_few, lwd = 2, col = "#0072B2")
> bound_many <- fano_error(n_rounds = rounds, n_coins = 1024)
> bound_few <- fano_error(n_rounds = rounds, n_coins = 16)
> lines(x = rounds, y = bound_many, lwd = 2, lty = 2, col = "#D55E00")
> lines(x = rounds, y = bound_few, lwd = 2, lty = 2, col = "#0072B2")
> legend(
>   x = "top",
>   inset = c(0, -0.2),
>   xpd = TRUE,
>   ncol = 2,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2, 1, 2),
>   col = c("#D55E00", "#D55E00", "#0072B2", "#0072B2"),
>   legend = c(
>     "best guess, 1024 coins", "lower bound, 1024 coins",
>     "best guess, 16 coins", "lower bound, 16 coins"
>   )
> )
> par(old_par)
> max_error <- 0.1
> needed_few <- min(rounds[error_few <= max_error])
> needed_many <- min(rounds[error_many <= max_error])
> bound_rounds <- function(n_coins) {
>   ceiling(((1 - max_error) * log2(n_coins) - 1) / kl_round)
> }
> ```
>
> [![](fano-inequality_files/figure-html/fano-sample-size-1.svg)](fano-inequality_files/figure-html/fano-sample-size-1.svg "Figure 2: Error probability of the best guess of which coin is biased, and the lower bound on it from Fano’s inequality. Where the formula for the bound is negative, the figure shows 0.")
>
> Figure 2: [Error probability](#def-guess-error) of the best [guess](#def-guess) of which coin is biased, and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on it from Fano’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality). Where the formula for the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is negative, the figure shows $0$.
>
> For an [error probability](#def-guess-error) of at most $0.1$, [Corollary 2](#cor-fano-sample-size) says that at least $45$ rounds are needed with $16$ coins, and at least $137$ with $1024$ coins. The best [guess](#def-guess) needs $254$ and $525$ rounds. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is correct but well below the number needed. Both grow slowly: with $64$ times as many coins, the bound is about $3$ times as large, and the best guess needs about twice as many rounds.

> **NOTE:**
>
> *Remark 1* (The bound also holds for the worst case).
>
> In [Theorem 2](#thm-fano-observations), $X$ is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set), so $\delta$ is the average of the [error probabilities](#def-guess-error) under $p_1, \ldots, p_m$. In many problems nobody draws $X$: one of the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is the true one, and we do not know which. The largest of $m$ numbers is at least their average, so for every [guess](#def-guess), at least one of the $m$ distributions gives an error probability at least as large as the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).

> **NOTE:**
>
> **Exercise 1 (Guessing an object from yes-or-no answers)** One of $m \ge 2$ objects is chosen, each with the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). You ask $r$ yes-or-no questions about it. Each question may depend on the replies to the earlier ones. Then you [guess](#def-guess) the object.
>
> Show from [Corollary 1](#cor-fano-uniform) that your [error probability](#def-guess-error) is at least $1 - (r + 1) / \log_2 m$.

> **NOTE:**
>
> *Solution 1*. Let $X$ be the object, and let $Y$ be the list of $r$ replies. There are at most $2^r$ lists, so
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} && \text{(information as a reduction in entropy)} \\
> &\le {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} && \text{(conditional entropy is nonnegative)} \\
> &\le \log_2 2^r && \text{(at most } 2^r \text{ values)} \\
> &= r. && \text{(simplify)}
> \end{aligned}
> \tag{27}$$
>
> The first step is the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction), and the third holds because [the entropy is at most the logarithm of the number of values](mutual-information.llms.md#thm-entropy-at-most-log-values). The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Corollary 1](#cor-fano-uniform) gets smaller as the [mutual information](mutual-information.llms.md#def-mutual-information) grows, so it still holds with $r$ in place of the mutual information.

> **NOTE:**
>
> **Exercise 2 (Counting the possible guesses gives a better bound)** In [Exercise 1](#exr-fano-yes-no), each list of replies leads to one [guess](#def-guess).
>
> Count the possible guesses to show that your [error probability](#def-guess-error) is at least $1 - 2^r / m$.

> **NOTE:**
>
> *Solution 2*. The [guess](#def-guess) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the list of replies, so it takes at most $2^r$ values. A guess can be right only if the object is one of those values. Each object has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/m$, so the guess is right with probability at most $2^r / m$, and the [error probability](#def-guess-error) is at least $1 - 2^r / m$.
>
> For $m = 1024$ objects and $r = 5$ questions, the counting [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is $1 - 32/1024 \approx 0.97$, and the bound from [Exercise 1](#exr-fano-yes-no) is $1 - 6/10 = 0.4$. Counting does better here, but it uses only the number of lists. Suppose that there are $200$ questions, and that each reply is true with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.6$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. Now $2^{200} / 1024$ is far above $1$, and the counting bound says nothing. False replies carry less [information](mutual-information.llms.md#def-mutual-information), at most $1 - {h\mathopen{}\left(0.6\right)\mathclose{}} \approx 0.029$ [bits](entropy.llms.md#def-bit) each, where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). So [Corollary 1](#cor-fano-uniform) still gives an error probability of at least $1 - (200 \cdot 0.029 + 1) / 10 \approx 0.32$.

> **NOTE:**
>
> **Exercise 3 (The uncertainty left by a weather app)** A weather app names one of four kinds of weather for tomorrow. The app is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.25$.
>
> What is the largest [conditional entropy](entropy.llms.md#def-conditional-entropy), in [bits](entropy.llms.md#def-bit), that the weather can have given what the app says?

> **NOTE:**
>
> *Solution 3*. The largest [conditional entropy](entropy.llms.md#def-conditional-entropy) is about $1.21$ [bits](entropy.llms.md#def-bit). What the app says is a [guess](#def-guess) of the weather with [error probability](#def-guess-error) $0.25$. [Theorem 1](#thm-fano) for four kinds of weather gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound)
>
> $$-0.25 \log_2 0.25 - 0.75 \log_2 0.75 + 0.25 \log_2 3 \approx 0.500 + 0.311 + 0.396 = 1.207.
> \tag{28}$$
>
> The conditional entropy can equal this bound. Whatever the app says, let the kind that it names have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.75$, and let each of the other three kinds have probability $0.25 / 3$.

> **NOTE:**
>
> **Exercise 4 (Rolls for sixteen dice)** Take the box of dice in [Example 7](#exm-fano-observations). We want to [guess](#def-guess) which die was drawn with [error probability](#def-guess-error) at most $0.1$.
>
> How many rolls does [Corollary 2](#cor-fano-sample-size) say that we need at least?

> **NOTE:**
>
> *Solution 4*. At least $45$ rolls are needed. For $16$ dice the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) in the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is $4$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of each die from another is $1/17$ [bits](entropy.llms.md#def-bit). So [Corollary 2](#cor-fano-sample-size) gives
>
> $$n\ge \frac{(1 - 0.1) \cdot 4 - 1}{1/17} = 17 \cdot 2.6 = 44.2.
> \tag{29}$$
>
> The next whole number is $45$.

> **NOTE:**
>
> *Remark 2* (Sources, and when the lower bound says nothing). Section 2.3.2 of Duchi ([2026](#ref-duchi2026information)) states more general forms of [Theorem 1](#thm-fano) and [Corollary 1](#cor-fano-uniform), as results 2.3.3 and 2.3.4. Example 2.3.5 there covers the yes-or-no questions of [Exercise 1](#exr-fano-yes-no). Section 9.4.1 there gives [Lemma 2](#lem-mutual-information-pairwise) as [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) (9.4.5), and combines it with a [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on every [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), as [Theorem 2](#thm-fano-observations) does.
>
> The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Corollary 1](#cor-fano-uniform) is positive only if the [mutual information](mutual-information.llms.md#def-mutual-information) is less than $\log_2 m - 1$ [bits](entropy.llms.md#def-bit). For $m = 2$ that never happens, because $\log_2 2 - 1 = 0$. For two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), use the [bound for a test between two distributions](testing-two-distributions.llms.md#thm-testing-sample-size) instead.

# 4 Messages sent through a noisy channel

> **NOTE:**
>
> **Lemma 3 (The outputs carry at most the capacity per use)**  
>
> Let $W$ be a [random](https://morrison-lab.github.io/pds/notation.html#def-random) message sent with an $(M, n)$ [channel code](channel-capacity.llms.md#def-channel-code), over a [discrete memoryless channel](channel-capacity.llms.md#def-channel) with [capacity](channel-capacity.llms.md#def-channel-capacity) $C$. The [mutual information](mutual-information.llms.md#def-mutual-information) between the message and the $n$ outputs is at most $n$ times the capacity:
>
> $${\mathbb{I}\mathopen{}\left(W ; (Y_1, \ldots, Y_n)\right)\mathclose{}} \le n C. \tag{30}$$

> **NOTE:**
>
> *Proof*. Let $X_j$ be the [input](channel-capacity.llms.md#def-channel) at use $j$. The [code](channel-capacity.llms.md#def-channel-code) makes it a function of the message, $X_j = x_j(W)$.
>
> **The outputs together.** The [chain rule for entropy](chain-rules.llms.md#thm-entropy-chain-rule-n) and [conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy) give
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y_1, \ldots, Y_n\right)\mathclose{}}
> &= \sum_{j=1}^n{\mathbb{H}\mathopen{}\left(Y_j \mid Y_1, \ldots, Y_{j-1}\right)\mathclose{}} \\
> &\le \sum_{j=1}^n{\mathbb{H}\mathopen{}\left(Y_j\right)\mathclose{}}.
> \end{aligned}
> \tag{31}$$
>
> **The outputs given the message.** Given $W = w$, the inputs are the fixed codeword of $w$, so the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a list of outputs is the product of the $p(y_j \mid x_j(w))$. The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) of the list is then the sum of the surprisals, and averaging over the outputs and the messages gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y_1, \ldots, Y_n \mid W\right)\mathclose{}}
> &= \sum_{j=1}^n{\mathbb{E}\mathopen{}\left[-\log_2 p(Y_j \mid X_j)\right]\mathclose{}} \\
> &= \sum_{j=1}^n{\mathbb{H}\mathopen{}\left(Y_j \mid X_j\right)\mathclose{}}.
> \end{aligned}
> \tag{32}$$
>
> **The difference.** Subtract the second from the first, with the [reduction formula for mutual information](mutual-information.llms.md#thm-mutual-information-reduction) on both sides:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(W ; (Y_1, \ldots, Y_n)\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y_1, \ldots, Y_n\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y_1, \ldots, Y_n \mid W\right)\mathclose{}} \\
> &\le \sum_{j=1}^n\mathopen{}\left[{\mathbb{H}\mathopen{}\left(Y_j\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y_j \mid X_j\right)\mathclose{}}\right]\mathclose{} \\
> &= \sum_{j=1}^n{\mathbb{I}\mathopen{}\left(X_j ; Y_j\right)\mathclose{}} \\
> &\le n C,
> \end{aligned}
> \tag{33}$$
>
> because the [capacity](channel-capacity.llms.md#def-channel-capacity) is the largest mutual information between one input and its output.

> **NOTE:**
>
> **Example 9 (Sending one digit twice)**  
>
> Send a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digit $W$ twice through the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$. The [capacity](channel-capacity.llms.md#def-channel-capacity) is about $0.531$ [bits](entropy.llms.md#def-bit) per use, so by [Lemma 3](#lem-information-through-a-channel) the two outputs carry at most about $1.062$ bits about the digit. They carry less, because the second copy partly repeats the first. Each output list has probability
>
> $$\begin{aligned}
> \mathbb{P}(Y_1 = 0, Y_2 = 0) = \mathbb{P}(Y_1 = 1, Y_2 = 1) &= \frac{0.9^2 + 0.1^2}{2} = 0.41, \\
> \mathbb{P}(Y_1 = 0, Y_2 = 1) = \mathbb{P}(Y_1 = 1, Y_2 = 0) &= 0.9 \cdot 0.1 = 0.09.
> \end{aligned}
> \tag{34}$$
>
> The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the list is about $1.680$ bits. Given the digit, each output has entropy ${h\mathopen{}\left(0.1\right)\mathclose{}} \approx 0.469$ bits, so the [mutual information](mutual-information.llms.md#def-mutual-information) is about $1.680 - 2 \cdot 0.469 = 0.742$ bits.

> **NOTE:**
>
> **Theorem 3 (Codes far above capacity are often wrong)**  
>
> Let a [discrete memoryless channel](channel-capacity.llms.md#def-channel) have [capacity](channel-capacity.llms.md#def-channel-capacity) $C$, and let an $(M, n)$ [channel code](channel-capacity.llms.md#def-channel-code) for it have a positive [rate](channel-capacity.llms.md#def-code-rate) $R$. The larger the rate is, compared with the capacity, the larger the least possible [average probability of error](random-codes.llms.md#def-average-probability-of-error):
>
> $${\bar{\lambda}}\ge 1 - \frac{C}{R} - \frac{1}{nR}. \tag{35}$$

> **NOTE:**
>
> *Proof*. Let the message $W$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on the $M$ messages. Then the [average probability of error](random-codes.llms.md#def-average-probability-of-error) ${\bar{\lambda}}$ is the [error probability](#def-guess-error) of the decoder’s [guess](#def-guess) of $W$. The [rate](channel-capacity.llms.md#def-code-rate) of the [code](channel-capacity.llms.md#def-channel-code) is positive, so there are at least two messages. Their number comes from the rate:
>
> $$\log_2 M = nR. \tag{36}$$
>
> Then
>
> $$\begin{aligned}
> {\bar{\lambda}}
> &\ge 1 - \frac{{\mathbb{I}\mathopen{}\left(W ; (Y_1, \ldots, Y_n)\right)\mathclose{}} + 1}{\log_2 M} && \text{(Fano's inequality)} \\
> &\ge 1 - \frac{nC + 1}{nR} && \text{(capacity per use)} \\
> &= 1 - \frac{C}{R} - \frac{1}{nR}. && \text{(split the fraction)}
> \end{aligned}
> \tag{37}$$
>
> The first step is [Corollary 1](#cor-fano-uniform), and the second is [Lemma 3](#lem-information-through-a-channel).

> **NOTE:**
>
> **Example 10 (The least error at each rate)**  
>
> Take the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, whose [capacity](channel-capacity.llms.md#def-channel-capacity) is about $0.531$ [bits](entropy.llms.md#def-bit) per use. [Figure 3](#fig-codes-above-capacity) draws the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) of [Theorem 3](#thm-codes-above-capacity) against the [rate](channel-capacity.llms.md#def-code-rate), for [codes](channel-capacity.llms.md#def-channel-code) that use the channel $20$ and $1000$ times.
>
> Show code
>
> ``` downlit
> capacity <- 1 + 0.1 * log2(0.1) + 0.9 * log2(0.9)
> rates <- seq(0.01, 1, by = 0.005)
> least_error <- function(n_uses) {
>   pmax(0, 1 - capacity / rates - 1 / (n_uses * rates))
> }
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = rates,
>   y = least_error(1000),
>   type = "l",
>   lwd = 2.5,
>   col = "#D55E00",
>   xlim = c(0, 1),
>   ylim = c(0, 0.6),
>   bty = "l",
>   xlab = "Rate (bits per channel use)",
>   ylab = "Lower bound on the average error"
> )
> lines(x = rates, y = least_error(20), lwd = 2.5, lty = 2, col = "#0072B2")
> abline(v = capacity, lty = 3, col = "gray40")
> text(x = capacity, y = 0.55, labels = "capacity", pos = 2, col = "gray25")
> legend(
>   x = "topleft",
>   bty = "n",
>   lwd = 2.5,
>   lty = 1:2,
>   col = c("#D55E00", "#0072B2"),
>   legend = c("1000 uses", "20 uses")
> )
> par(old_par)
> ```
>
> [![Line chart of a lower bound on the average error against the rate, from 0 to 1. A vertical dotted line marks the capacity, about 0.53. The curve for 1000 uses is 0 up to the capacity and then rises to about 0.47 at rate 1. The curve for 20 uses starts to rise a little later, at rate 0.58, and reaches about 0.42.](fano-inequality_files/figure-html/codes-above-capacity-1.svg)](fano-inequality_files/figure-html/codes-above-capacity-1.svg "Figure 3: The lower bound of Theorem 3 on the average probability of error. Where the formula is negative, the figure shows 0.")
>
> Figure 3: The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) of [Theorem 3](#thm-codes-above-capacity) on the [average probability of error](random-codes.llms.md#def-average-probability-of-error). Where the formula is negative, the figure shows $0$.
>
> At [rate](channel-capacity.llms.md#def-code-rate) $1$ every list of $n$ digits is a codeword, so nothing is left over to correct mistakes, and long [codes](channel-capacity.llms.md#def-channel-code) are wrong at least about $47\%$ of the time. Below the [capacity](channel-capacity.llms.md#def-channel-capacity) the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) says nothing, and [codes with few errors exist](random-codes.llms.md#thm-random-coding-bound).

[Theorem 3](#thm-codes-above-capacity) proves part 2 of the [noisy-channel coding theorem](channel-capacity.llms.md#thm-channel-coding).

> **NOTE:**
>
> *Proof*.
>
> Let $C$ be the [capacity](channel-capacity.llms.md#def-channel-capacity), and suppose that $R > C$. A [channel code](channel-capacity.llms.md#def-channel-code) with ${\mathopen{}\left\lceil 2^{nR}\right\rceil\mathclose{}}$ messages has a [rate](channel-capacity.llms.md#def-code-rate) of at least $R$, and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) of [Theorem 3](#thm-codes-above-capacity) grows with the rate. The [maximal probability of error](channel-capacity.llms.md#def-maximal-probability-of-error) is at least the [average probability of error](random-codes.llms.md#def-average-probability-of-error), so
>
> $$\lambda^{\mathopen{}\left(n\right)\mathclose{}} \ge 1 - \frac{C}{R} - \frac{1}{nR}. \tag{38}$$
>
> As $n$ grows, the right side tends to $1 - C / R$, which is positive. So $\lambda^{\mathopen{}\left(n\right)\mathclose{}}$ does not tend to $0$. [Codes](channel-capacity.llms.md#def-channel-code) whose maximal probability of error does tend to $0$ therefore have $R \le C$.

> **NOTE:**
>
> **Exercise 5 (A code at twice the capacity)**  
>
> A [channel code](channel-capacity.llms.md#def-channel-code) has a [rate](channel-capacity.llms.md#def-code-rate) of twice the [capacity](channel-capacity.llms.md#def-channel-capacity) $C$ of its channel, where $C > 0$.
>
> Find the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) of the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Theorem 3](#thm-codes-above-capacity) as the number $n$ of channel uses grows.

> **NOTE:**
>
> *Solution 5*.
>
> Put $R = 2C$ in the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) of [Theorem 3](#thm-codes-above-capacity):
>
> $$\begin{aligned}
> {\bar{\lambda}}
> &\ge 1 - \frac{C}{2C} - \frac{1}{2nC} \\
> &= \frac{1}{2} - \frac{1}{2nC}.
> \end{aligned}
> \tag{39}$$
>
> As $n$ grows, the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) tends to $1/2$. A long [code](channel-capacity.llms.md#def-channel-code) at twice the [capacity](channel-capacity.llms.md#def-channel-capacity) is wrong at least about half of the time.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 2.3.2 and 9.4](#ref-duchi2026information)): [Fano’s inequality](fano-inequality.llms.md#thm-fano) and [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) from it. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, secs. 2.10 and 7.9](#ref-cover2006elements)): [Fano’s inequality](fano-inequality.llms.md#thm-fano) and its use for [channel codes](channel-capacity.llms.md#def-channel-code) above the [capacity](channel-capacity.llms.md#def-channel-capacity).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Back to top
