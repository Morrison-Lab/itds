# Exponential weights, and learning from a sample

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

For the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), [a mixture of experts does almost as well as the best of them](online-learning.llms.md#thm-mixture-regret). The mixture gives more [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) to the experts with smaller [total scores](online-learning.llms.md#def-total-logarithmic-score). This page uses the same kind of weights for every [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) with values between $0$ and $1$. Then it uses the mixture to learn a [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) from a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).

# 1 Exponential weights

> **NOTE:**
>
> **Definition 1 (Exponential weights)**  
>
> Let $N$ [experts](online-learning.llms.md#def-expert) have [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) in every round, and let ${\ell_{t}\mathopen{}\left(j\right)\mathclose{}}$ be the loss of expert $j$ in round $t$. Let the learning rate $\alpha$ be a positive number. The **exponential weights** in round $t$ are
>
> $${{w_{t}}\mathopen{}\left(j\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{{\operatorname{exp}\mathopen{}\left\{-\alpha\sum_{s < t} {\ell_{s}\mathopen{}\left(j\right)\mathclose{}}\right\}\mathclose{}}}{\sum_{i=1}^{N} {\operatorname{exp}\mathopen{}\left\{-\alpha\sum_{s < t} {\ell_{s}\mathopen{}\left(i\right)\mathclose{}}\right\}\mathclose{}}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Exponential weights of two experts)**  
>
> Let two [experts](online-learning.llms.md#def-expert) have [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) that add to $1$ and $3$ so far, and let $\alpha= 0.5$. The [exponential weight](#def-exponential-weights) of the first expert is
>
> $$\frac{\text{e}^{-0.5}}{\text{e}^{-0.5} + \text{e}^{-1.5}} \approx 0.731.
> \tag{2}$$

> **NOTE:**
>
> **Theorem 1 (The weights of a mixture forecaster are exponential weights with learning rate one)** Let the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of an [expert](online-learning.llms.md#def-expert) be its [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), and let $\alpha= 1$. Let the first [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) of a [mixture forecaster](online-learning.llms.md#def-mixture-forecaster) be equal. Then its [weights in every round](online-learning.llms.md#thm-mixture-weights) are the [exponential weights](#def-exponential-weights):
>
> $${{w_{t}}\mathopen{}\left(j\right)\mathclose{}} = \frac{{\operatorname{exp}\mathopen{}\left\{-\sum_{s < t} {L\mathopen{}\left({p_{j}}, y_s\right)\mathclose{}}\right\}\mathclose{}}}{\sum_{i=1}^{N} {\operatorname{exp}\mathopen{}\left\{-\sum_{s < t} {L\mathopen{}\left({p_{i}}, y_s\right)\mathclose{}}\right\}\mathclose{}}}.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. The [total score](online-learning.llms.md#def-total-logarithmic-score) of an [expert](online-learning.llms.md#def-expert) is [the surprisal of the past](online-learning.llms.md#thm-total-logarithmic-score), so $\text{e}$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of minus this score is the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the expert gives to the past. So the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) in [Equation 3](#eq-mixture-exponential-weights) is ${{p_{j}}\mathopen{}\left({y_{<t}}\right)\mathclose{}}$. The [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) in the [mixture forecaster](online-learning.llms.md#def-mixture-forecaster) is the first weight times this probability, divided by the sum of these products. The equal first weights cancel, which leaves the same [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction).

> **NOTE:**
>
> **Example 2 (The weights of three coins)**  
>
> [Three coins](online-learning.llms.md#exm-expert) give the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$ the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.0064$, $0.0625$, and $0.1024$. Their [total logarithmic scores](online-learning.llms.md#def-total-logarithmic-score) are $5.05$, $2.77$, and $2.28$. With $\alpha= 1$, the [exponential weights](#def-exponential-weights) for the fifth round are $0.037$, $0.365$, and $0.598$. These [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) are the three probabilities divided by their sum $0.1713$.

> **NOTE:**
>
> **Theorem 2 (The expected loss of exponential weights is close to the loss of the best expert)** Fix the [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of $N$ [experts](online-learning.llms.md#def-expert) for $n$ rounds, and let them all be in $\mathopen{}\left[0, 1\right]\mathclose{}$. In every round, let a learner draw one expert with the [exponential weights](#def-exponential-weights) as [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and let the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) $J_{t}$ be the index of this expert. The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) sum of the losses of the learner is at most the sum of the losses of the best expert plus two terms:
>
> $${\mathbb{E}\mathopen{}\left[\sum_{t=1}^{n} {\ell_{t}\mathopen{}\left(J_{t}\right)\mathclose{}}\right]\mathclose{}} \le \min_{j} \sum_{t=1}^{n} {\ell_{t}\mathopen{}\left(j\right)\mathclose{}} + \frac{{\ln\mathopen{}\left(N\right)\mathclose{}}}{\alpha} + \frac{\alpha n}{8}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let ${A\mathopen{}\left(t\right)\mathclose{}}$ be the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) in [Equation 1](#eq-exponential-weights). From one round to the next, each term of the denominator is multiplied by $\text{e}$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $-\alpha$ times a [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function). Divide by the old denominator:
>
> $${A\mathopen{}\left(t+ 1\right)\mathclose{}} - {A\mathopen{}\left(t\right)\mathclose{}} = {\ln\mathopen{}\left(\sum_{j=1}^{N} {{w_{t}}\mathopen{}\left(j\right)\mathclose{}} {\operatorname{exp}\mathopen{}\left\{-\alpha{\ell_{t}\mathopen{}\left(j\right)\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}}.
> \tag{5}$$
>
> The sum is the [expected value](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of ${\operatorname{exp}\mathopen{}\left\{-\alpha{\ell_{t}\mathopen{}\left(J_{t}\right)\mathclose{}}\right\}\mathclose{}}$. [Hoeffding’s lemma](https://morrison-lab.github.io/pds/limit-theorems.html#lem-hoeffding) [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) it, because the loss is in $\mathopen{}\left[0, 1\right]\mathclose{}$:
>
> $${A\mathopen{}\left(t+ 1\right)\mathclose{}} - {A\mathopen{}\left(t\right)\mathclose{}} \le -\alpha{\mathbb{E}\mathopen{}\left[{\ell_{t}\mathopen{}\left(J_{t}\right)\mathclose{}}\right]\mathclose{}} + \frac{\alpha^2}{8}.
> \tag{6}$$
>
> Add these [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) over the rounds. The first denominator is $N$, so
>
> $${A\mathopen{}\left(n+ 1\right)\mathclose{}} - {\ln\mathopen{}\left(N\right)\mathclose{}} \le -\alpha{\mathbb{E}\mathopen{}\left[\sum_{t=1}^{n} {\ell_{t}\mathopen{}\left(J_{t}\right)\mathclose{}}\right]\mathclose{}} + \frac{\alpha^2 n}{8}.
> \tag{7}$$
>
> The last denominator is at least its term for the best [expert](online-learning.llms.md#def-expert):
>
> $${A\mathopen{}\left(n+ 1\right)\mathclose{}} \ge -\alpha\min_{j} \sum_{t=1}^{n} {\ell_{t}\mathopen{}\left(j\right)\mathclose{}}.
> \tag{8}$$
>
> Combine the last two inequalities, and divide by $\alpha$.

> **NOTE:**
>
> **Example 3 (Wrong guesses about Old Faithful)** [Three experts](online-learning.llms.md#exm-mixture-regret) [forecast](proper-scoring-rules.llms.md#def-probability-forecast) whether each of $272$ eruptions of a geyser is long ([Härdle 1991](#ref-hardle1991smoothing)). Let the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of an expert be $1$ minus the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that it gave to the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). This loss is the probability of a wrong [guess](fano-inequality.llms.md#def-guess) if the expert draws its guess from its [forecast](proper-scoring-rules.llms.md#def-probability-forecast). In every round, a learner draws one expert with the [exponential weights](#def-exponential-weights), as in [Theorem 2](#thm-exponential-weights-regret).
>
> The [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of the best expert add to 120.5. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Equation 4](#eq-exponential-weights-regret) on the extra loss of the learner is smallest when its two terms are equal:
>
> $$\alpha= \sqrt{\frac{8 {\ln\mathopen{}\left(N\right)\mathclose{}}}{n}}.
> \tag{9}$$
>
> Here, this [learning rate](#def-exponential-weights) is 0.18, and the bound is 12.2. With this choice, the extra loss is only 4. [Figure 1](#fig-exponential-weights-regret) shows that a larger learning rate does better on these [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), although the bound grows.
>
> Show code
>
> ``` downlit
> rate <- exp(seq(log(0.02), log(2), length.out = 60))
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = rate,
>   y = cbind(vapply(rate, extra_loss, numeric(1)), bound_at(rate)),
>   type = "l",
>   log = "x",
>   lty = c(1, 2),
>   lwd = 2,
>   col = c("#0072B2", "#D55E00"),
>   ylim = c(0, 70),
>   xlab = "Learning rate",
>   ylab = "Total loss above the best expert"
> )
> legend(
>   "top",
>   legend = c("extra loss", "bound"),
>   col = c("#0072B2", "#D55E00"),
>   lty = c(1, 2),
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.14),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](exponential-weights_files/figure-html/exponential-weights-regret-1.svg)](exponential-weights_files/figure-html/exponential-weights-regret-1.svg "Figure 1: The solid curve is the extra loss of the learner on the Old Faithful data. The dashed curve is its bound.")
>
> Figure 1: The solid curve is the extra [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of the learner on the Old Faithful [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). The dashed curve is its [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

# 2 Learning from a sample

> **NOTE:**
>
> **Theorem 3 (The average of the sequential forecasts is close to the true distribution)** Let each of $N$ [experts](online-learning.llms.md#def-expert) give the same [forecast](proper-scoring-rules.llms.md#def-probability-forecast) ${p_{j}}$ in every round. Fix one expert $k$. Let the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $Y_1, \ldots, Y_{n}$ be [independent and identically distributed](https://morrison-lab.github.io/pds/independence.html#def-iid) with the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) ${p_{k}}$ of this expert. Let $q$ be the [mixture forecaster](online-learning.llms.md#def-mixture-forecaster) with equal [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight), and average its forecasts over the rounds:
>
> $${\bar{q}}\mathopen{}\left(y\right)\mathclose{} \stackrel{\text{def}}{=}\frac{1}{n} \sum_{t=1}^{n} {q\mathopen{}\left(y\mid{Y_{<t}}\right)\mathclose{}}.
> \tag{10}$$
>
> The [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of this average from the true mass function is at most ${\ln\mathopen{}\left(N\right)\mathclose{}} / n$:
>
> $${\mathbb{E}\mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left({p_{k}} \,\Vert\, {\bar{q}}\right)\mathclose{}}\right]\mathclose{}} \le \frac{{\ln\mathopen{}\left(N\right)\mathclose{}}}{n}.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. An average over the rounds is an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation): choose one round, and give every round the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) the positive numbers, so [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of an average by the average divergence:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left({p_{k}} \,\Vert\, {\bar{q}}\right)\mathclose{}} \le \frac{1}{n} \sum_{t=1}^{n} {{D_{\mathrm{KL}}}\mathopen{}\left({p_{k}} \,\Vert\, {q\mathopen{}\left(\cdot \mid{Y_{<t}}\right)\mathclose{}}\right)\mathclose{}}.
> \tag{12}$$
>
> The [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $Y_{t}$ is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the past, so
>
> $${\mathbb{E}\mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left({p_{k}} \,\Vert\, {q\mathopen{}\left(\cdot \mid{Y_{<t}}\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{{{p_{k}}\mathopen{}\left(Y_{t}\right)\mathclose{}}}{{q\mathopen{}\left(Y_{t} \mid{Y_{<t}}\right)\mathclose{}}}\right)\mathclose{}}\right]\mathclose{}}.
> \tag{13}$$
>
> Add the [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on the right side over the rounds. Their sum is the [total logarithmic score](online-learning.llms.md#def-total-logarithmic-score) of $q$ minus that of [expert](online-learning.llms.md#def-expert) $k$. This difference is at most the [regret](online-learning.llms.md#def-regret) of $q$, which is [at most](online-learning.llms.md#thm-mixture-regret) ${\ln\mathopen{}\left(N\right)\mathclose{}}$. Divide by $n$.

> **NOTE:**
>
> **Example 4 (Learning a coin from one hundred candidates)**  
>
> Let the [experts](online-learning.llms.md#def-expert) be $100$ coins, and let one of them make $1000$ tosses. By [Theorem 3](#thm-online-to-batch), the averaged [forecast](proper-scoring-rules.llms.md#def-probability-forecast) has an [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of at most ${\ln\mathopen{}\left(100\right)\mathclose{}} / 1000 \approx 0.0046$ [nats](entropy.llms.md#def-nat) from the coin.
>
> For two coins, the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is the difference between their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a one. By [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) and [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#cor-jensen-expectation-concave) for the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root), the expected difference is at most $\sqrt{0.0046 / 2} \approx 0.048$.

# 3 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). Freund and Schapire ([1997](#ref-freund1997decision)) introduced the [exponential weights](#def-exponential-weights) for general [bounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), under the name Hedge. Chapter 2 of Cesa-Bianchi and Lugosi ([2006](#ref-cesabianchi2006prediction)) proves [Theorem 2](#thm-exponential-weights-regret) with [Hoeffding’s lemma](https://morrison-lab.github.io/pds/limit-theorems.html#lem-hoeffding). Duchi ([2026](#ref-duchi2026information), equation 17.0.3) turns a sequential method into one for a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) when the loss is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). [Theorem 3](#thm-online-to-batch) is this step for the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score).

> **NOTE:**
>
> **Exercise 1 (A learning rate that favors the better expert)** As in [Example 1](#exm-exponential-weights), the [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of two [experts](online-learning.llms.md#def-expert) add to $1$ and $3$ so far.
>
> Find the [learning rate](#def-exponential-weights) $\alpha$ that gives the first expert an [exponential weight](#def-exponential-weights) of $0.9$.

> **NOTE:**
>
> *Solution 1*. The [exponential weight](#def-exponential-weights) of the first [expert](online-learning.llms.md#def-expert) is
>
> $$\frac{{\operatorname{exp}\mathopen{}\left\{-\alpha\right\}\mathclose{}}}{{\operatorname{exp}\mathopen{}\left\{-\alpha\right\}\mathclose{}} + {\operatorname{exp}\mathopen{}\left\{-3\alpha\right\}\mathclose{}}}
> = \frac{1}{1 + {\operatorname{exp}\mathopen{}\left\{-2\alpha\right\}\mathclose{}}}.
> \tag{14}$$
>
> It is $0.9$ when $1 + {\operatorname{exp}\mathopen{}\left\{-2\alpha\right\}\mathclose{}} = 10 / 9$, which is the same as ${\operatorname{exp}\mathopen{}\left\{-2\alpha\right\}\mathclose{}} = 1 / 9$. Take [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm):
>
> $$\alpha= \frac{{\ln\mathopen{}\left(9\right)\mathclose{}}}{2} \approx 1.10.
> \tag{15}$$
>
> [Figure 2](#fig-learning-rate-for-weight) shows this [learning rate](#def-exponential-weights). With a learning rate close to $0$, the past hardly matters, and both [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) are close to $0.5$. As the learning rate grows, the weight of the first expert approaches $1$.
>
> Show code
>
> ``` downlit
> rate <- seq(0, 3, by = 0.02)
> target_rate <- log(9) / 2
> old_par <- par(mar = c(4.5, 4.5, 1, 1), las = 1)
> plot(
>   x = rate,
>   y = 1 / (1 + exp(-2 * rate)),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0.5, 1),
>   xlab = "Learning rate",
>   ylab = "Weight of the first expert"
> )
> segments(
>   x0 = c(target_rate, 0),
>   y0 = c(0.5, 0.9),
>   x1 = target_rate,
>   y1 = 0.9,
>   lty = 2
> )
> points(x = target_rate, y = 0.9, pch = 19)
> par(old_par)
> ```
>
> [![A curve of the first expert's weight against the learning rate from 0 to 3. It rises from 0.5 at rate 0 and levels off just below 1. Dashed lines mark the weight 0.9 at a rate of about 1.1.](exponential-weights_files/figure-html/learning-rate-for-weight-1.svg)](exponential-weights_files/figure-html/learning-rate-for-weight-1.svg "Figure 2: The exponential weight of the first expert against the learning rate. The dot marks the weight 0.9.")
>
> Figure 2: The [exponential weight](#def-exponential-weights) of the first [expert](online-learning.llms.md#def-expert) against the [learning rate](#def-exponential-weights). The dot marks the [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) $0.9$.

> **NOTE:**
>
> **Exercise 2 (Enough tosses to learn a coin)** Let the [experts](online-learning.llms.md#def-expert) be $1000$ coins, and let one of them make the tosses.
>
> Find a number of tosses that makes the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [Theorem 3](#thm-online-to-batch) at most $0.01$ [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> *Solution 2*. By [Equation 11](#eq-online-to-batch), it is enough that ${\ln\mathopen{}\left(1000\right)\mathclose{}} / n\le 0.01$. This [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is the same as
>
> $$n\ge \frac{{\ln\mathopen{}\left(1000\right)\mathclose{}}}{0.01}.
> \tag{16}$$
>
> The right side is about $690.8$, so $691$ tosses are enough. Ten times as many coins would need only ${\ln\mathopen{}\left(10\right)\mathclose{}} / 0.01 \approx 230$ more tosses.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, chap. 17](#ref-duchi2026information)): sequential methods for [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), and their use on a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cesa-Bianchi and Lugosi ([2006, chap. 2](#ref-cesabianchi2006prediction)): [exponential weights](exponential-weights.llms.md#def-exponential-weights) and their [regret](online-learning.llms.md#def-regret).

# References

Cesa-Bianchi, Nicolò, and Gábor Lugosi. 2006. *Prediction, Learning, and Games*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511546921>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Freund, Yoav, and Robert E. Schapire. 1997. “A Decision-Theoretic Generalization of on-Line Learning and an Application to Boosting.” *Journal of Computer and System Sciences* 55 (1): 119–39. <https://doi.org/10.1006/jcss.1997.1504>.

Härdle, Wolfgang. 1991. *Smoothing Techniques: With Implementation in S*. Springer Series in Statistics. Springer. <https://doi.org/10.1007/978-1-4612-4432-5>.

Back to top
