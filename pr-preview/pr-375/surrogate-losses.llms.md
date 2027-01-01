# Surrogate losses for classification

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

A classifier should make few wrong [guesses](fano-inequality.llms.md#def-guess). The number of wrong guesses is hard to minimize, so most methods minimize a [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) [margin loss](#def-margin-loss) instead, such as the logistic [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function). Such a replacement is a [surrogate loss](#def-surrogate-loss). This page asks when minimizing a surrogate loss also brings the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong guess close to its smallest possible value. This probability is the [classification](https://morrison-lab.github.io/sds/classification.html#def-classification) error. The answer depends on [the cost of the wrong sign](#def-wrong-sign-cost). For the logistic loss, the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) this cost. All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).

# 1 Margins

> **NOTE:**
>
> **Definition 1 (Real-valued prediction of a two-valued label)**  
>
> Let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $y$ be $1$ or $-1$. A **real-valued prediction** of the label is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $s$. Its [guess](fano-inequality.llms.md#def-guess) at the label is the sign of $s$:
>
> $${c\mathopen{}\left(s\right)\mathclose{}} \stackrel{\text{def}}{=}
> \begin{cases}
> 1 & \text{if } s\ge 0, \\
> -1 & \text{if } s< 0.
> \end{cases}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Log-odds as predictions)**  
>
> Let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) be $1$ for a person on the Titanic who survived, and $-1$ for a person who died. Take the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of surviving in the person’s group as the [prediction](#def-real-valued-prediction) ([Dawson 1995](#ref-dawson1995unusual)):
>
> - For women and girls, the [prediction](#def-real-valued-prediction) is ${\ln\mathopen{}\left(344 / 126\right)\mathclose{}} \approx 1.004$. Its [guess](fano-inequality.llms.md#def-guess) is that they survived.
> - For men and boys, the prediction is ${\ln\mathopen{}\left(367 / 1364\right)\mathclose{}} \approx -1.313$. Its guess is that they died.

> **NOTE:**
>
> **Definition 2 (Margin)**  
>
> The **margin** of a [real-valued prediction](#def-real-valued-prediction) $s$ for the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $y$ is the product
>
> $$t\stackrel{\text{def}}{=}ys.
> \tag{2}$$
>
> The [guess](fano-inequality.llms.md#def-guess) is correct when the margin is positive, and it is wrong when the margin is negative.

> **NOTE:**
>
> **Example 2 (Margins on the Titanic)**  
>
> The [prediction](#exm-real-valued-prediction) for a man is $-1.313$. The [margin](#def-margin) is $1.313$ if he died, and it is $-1.313$ if he survived.

> **NOTE:**
>
> **Definition 3 (Margin loss)** Let $\varphi$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Let its values never be negative. The **margin loss** that $\varphi$ gives is this [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of a [real-valued prediction](#def-real-valued-prediction) $s$ for the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $y$:
>
> $${L\mathopen{}\left(s, y\right)\mathclose{}} \stackrel{\text{def}}{=}{\varphi\mathopen{}\left(ys\right)\mathclose{}}
> \tag{3}$$
>
> ([Duchi 2026, sec. 16.1](#ref-duchi2026information)).

> **NOTE:**
>
> **Example 3 (Four convex margin losses)** Four [margin losses](#def-margin-loss) are common ([Duchi 2026](#ref-duchi2026information), example 16.1.1):
>
> - the logistic [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) ${\varphi\mathopen{}\left(t\right)\mathclose{}} = {\ln\mathopen{}\left(1 + \text{e}^{-t}\right)\mathclose{}}$,
> - the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) loss ${\varphi\mathopen{}\left(t\right)\mathclose{}} = \text{e}^{-t}$,
> - the hinge loss ${\varphi\mathopen{}\left(t\right)\mathclose{}} = {\max\mathopen{}\left(0, 1 - t\right)\mathclose{}}$,
> - the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) loss ${\varphi\mathopen{}\left(t\right)\mathclose{}} = \frac{1}{2} {\mathopen{}\left(1 - t\right)\mathclose{}}^{2}$.
>
> [Figure 1](#fig-margin-losses) draws them against the [margin](#def-margin). The number of wrong [guesses](fano-inequality.llms.md#def-guess) is a step. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $0$ everywhere except at the jump, so the derivative does not show which way to move a [prediction](#def-real-valued-prediction). The four [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) are [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). Their derivatives are negative at every negative margin, so they show which way to move a wrong prediction.
>
> Show code
>
> ``` downlit
> # four convex margin losses, and the count of wrong guesses
> margin <- seq(-2, 3, length.out = 501)
> losses <- cbind(
>   log1p(exp(-margin)),
>   exp(-margin),
>   pmax(0, 1 - margin),
>   (1 - margin)^2 / 2
> )
> loss_names <- c("logistic", "exponential", "hinge", "squared")
> line_colors <- c("#D55E00", "#0072B2", "#009E73", "#CC79A7")
> line_types <- c(1, 2, 4, 5)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = margin,
>   y = losses,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 3.5),
>   xlab = "Margin",
>   ylab = "Loss"
> )
> segments(x0 = c(-2, 0), y0 = c(1, 0), x1 = c(0, 3), lwd = 3, col = "gray50")
> legend(
>   "topright",
>   legend = c(loss_names, "wrong guess"),
>   col = c(line_colors, "gray50"),
>   lty = c(line_types, 1),
>   lwd = c(2, 2, 2, 2, 3),
>   bty = "n"
> )
> par(old_par)
> ```
>
> [![](surrogate-losses_files/figure-html/margin-losses-1.svg)](surrogate-losses_files/figure-html/margin-losses-1.svg "Figure 1: The colored curves are the four margin losses of Example 3, against the margin. The gray step is the number of wrong guesses.")
>
> Figure 1: The colored curves are the four [margin losses](#def-margin-loss) of [Example 3](#exm-margin-losses), against the [margin](#def-margin). The gray step is the number of wrong [guesses](fano-inequality.llms.md#def-guess).

> **NOTE:**
>
> **Definition 4 (Surrogate loss)**  
>
> Let a method aim for a small [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong [guess](fano-inequality.llms.md#def-guess). A **surrogate loss** is a [margin loss](#def-margin-loss) that the method minimizes in place of this probability.

> **NOTE:**
>
> **Example 4 (Logistic regression as a classifier)**  
>
> [Logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) chooses the model with the smallest sum of logistic [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) on the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). It does not count wrong [guesses](fano-inequality.llms.md#def-guess). A classifier that guesses with the sign of its [prediction](#def-real-valued-prediction) therefore uses the logistic loss as a [surrogate loss](#def-surrogate-loss).

# 2 An entropy gives a convex loss

> **NOTE:**
>
> **Definition 5 (Convex conjugate on the unit interval)**  
>
> Let $\Omega$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) values on $\mathopen{}\left[0, 1\right]\mathclose{}$. Its **convex conjugate on the unit [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval)** is the function of a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $s$ with the value
>
> $${{{\Omega}^{*}}\mathopen{}\left(s\right)\mathclose{}} \stackrel{\text{def}}{=}\sup_{\pi\in \mathopen{}\left[0, 1\right]\mathclose{}} \mathopen{}\left\{s\pi- {\Omega\mathopen{}\left(\pi\right)\mathclose{}}\right\}\mathclose{}
> \tag{4}$$
>
> ([Duchi 2026, sec. 14.1.1](#ref-duchi2026information)).
>
> The [convex conjugate of a divergence generator](divergence-lower-bounds.llms.md#def-divergence-generator-conjugate) is the same construction, with all positive numbers in place of the numbers in $\mathopen{}\left[0, 1\right]\mathclose{}$.

> **NOTE:**
>
> **Example 5 (The conjugate of minus the entropy)**  
>
> Let ${\Omega\mathopen{}\left(\pi\right)\mathclose{}} = \pi{\ln\mathopen{}\left(\pi\right)\mathclose{}} + \mathopen{}\left(1 - \pi\right)\mathclose{} {\ln\mathopen{}\left(1 - \pi\right)\mathclose{}}$, which is minus the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a [label](https://morrison-lab.github.io/sds/classification.html#def-class) with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\pi$ and $1 - \pi$. As usual, $0 {\ln\mathopen{}\left(0\right)\mathclose{}}$ counts as $0$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $s\pi- {\Omega\mathopen{}\left(\pi\right)\mathclose{}}$ in $\pi$ is $s- {\ln\mathopen{}\left(\pi/ \mathopen{}\left(1 - \pi\right)\mathclose{}\right)\mathclose{}}$. It falls as $\pi$ grows, and it is $0$ when $s$ is the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of $\pi$. So $s\pi- {\Omega\mathopen{}\left(\pi\right)\mathclose{}}$ increases up to this $\pi$ and decreases after it. Its largest value is at
>
> $$\pi= \frac{\text{e}^{s}}{1 + \text{e}^{s}}.
> \tag{5}$$
>
> There, ${\Omega\mathopen{}\left(\pi\right)\mathclose{}} = s\pi+ {\ln\mathopen{}\left(1 - \pi\right)\mathclose{}}$, so the [convex conjugate](#def-convex-conjugate) is
>
> $${{{\Omega}^{*}}\mathopen{}\left(s\right)\mathclose{}} = -{\ln\mathopen{}\left(1 - \pi\right)\mathclose{}} = {\ln\mathopen{}\left(1 + \text{e}^{s}\right)\mathclose{}}.
> \tag{6}$$

> **NOTE:**
>
> **Lemma 1 (A convex function is never below its tangent line)** Let the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ be [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let $a$ be a [number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) inside the interval, not an end of it. Let $g$ be [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $a$. Then $g$ is never below its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at $a$: every $r$ in the interval satisfies
>
> $${g\mathopen{}\left(r\right)\mathclose{}} \ge {g\mathopen{}\left(a\right)\mathclose{}} + g'\mathopen{}\left(a\right)\mathclose{} \mathopen{}\left(r - a\right)\mathclose{}.
> \tag{7}$$

> **NOTE:**
>
> *Proof*.
>
> Let $\alpha\in \mathopen{}\left(0, 1\right)\mathclose{}$. The [number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $a + \alpha\mathopen{}\left(r - a\right)\mathclose{}$ is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) $\mathopen{}\left(1 - \alpha\right)\mathclose{} a + \alpha r$, so [convexity](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) gives
>
> $${g\mathopen{}\left(a + \alpha\mathopen{}\left(r - a\right)\mathclose{}\right)\mathclose{}} \le \mathopen{}\left(1 - \alpha\right)\mathclose{} {g\mathopen{}\left(a\right)\mathclose{}} + \alpha{g\mathopen{}\left(r\right)\mathclose{}}.
> \tag{8}$$
>
> Subtract ${g\mathopen{}\left(a\right)\mathclose{}}$ from both sides, and divide by $\alpha$:
>
> $$\frac{{g\mathopen{}\left(a + \alpha\mathopen{}\left(r - a\right)\mathclose{}\right)\mathclose{}} - {g\mathopen{}\left(a\right)\mathclose{}}}{\alpha} \le {g\mathopen{}\left(r\right)\mathclose{}} - {g\mathopen{}\left(a\right)\mathclose{}}.
> \tag{9}$$
>
> The [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the left side as $\alpha$ goes to $0$ is $g'\mathopen{}\left(a\right)\mathclose{} \mathopen{}\left(r - a\right)\mathclose{}$.

> **NOTE:**
>
> **Example 6 (A tangent line of the hinge)**  
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) ${\max\mathopen{}\left(0, 1 - r\right)\mathclose{}}$ is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $r = 0$ is $-1$. The [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) there is $1 - r$. The function equals this line for $r \le 1$. For $r > 1$ the line is negative, and the function is $0$. The corner at $r = 1$ does no harm, because [Lemma 1](#lem-convex-tangent-line) needs a derivative at one place only.

> **NOTE:**
>
> **Theorem 1 (The convex conjugate turns an entropy into a convex loss)** Let $\Omega$ be [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) on $\mathopen{}\left[0, 1\right]\mathclose{}$ and [differentiable on](https://morrison-lab.github.io/mds/calculus-integration.html#def-differentiable-on) $\mathopen{}\left(0, 1\right)\mathclose{}$. The function $-\Omega$ plays the part of the [entropy of a loss](loss-functions-and-entropy.llms.md#def-loss-entropy). For a [real-valued prediction](#def-real-valued-prediction) $s$ of the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $y$, consider the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function)
>
> $${L\mathopen{}\left(s, y\right)\mathclose{}} = {{{\Omega}^{*}}\mathopen{}\left(s\right)\mathclose{}} - s{\mathbb{1}\mathopen{}\left(y= 1\right)\mathclose{}}.
> \tag{10}$$
>
> This loss is a [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) of $s$ that may have negative values. When the label $Y$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\pi\in \mathopen{}\left(0, 1\right)\mathclose{}$, its least [expected value](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $-{\Omega\mathopen{}\left(\pi\right)\mathclose{}}$:
>
> $$\inf_{s} {\mathbb{E}\mathopen{}\left[{L\mathopen{}\left(s, Y\right)\mathclose{}}\right]\mathclose{}} = -{\Omega\mathopen{}\left(\pi\right)\mathclose{}}.
> \tag{11}$$

> **NOTE:**
>
> *Proof*. For each number $r$ in $\mathopen{}\left[0, 1\right]\mathclose{}$, the [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) $sr - {\Omega\mathopen{}\left(r\right)\mathclose{}}$ is a straight line in $s$. The [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of straight lines is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on), and subtracting $s{\mathbb{1}\mathopen{}\left(y= 1\right)\mathclose{}}$ keeps it convex.
>
> The [expected loss](https://morrison-lab.github.io/pds/loss-risk.html#def-risk) is ${{{\Omega}^{*}}\mathopen{}\left(s\right)\mathclose{}} - s\pi$. The number $\pi$ is one of the choices in the supremum, so
>
> $$\begin{aligned}
> {{{\Omega}^{*}}\mathopen{}\left(s\right)\mathclose{}} - s\pi
> &\ge s\pi- {\Omega\mathopen{}\left(\pi\right)\mathclose{}} - s\pi\\
> &= -{\Omega\mathopen{}\left(\pi\right)\mathclose{}}.
> \end{aligned}
> \tag{12}$$
>
> It remains to find a [prediction](#def-real-valued-prediction) that gives equality. Take $s= \Omega'\mathopen{}\left(\pi\right)\mathclose{}$.
>
> A [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) [is never below its tangent line](#lem-convex-tangent-line), so every $r$ in $\mathopen{}\left[0, 1\right]\mathclose{}$ has
>
> $${\Omega\mathopen{}\left(r\right)\mathclose{}} \ge {\Omega\mathopen{}\left(\pi\right)\mathclose{}} + s\mathopen{}\left(r - \pi\right)\mathclose{}.
> \tag{13}$$
>
> Rearranged, it is
>
> $$sr - {\Omega\mathopen{}\left(r\right)\mathclose{}} \le s\pi- {\Omega\mathopen{}\left(\pi\right)\mathclose{}}.
> \tag{14}$$
>
> So $r = \pi$ attains the supremum. The two sides of [Equation 12](#eq-conjugate-loss-lower) are then equal.

> **NOTE:**
>
> **Example 7 (The logistic loss is the logarithmic score of a logistic forecast)**  
>
> Let $\Omega$ be minus the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), as in [Example 5](#exm-convex-conjugate). The [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) of [Theorem 1](#thm-conjugate-loss) is
>
> - ${\ln\mathopen{}\left(1 + \text{e}^{s}\right)\mathclose{}} - s= {\ln\mathopen{}\left(1 + \text{e}^{-s}\right)\mathclose{}}$ for the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $1$,
> - ${\ln\mathopen{}\left(1 + \text{e}^{s}\right)\mathclose{}}$ for the label $-1$.
>
> Both are the logistic [margin loss](#def-margin-loss) ${\ln\mathopen{}\left(1 + \text{e}^{-ys}\right)\mathclose{}}$. It is also the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score) of a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) that gives the label $1$ the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\text{e}^{s} / \mathopen{}\left(1 + \text{e}^{s}\right)\mathclose{}$. [Logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) makes such forecasts. Let the label be $1$ with a probability $\pi\in \mathopen{}\left(0, 1\right)\mathclose{}$. By [Theorem 1](#thm-conjugate-loss), the least [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) logistic loss is the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the label. The proof there shows that the [prediction](#def-real-valued-prediction) $\Omega'\mathopen{}\left(\pi\right)\mathclose{}$ attains it. This prediction is the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of $\pi$.

# 3 The cost of the wrong sign

> **NOTE:**
>
> **Definition 6 (Margin risk)**  
>
> Let the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X$ have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $Y$ be $1$ or $-1$. Let $m$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that gives the [real-valued prediction](#def-real-valued-prediction) ${m\mathopen{}\left(x\right)\mathclose{}}$ for the features $x$. The **margin risk** of $m$ is its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [margin loss](#def-margin-loss):
>
> $${{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\varphi\mathopen{}\left(Y{m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}}.
> \tag{15}$$

> **NOTE:**
>
> **Example 8 (Logistic risk on the Titanic)**  
>
> Choose a person on the Titanic [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). Let $X$ be the person’s sex, and let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $Y$ be $1$ if the person survived. Compare two choices of $m$ under the logistic [margin loss](#def-margin-loss):
>
> - The [prediction](#def-real-valued-prediction) ${\ln\mathopen{}\left(711 / 1490\right)\mathclose{}} \approx -0.740$ for everyone has the [margin risk](#def-margin-risk) $0.629$.
> - The [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of the two groups, from [Example 1](#exm-real-valued-prediction), have the margin risk $0.530$.
>
> All these predictions are [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds). By [Example 7](#exm-conjugate-loss), the first number is therefore the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the label, and the second is its [conditional entropy](entropy.llms.md#def-conditional-entropy) given the sex. Their difference is the [mutual information](mutual-information.llms.md#def-mutual-information), which is $0.0987$ [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> **Definition 7 (Conditional margin risk)** Let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) be $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\pi$ and $-1$ with probability $1 - \pi$. The **conditional margin risk** of a [real-valued prediction](#def-real-valued-prediction) $s$ is its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [margin loss](#def-margin-loss):
>
> $${{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} \stackrel{\text{def}}{=}\pi{\varphi\mathopen{}\left(s\right)\mathclose{}} + \mathopen{}\left(1 - \pi\right)\mathclose{} {\varphi\mathopen{}\left(-s\right)\mathclose{}}.
> \tag{16}$$

> **NOTE:**
>
> **Example 9 (Conditional risks for a label with probability 0.7)** Let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) be $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\pi= 0.7$. [Figure 2](#fig-conditional-margin-risk) draws the [conditional margin risk](#def-conditional-margin-risk) for the four [margin losses](#def-margin-loss) of [Example 3](#exm-margin-losses). Each curve is lowest at a positive [prediction](#def-real-valued-prediction), so the best prediction [guesses](fano-inequality.llms.md#def-guess) the more probable label.
>
> Show code
>
> ``` downlit
> # mean margin loss of each prediction when the label 1 has probability 0.7
> prediction <- seq(-2, 2, length.out = 401)
> margin_loss <- list(
>   logistic = function(margin) log1p(exp(-margin)),
>   exponential = function(margin) exp(-margin),
>   hinge = function(margin) pmax(0, 1 - margin),
>   squared = function(margin) (1 - margin)^2 / 2
> )
> cond_risk <- vapply(
>   margin_loss,
>   function(loss) 0.7 * loss(prediction) + 0.3 * loss(-prediction),
>   numeric(length(prediction))
> )
> lowest <- apply(cond_risk, 2, which.min)
> line_colors <- c("#D55E00", "#0072B2", "#009E73", "#CC79A7")
> line_types <- c(1, 2, 4, 5)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = prediction,
>   y = cond_risk,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 2.5),
>   xlab = "Prediction",
>   ylab = "Conditional margin risk"
> )
> abline(v = 0, lty = 3)
> points(
>   prediction[lowest], cond_risk[cbind(lowest, 1:4)],
>   pch = 19, col = line_colors
> )
> legend(
>   "top",
>   legend = names(margin_loss),
>   col = line_colors,
>   lty = line_types,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.14),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](surrogate-losses_files/figure-html/conditional-margin-risk-1.svg)](surrogate-losses_files/figure-html/conditional-margin-risk-1.svg "Figure 2: The curves are the conditional margin risks under four margin losses, for a label that is 1 with probability 0.7. Each dot marks the lowest place of one curve.")
>
> Figure 2: The curves are the [conditional margin risks](#def-conditional-margin-risk) under four [margin losses](#def-margin-loss), for a [label](https://morrison-lab.github.io/sds/classification.html#def-class) that is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.7$. Each dot marks the lowest place of one curve.

> **NOTE:**
>
> **Definition 8 (Cost of the wrong sign)**  
>
> Let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) be $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\mathopen{}\left(1 + \delta\right)\mathclose{} / 2$, where $\delta\in \mathopen{}\left[0, 1\right]\mathclose{}$. The **cost of the wrong sign** under a [margin loss](#def-margin-loss) is the least [conditional margin risk](#def-conditional-margin-risk) of the [predictions](#def-real-valued-prediction) $s\le 0$, minus the least conditional margin risk of all predictions:
>
> $${{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}} \stackrel{\text{def}}{=}\inf_{s\le 0} {{C_{\varphi}}\mathopen{}\left(s, \frac{1 + \delta}{2}\right)\mathclose{}} - \inf_{s} {{C_{\varphi}}\mathopen{}\left(s, \frac{1 + \delta}{2}\right)\mathclose{}}
> \tag{17}$$
>
> ([Duchi 2026](#ref-duchi2026information), equation 16.1.1).

> **NOTE:**
>
> **Example 10 (The cost of the wrong sign under the hinge loss)**  
>
> Consider the hinge [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) ${\varphi\mathopen{}\left(t\right)\mathclose{}} = {\max\mathopen{}\left(0, 1 - t\right)\mathclose{}}$, and let $\pi= \mathopen{}\left(1 + \delta\right)\mathclose{} / 2$. For [predictions](#def-real-valued-prediction) in $\mathopen{}\left[-1, 1\right]\mathclose{}$, the [conditional margin risk](#def-conditional-margin-risk) is
>
> $$\pi\mathopen{}\left(1 - s\right)\mathclose{} + \mathopen{}\left(1 - \pi\right)\mathclose{} \mathopen{}\left(1 + s\right)\mathclose{} = 1 - \delta s.
> \tag{18}$$
>
> It never falls as $s$ moves away from this [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) on either side. So its least value is $1 - \delta$, at $s= 1$. Its least value over $s\le 0$ is $1$, at $s= 0$. The [cost of the wrong sign](#def-wrong-sign-cost) is ${{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}} = \delta$.

> **NOTE:**
>
> **Definition 9 (Classification-calibrated loss)**  
>
> A [margin loss](#def-margin-loss) is **classification-calibrated** if its [cost of the wrong sign](#def-wrong-sign-cost) is positive for every positive $\delta$ in $\mathopen{}\left[0, 1\right]\mathclose{}$ ([Duchi 2026](#ref-duchi2026information), definition 16.2):
>
> $${{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}} > 0.
> \tag{19}$$
>
> This condition is not the [calibration of a forecast](proper-scoring-rules.llms.md#def-calibrated-forecast).

> **NOTE:**
>
> **Example 11 (Moving the corner of the hinge changes the answer)**  
>
> The [hinge loss](#exm-margin-losses) is [classification-calibrated](#def-classification-calibrated), because its [cost of the wrong sign](#def-wrong-sign-cost) is $\delta$ by [Example 10](#exm-wrong-sign-cost).
>
> Move its corner from $1$ to $0$, to get ${\varphi\mathopen{}\left(t\right)\mathclose{}} = {\max\mathopen{}\left(0, -t\right)\mathclose{}}$. Now the [prediction](#def-real-valued-prediction) $s= 0$ has the [conditional margin risk](#def-conditional-margin-risk) $0$ for every [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so the cost of the wrong sign is always $0$. This loss is not classification-calibrated.

> **NOTE:**
>
> **Theorem 2 (A convex margin loss is classification-calibrated exactly when it falls at zero)** Let $\varphi$ be [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on), and let it be [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $0$. Its [margin loss](#def-margin-loss) is [classification-calibrated](#def-classification-calibrated) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ is negative:
>
> $$\varphi'\mathopen{}\left(0\right)\mathclose{} < 0.
> \tag{20}$$

> **NOTE:**
>
> *Proof*. Fix a [number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\delta$ in $\mathopen{}\left[0, 1\right]\mathclose{}$, and let $\pi= \mathopen{}\left(1 + \delta\right)\mathclose{} / 2$. As a function of $s$, the [conditional margin risk](#def-conditional-margin-risk) ${{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}}$ is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). Its value at $s= 0$ is ${\varphi\mathopen{}\left(0\right)\mathclose{}}$, and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) there is
>
> $$\pi\varphi'\mathopen{}\left(0\right)\mathclose{} - \mathopen{}\left(1 - \pi\right)\mathclose{} \varphi'\mathopen{}\left(0\right)\mathclose{} = \delta\varphi'\mathopen{}\left(0\right)\mathclose{}.
> \tag{21}$$
>
> A [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) [is never below its tangent line](#lem-convex-tangent-line), so every $s$ has
>
> $${{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} \ge {\varphi\mathopen{}\left(0\right)\mathclose{}} + \delta\varphi'\mathopen{}\left(0\right)\mathclose{} s.
> \tag{22}$$
>
> *If the derivative is negative*, the right side is at least ${\varphi\mathopen{}\left(0\right)\mathclose{}}$ for every [prediction](#def-real-valued-prediction) that is not positive:
>
> $$\inf_{s\le 0} {{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} = {\varphi\mathopen{}\left(0\right)\mathclose{}}.
> \tag{23}$$
>
> Now let $\delta$ be positive. The derivative in [Equation 21](#eq-convex-calibrated-slope) is then negative, so some small positive $s$ has a smaller value than ${\varphi\mathopen{}\left(0\right)\mathclose{}}$. The [cost of the wrong sign](#def-wrong-sign-cost) is therefore positive.
>
> *If the derivative is not negative*, the right side is at least ${\varphi\mathopen{}\left(0\right)\mathclose{}}$ for every positive prediction. So no positive prediction is better than the prediction $0$, and leaving out the positive predictions does not change the least value. The [cost of the wrong sign](#def-wrong-sign-cost) is therefore zero.

> **NOTE:**
>
> **Example 12 (The four common losses are classification-calibrated)**  
>
> The [margin losses](#def-margin-loss) of [Example 3](#exm-margin-losses) are [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). Their [derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ are $-\frac{1}{2}$ for the logistic [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), and $-1$ for the hinge loss, the [exponential loss](#exm-margin-losses), and the [squared loss](#exm-margin-losses). All four are negative, so all four [losses](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) are [classification-calibrated](#def-classification-calibrated) by [Theorem 2](#thm-convex-calibrated).

# 4 The margin risk bounds the classification error

> **NOTE:**
>
> **Definition 10 (Excess error)**  
>
> Let the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X$ have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $Y$ be $1$ or $-1$. Let ${R\mathopen{}\left(m\right)\mathclose{}}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [guess](fano-inequality.llms.md#def-guess) of $m$ is wrong:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} \stackrel{\text{def}}{=}{\Pr\mathopen{}\left({c\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \ne Y\right)\mathclose{}}.
> \tag{24}$$
>
> Let ${R^{*}}$ be the smallest such probability, over all [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the features. The **excess error** of $m$ is the difference ${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}$.

> **NOTE:**
>
> **Example 13 (Guessing that everyone died)**  
>
> For the people on the Titanic, let $X$ be the sex. The best [guess](fano-inequality.llms.md#def-guess) is that women and girls survived and that men and boys died. It is wrong for $126 + 367 = 493$ of the $2201$ people. The guess that everyone died is wrong for $711$ people. Its [excess error](#def-excess-error) is $\mathopen{}\left(711 - 493\right)\mathclose{} / 2201 \approx 0.099$.

> **NOTE:**
>
> **Lemma 2 (The excess error is an average over the guesses that differ from the best guess)** Let the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X$ have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $\pi\mathopen{}\left(x\right)\mathclose{} = {{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}$ be the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) of the [label](https://morrison-lab.github.io/sds/classification.html#def-class) $1$. Let the best [guess](fano-inequality.llms.md#def-guess) for the features $x$ be $1$ if this [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is at least one half, and $-1$ otherwise. Let $D$ be the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) that the guess of $m$ differs from the best guess. The [excess error](#def-excess-error) of $m$ comes only from the features where the two guesses differ:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|2 \pi\mathopen{}\left(X\right)\mathclose{} - 1\right|\mathclose{} D\right]\mathclose{}}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. Fix the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $x$. A [guess](fano-inequality.llms.md#def-guess) of $1$ is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - \pi\mathopen{}\left(x\right)\mathclose{}$, and a guess of $-1$ is wrong with probability $\pi\mathopen{}\left(x\right)\mathclose{}$. If the two [guesses](fano-inequality.llms.md#def-guess) agree, their probabilities of an error are equal. If they differ, the probabilities differ by $\mathopen{}\left|2 \pi\mathopen{}\left(x\right)\mathclose{} - 1\right|\mathclose{}$, and the best guess has the smaller one. So no function has a smaller probability of an error than the best guess, and that probability is ${R^{*}}$. The [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over $X$ gives [Equation 25](#eq-excess-error).

> **NOTE:**
>
> **Example 14 (Guessing that everyone survived)**  
>
> For the people on the Titanic, let $X$ be the sex. [Guess](fano-inequality.llms.md#def-guess) that everyone survived. This [guess](fano-inequality.llms.md#def-guess) differs from the best one only for the $1731$ men and boys, whose [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of surviving is $367 / 1731$. By [Lemma 2](#lem-excess-error), the extra error is
>
> $$\begin{aligned}
> \frac{1731}{2201} \mathopen{}\left|2 \cdot \frac{367}{1731} - 1\right|\mathclose{}
> &= \frac{1731 - 734}{2201} \\
> &= \frac{997}{2201} \\
> &\approx 0.453.
> \end{aligned}
> \tag{26}$$
>
> A direct count agrees: the guess is wrong for $1490$ people, and the best guess is wrong for $493$.

> **NOTE:**
>
> **Theorem 3 (The excess margin risk is at least a convex function of the excess error)** Let the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X$ have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let ${R^{*}_{\varphi}}$ be the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the [margin risk](#def-margin-risk) ${{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}}$ over all [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $m$. Let $\psi$ be a [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) on $\mathopen{}\left[0, 1\right]\mathclose{}$ with ${\psi\mathopen{}\left(0\right)\mathclose{}} = 0$ that is never above the [cost of the wrong sign](#def-wrong-sign-cost). Then $\psi$ of the [excess error](#def-excess-error) of $m$ is at most the excess margin risk ${{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}} - {R^{*}_{\varphi}}$:
>
> $${\psi\mathopen{}\left({R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\right)\mathclose{}} \le {{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}} - {R^{*}_{\varphi}}.
> \tag{27}$$

> **NOTE:**
>
> *Proof*. Use the notation of [Lemma 2](#lem-excess-error), and let $\delta\mathopen{}\left(x\right)\mathclose{} = \mathopen{}\left|2 \pi\mathopen{}\left(x\right)\mathclose{} - 1\right|\mathclose{}$. The values of $\delta\mathopen{}\left(X\right)\mathclose{} D$ are in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[0, 1\right]\mathclose{}$, where $\psi$ is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on). So [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation) gives
>
> $${\psi\mathopen{}\left({R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\right)\mathclose{}} = {\psi\mathopen{}\left({\mathbb{E}\mathopen{}\left[\delta\mathopen{}\left(X\right)\mathclose{} D\right]\mathclose{}}\right)\mathclose{}} \le {\mathbb{E}\mathopen{}\left[{\psi\mathopen{}\left(\delta\mathopen{}\left(X\right)\mathclose{} D\right)\mathclose{}}\right]\mathclose{}}.
> \tag{28}$$
>
> Fix the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $x$, and let $s= {m\mathopen{}\left(x\right)\mathclose{}}$ and $\pi= \pi\mathopen{}\left(x\right)\mathclose{}$. The next step is to show
>
> $${\psi\mathopen{}\left(\delta\mathopen{}\left(x\right)\mathclose{} D\right)\mathclose{}} \le {{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} - \inf_{r} {{C_{\varphi}}\mathopen{}\left(r, \pi\right)\mathclose{}}.
> \tag{29}$$
>
> The right side is never negative, so [Equation 29](#eq-surrogate-bound-pointwise) is true when the left side is ${\psi\mathopen{}\left(0\right)\mathclose{}} = 0$. In the remaining case, the two [guesses](fano-inequality.llms.md#def-guess) differ, and the two [labels](https://morrison-lab.github.io/sds/classification.html#def-class) do not have equal [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> - If $\pi> \frac{1}{2}$, the best guess is $1$, so the [prediction](#def-real-valued-prediction) $s$ is negative. Here $\pi= \mathopen{}\left(1 + \delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{} / 2$, so the right side is at least ${{\Delta_{\varphi}}\mathopen{}\left(\delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{}}$ by [Definition 8](#def-wrong-sign-cost).
> - If $\pi< \frac{1}{2}$, the best guess is $-1$, so the prediction $s$ is not negative. Exchanging the two labels changes neither term on the right side, because ${{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} = {{C_{\varphi}}\mathopen{}\left(-s, 1 - \pi\right)\mathclose{}}$. Here $1 - \pi= \mathopen{}\left(1 + \delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{} / 2$, so the first case applies to $-s$ and $1 - \pi$.
>
> Either way, the right side is at least ${\psi\mathopen{}\left(\delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{}}$, which proves [Equation 29](#eq-surrogate-bound-pointwise).
>
> Now take the [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of [Equation 29](#eq-surrogate-bound-pointwise) over $X$. The average of the first term on the right is ${{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}}$. A function can use a different prediction for each value of the features, so the average of the second term is ${R^{*}_{\varphi}}$.

> **NOTE:**
>
> **Example 15 (The hinge loss bounds the excess error directly)**  
>
> Under the hinge [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), the [cost of the wrong sign](#def-wrong-sign-cost) is $\delta$ by [Example 10](#exm-wrong-sign-cost). It is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) and is $0$ at $0$, so [Theorem 3](#thm-surrogate-bound) applies with ${\psi\mathopen{}\left(\delta\right)\mathclose{}} = \delta$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\le {{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}} - {R^{*}_{\varphi}}.
> \tag{30}$$
>
> The [excess error](#def-excess-error) is at most the excess hinge [risk](#def-margin-risk).

> **NOTE:**
>
> **Corollary 1 (The excess error is zero when a calibrated loss has a small enough excess risk)** Let the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X$ have [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let the [margin loss](#def-margin-loss) be [classification-calibrated](#def-classification-calibrated). Then there is a positive [number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\varepsilon$ with this property: if the excess [margin risk](#def-margin-risk) of $m$ is less than $\varepsilon$, its [excess error](#def-excess-error) is zero:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}= 0.
> \tag{31}$$

> **NOTE:**
>
> *Proof*. Use the notation of the proof of [Theorem 3](#thm-surrogate-bound). Consider the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $x$ with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) and a positive $\delta\mathopen{}\left(x\right)\mathclose{}$. For each of them, the number ${\Pr\mathopen{}\left(X= x\right)\mathclose{}} {{\Delta_{\varphi}}\mathopen{}\left(\delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{}}$ is positive, because the [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is [classification-calibrated](#def-classification-calibrated). Let $\varepsilon$ be the smallest of these numbers, or $1$ if there are none.
>
> Suppose that $m$ does not make the best [guess](fano-inequality.llms.md#def-guess) for one of these $x$. The proof of [Theorem 3](#thm-surrogate-bound) shows that the right side of [Equation 29](#eq-surrogate-bound-pointwise) is then at least ${{\Delta_{\varphi}}\mathopen{}\left(\delta\mathopen{}\left(x\right)\mathclose{}\right)\mathclose{}}$. Its [average](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over $X$ is the excess [margin risk](#def-margin-risk), which is therefore at least $\varepsilon$.
>
> So a function with a smaller excess margin risk makes the best guess [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) of these $x$. Every other $x$ adds $0$ to the average in [Equation 25](#eq-excess-error).

> **NOTE:**
>
> **Example 16 (The smallest excess hinge risk with a wrong guess on the Titanic)**  
>
> For the people on the Titanic, let $X$ be the sex, and use the hinge [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function). Its [cost of the wrong sign](#def-wrong-sign-cost) is $\delta$ by [Example 10](#exm-wrong-sign-cost). The two numbers in the proof of [Corollary 1](#cor-calibrated-best-guess) are
>
> $$\begin{aligned}
> \frac{470}{2201} \mathopen{}\left|2 \cdot \frac{344}{470} - 1\right|\mathclose{} &= \frac{218}{2201}, \\
> \frac{1731}{2201} \mathopen{}\left|2 \cdot \frac{367}{1731} - 1\right|\mathclose{} &= \frac{997}{2201}.
> \end{aligned}
> \tag{32}$$
>
> The smaller one is about $0.099$. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with a smaller excess hinge [risk](#def-margin-risk) [guesses](fano-inequality.llms.md#def-guess) that women and girls survived and that men and boys died.

> **NOTE:**
>
> **Corollary 2 (The excess error is at most the square root of twice the excess logistic risk)** Let $\varphi$ be the logistic [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function), with the [margin risk](#def-margin-risk) ${{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}}$ and its [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) ${R^{*}_{\varphi}}$. The [excess error](#def-excess-error) is at most the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of twice the excess logistic [risk](#def-margin-risk):
>
> $${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\le \sqrt{2 \mathopen{}\left({{R_{\varphi}}\mathopen{}\left(m\right)\mathclose{}} - {R^{*}_{\varphi}}\right)\mathclose{}}.
> \tag{33}$$

> **NOTE:**
>
> *Proof*. Let $\pi= \mathopen{}\left(1 + \delta\right)\mathclose{} / 2$. The logistic [loss](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on), and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ is negative, so the proof of [Theorem 2](#thm-convex-calibrated) gives its least [conditional margin risk](#def-conditional-margin-risk) over $s\le 0$. It is ${\varphi\mathopen{}\left(0\right)\mathclose{}} = {\ln\mathopen{}\left(2\right)\mathclose{}}$.
>
> The least conditional margin risk over all [predictions](#def-real-valued-prediction) is the [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the [label](https://morrison-lab.github.io/sds/classification.html#def-class). For $\delta< 1$, [Example 7](#exm-conjugate-loss) says so. For $\delta= 1$, both are $0$, because a large prediction $s$ makes ${\ln\mathopen{}\left(1 + \text{e}^{-s}\right)\mathclose{}}$ as close to $0$ as we like.
>
> The [cost of the wrong sign](#def-wrong-sign-cost) is therefore a [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) from two equal [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\begin{aligned}
> {{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}}
> &= {\ln\mathopen{}\left(2\right)\mathclose{}} + \pi{\ln\mathopen{}\left(\pi\right)\mathclose{}} + \mathopen{}\left(1 - \pi\right)\mathclose{} {\ln\mathopen{}\left(1 - \pi\right)\mathclose{}} \\
> &= \pi{\ln\mathopen{}\left(\frac{\pi}{1 / 2}\right)\mathclose{}} + \mathopen{}\left(1 - \pi\right)\mathclose{} {\ln\mathopen{}\left(\frac{1 - \pi}{1 / 2}\right)\mathclose{}} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left({\operatorname{Bern}\mathopen{}\left(\pi\right)\mathclose{}} \,\Vert\, {\operatorname{Bern}\mathopen{}\left(1/2\right)\mathclose{}}\right)\mathclose{}}.
> \end{aligned}
> \tag{34}$$
>
> The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between these two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is $\pi- \frac{1}{2} = \delta/ 2$. By [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker),
>
> $${{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}} \ge 2 {\mathopen{}\left(\frac{\delta}{2}\right)\mathclose{}}^{2} = \frac{\delta^2}{2}.
> \tag{35}$$
>
> So [Theorem 3](#thm-surrogate-bound) applies with ${\psi\mathopen{}\left(\delta\right)\mathclose{}} = \delta^2 / 2$. Solve the resulting inequality for the [excess error](#def-excess-error).

> **NOTE:**
>
> **Example 17 (The bound for one prediction for everyone)**  
>
> Let $m$ be the first [prediction](#def-real-valued-prediction) of [Example 8](#exm-margin-risk), which is the same for everyone on the Titanic. Its excess logistic [risk](#def-margin-risk) is $0.0987$, the [mutual information](mutual-information.llms.md#def-mutual-information) of a person’s sex and [label](https://morrison-lab.github.io/sds/classification.html#def-class). [Corollary 2](#cor-logistic-excess-error) [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) its [excess error](#def-excess-error) by $\sqrt{2 \cdot 0.0987} \approx 0.444$. The excess error itself is $0.099$ by [Example 13](#exm-excess-error-one-guess), so the bound is far from tight here.

> **NOTE:**
>
> **Example 18 (Four costs of the wrong sign)** The [costs of the wrong sign](#def-wrong-sign-cost) under the [margin losses](#def-margin-loss) of [Example 3](#exm-margin-losses) are
>
> - $\delta$ for the [hinge loss](#exm-margin-losses),
> - $1 - \sqrt{1 - \delta^2}$ for the [exponential loss](#exm-margin-losses),
> - $\delta^2 / 2$ for the [squared loss](#exm-margin-losses),
> - the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) in [Equation 34](#eq-logistic-excess-error-cost) for the logistic loss.
>
> [Example 10](#exm-wrong-sign-cost) derives the first. Duchi ([2026](#ref-duchi2026information), table 16.1) gives all four, and [Figure 3](#fig-wrong-sign-costs) draws them. The cost under the [hinge loss](#exm-margin-losses) is a straight line, so [Equation 30](#eq-exm-surrogate-bound) has no [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root). The other three costs are close to $\delta^2 / 2$ for small $\delta$.
>
> Show code
>
> ``` downlit
> # cost of the wrong sign against the gap between the two label probabilities
> prob_gap <- seq(0, 1, length.out = 501)
> surprisal_part <- function(prob) ifelse(prob == 0, 0, -prob * log(prob))
> label_entropy <-
>   surprisal_part((1 + prob_gap) / 2) + surprisal_part((1 - prob_gap) / 2)
> costs <- cbind(
>   logistic = log(2) - label_entropy,
>   exponential = 1 - sqrt(1 - prob_gap^2),
>   hinge = prob_gap,
>   squared = prob_gap^2 / 2
> )
> line_colors <- c("#D55E00", "#0072B2", "#009E73", "#CC79A7")
> line_types <- c(1, 2, 4, 5)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = prob_gap,
>   y = costs,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   xlab = "Gap between the two label probabilities",
>   ylab = "Cost of the wrong sign"
> )
> legend(
>   "top",
>   legend = colnames(costs),
>   col = line_colors,
>   lty = line_types,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.14),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](surrogate-losses_files/figure-html/wrong-sign-costs-1.svg)](surrogate-losses_files/figure-html/wrong-sign-costs-1.svg "Figure 3: Each curve is the cost of the wrong sign under one of the four margin losses. The horizontal axis is \delta, the probability of the more probable label minus that of the other.")
>
> Figure 3: Each curve is the [cost of the wrong sign](#def-wrong-sign-cost) under one of the four [margin losses](#def-margin-loss). The horizontal axis is $\delta$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the more probable [label](https://morrison-lab.github.io/sds/classification.html#def-class) minus that of the other.

# 5 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and what this page leaves out). Bartlett et al. ([2006](#ref-bartlett2006convexity)) proved [Theorem 2](#thm-convex-calibrated) and [Theorem 3](#thm-surrogate-bound). Their versions allow [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) with any [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution), and they use the largest [convex function](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) below the [cost of the wrong sign](#def-wrong-sign-cost). They also show that a [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) [margin loss](#def-margin-loss) without a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ is never [classification-calibrated](#def-classification-calibrated). This page follows section 16.1 of Duchi ([2026](#ref-duchi2026information)). The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) ${R^{*}_{\varphi}}$ is over all [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the features. If only some functions are allowed, such as the linear ones in [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression), [Theorem 3](#thm-surrogate-bound) does not compare $m$ with the best allowed function. Duchi ([2026, sec. 16.6](#ref-duchi2026information)) calls this a well-known limitation. Section 14.3 there has a general form of [Theorem 1](#thm-conjugate-loss), and section 16.2 treats more than two [labels](https://morrison-lab.github.io/sds/classification.html#def-class).

> **NOTE:**
>
> **Exercise 1 (The cost of the wrong sign under the exponential loss)** Let ${\varphi\mathopen{}\left(t\right)\mathclose{}} = \text{e}^{-t}$.
>
> Find the [cost of the wrong sign](#def-wrong-sign-cost).

> **NOTE:**
>
> *Solution 1*. Let $\pi= \mathopen{}\left(1 + \delta\right)\mathclose{} / 2$. First, let $\delta< 1$. The [conditional margin risk](#def-conditional-margin-risk) is $\pi\text{e}^{-s} + \mathopen{}\left(1 - \pi\right)\mathclose{} \text{e}^{s}$, which is [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) in $s$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $0$ when $\text{e}^{2 s} = \pi/ \mathopen{}\left(1 - \pi\right)\mathclose{}$, so the best [prediction](#def-real-valued-prediction) is half the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds):
>
> $$s= \frac{1}{2} {\ln\mathopen{}\left(\frac{\pi}{1 - \pi}\right)\mathclose{}}.
> \tag{36}$$
>
> At this prediction, both terms are $\sqrt{\pi\mathopen{}\left(1 - \pi\right)\mathclose{}}$. The least conditional margin risk is their sum:
>
> $$\inf_{s} {{C_{\varphi}}\mathopen{}\left(s, \pi\right)\mathclose{}} = 2 \sqrt{\pi\mathopen{}\left(1 - \pi\right)\mathclose{}}.
> \tag{37}$$
>
> The derivative of $\text{e}^{-t}$ at $0$ is $-1$, so [Equation 23](#eq-convex-calibrated-wrong) gives the least conditional margin risk ${\varphi\mathopen{}\left(0\right)\mathclose{}} = 1$ over the predictions that are not positive. The [cost](#def-wrong-sign-cost) is the difference:
>
> $$\begin{aligned}
> {{\Delta_{\varphi}}\mathopen{}\left(\delta\right)\mathclose{}}
> &= 1 - 2 \sqrt{\frac{1 + \delta}{2} \cdot \frac{1 - \delta}{2}} \\
> &= 1 - \sqrt{1 - \delta^2}.
> \end{aligned}
> \tag{38}$$
>
> Now let $\delta= 1$. A large prediction $s$ makes the conditional margin risk $\text{e}^{-s}$ as close to $0$ as we like, so the formula also holds here.

> **NOTE:**
>
> **Exercise 2 (Bounding the classification error through the exponential loss)** Let $m$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that gives a [prediction](#def-real-valued-prediction) for each value of the [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature). Its [excess margin risk](#def-margin-risk) under the [exponential loss](#exm-margin-losses) is $0.02$.
>
> At most how large is the [excess error](#def-excess-error) of $m$?

> **NOTE:**
>
> *Solution 2*.
>
> The [excess error](#def-excess-error) is at most about $0.199$. [Solution 1](#sol-exponential-loss-cost) gives the [cost of the wrong sign](#def-wrong-sign-cost), $1 - \sqrt{1 - \delta^2}$. This cost is $0$ at $\delta= 0$. It is also [convex](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on), because its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\delta/ \sqrt{1 - \delta^2}$ increases with $\delta$. So [Theorem 3](#thm-surrogate-bound) applies with ${\psi\mathopen{}\left(\delta\right)\mathclose{}} = 1 - \sqrt{1 - \delta^2}$. It gives a [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on the excess error ${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}$:
>
> $$1 - \sqrt{1 - \mathopen{}\left({R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\right)\mathclose{}^2} \le 0.02.
> \tag{39}$$
>
> Solve for the excess error:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} - {R^{*}}\le \sqrt{1 - 0.98^2} \approx 0.199.
> \tag{40}$$
>
> An [excess margin risk](#def-margin-risk) of $0.02$ allows an excess error about ten times as large. Under the [hinge loss](#exm-margin-losses), [Example 15](#exm-surrogate-bound) allows an excess error of only $0.02$.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 16.1](#ref-duchi2026information)): [surrogate losses](surrogate-losses.llms.md#def-surrogate-loss) for two [labels](https://morrison-lab.github.io/sds/classification.html#def-class). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Murphy ([2022, sec. 4.3.2](#ref-murphy2022probabilistic)): a short introduction to [surrogate losses](surrogate-losses.llms.md#def-surrogate-loss). A free copy is on [the author’s book page](https://probml.github.io/pml-book/book1.html).
> - Bartlett et al. ([2006](#ref-bartlett2006convexity)): the [theorems](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) on [classification-calibrated losses](surrogate-losses.llms.md#def-classification-calibrated), for general [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature).

# References

Bartlett, Peter L., Michael I. Jordan, and Jon D. McAuliffe. 2006. “Convexity, Classification, and Risk Bounds.” *Journal of the American Statistical Association* 101 (473): 138–56. <https://doi.org/10.1198/016214505000000907>.

Dawson, Robert J. MacG. 1995. “The ‘Unusual Episode’ Data Revisited.” *Journal of Statistics Education* 3 (3). <https://doi.org/10.1080/10691898.1995.11910499>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Murphy, Kevin P. 2022. *Probabilistic Machine Learning: An Introduction*. MIT Press. <https://probml.github.io/pml-book/book1.html>.

Back to top
