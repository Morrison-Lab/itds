# Differential privacy

Code

Published

Last modified: 2027-01-01 13:54:47 (PST)

A published number can reveal something about one person in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). [Differential privacy](#def-differential-privacy) requires that the published output has nearly the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) when one person’s reply changes. So an output that depends on the sample must be partly [random](https://morrison-lab.github.io/pds/notation.html#def-random). For the two [mechanisms](#def-mechanism) on this page, more privacy gives a less accurate result. Privacy also gives an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) on the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the outputs for two similar samples, and on the [information](mutual-information.llms.md#def-mutual-information) that the output contains about the sample. So a [test](testing-two-distributions.llms.md#def-two-distribution-test) that uses private replies needs more [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so divergences are in [nats](entropy.llms.md#def-nat).

# 1 Defining privacy

> **NOTE:**
>
> **Definition 1 (Neighboring samples)**  
>
> Let $s = (x_1, \ldots, x_{n})$ and $s' = (x'_1, \ldots, x'_{n})$ be two [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). They are **neighboring samples** if they differ in at most one observation ([Dwork et al. 2006, sec. 2](#ref-dwork2006calibrating)): there is at most one $i$ with $x_i \ne x'_i$.

> **NOTE:**
>
> **Example 1 (One student changes a reply)**  
>
> Four students say whether they smoke. We record $1$ for yes and $0$ for no. The [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $(1, 0, 0, 1)$ and $(1, 0, 1, 1)$ are [neighboring samples](#def-neighboring-samples), because only the third student’s reply differs. The samples $(1, 0, 0, 1)$ and $(0, 1, 0, 1)$ are not, because two replies differ.

> **NOTE:**
>
> **Definition 2 (Mechanism)**  
>
> A **mechanism** takes a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $s$ and gives a [random](https://morrison-lab.github.io/pds/notation.html#def-random) output $M(s)$, whose [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) depends only on the sample ([Duchi 2026, sec. 8.1](#ref-duchi2026information)).

> **NOTE:**
>
> **Definition 3 (Differential privacy)**  
>
> Let $\varepsilon> 0$. A [mechanism](#def-mechanism) $M$ is $\varepsilon$-differentially private if every two [neighboring samples](#def-neighboring-samples) $s$ and $s'$ and every [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $A$ about the output satisfy
>
> $${\Pr\mathopen{}\left(M(s) \in A\right)\mathclose{}} \le \text{e}^{\varepsilon} \, {\Pr\mathopen{}\left(M(s') \in A\right)\mathclose{}}.
> \tag{1}$$
>
> The number $\varepsilon$ is the privacy parameter ([Wikipedia contributors 2026a](#ref-wikipedia_differential_privacy); [Duchi 2026](#ref-duchi2026information), definition 8.1).

> **NOTE:**
>
> **Example 2 (The number of smokers is not private)**  
>
> In a survey of students at the University of Adelaide, $236$ students said how often they smoke, and $47$ of them did not reply “never” ([Venables and Ripley 2002](#ref-venables2002modern), data set `survey`). Let $M(s)$ be the number of smokers in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $s$, without any [random](https://morrison-lab.github.io/pds/notation.html#def-random) change.
>
> Let $s$ be this sample, and let $s'$ be the same sample after one smoker’s reply becomes “never”. Then ${\Pr\mathopen{}\left(M(s) = 47\right)\mathclose{}} = 1$ and ${\Pr\mathopen{}\left(M(s') = 47\right)\mathclose{}} = 0$. No $\varepsilon$ satisfies [Equation 1](#eq-differential-privacy), so $M$ is not [differentially private](#def-differential-privacy).
>
> A person who knows the other $235$ replies can subtract them from the count and learn the last reply.

> **NOTE:**
>
> **Lemma 1 (A mechanism is private if its output probabilities have bounded ratios at every value)**  
>
> Let $\varepsilon$ be a positive number. Suppose that the output $M(s)$ has a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p_s$ for every [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $s$, or that it has a [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $p_s$ for every sample $s$. Suppose that every two [neighboring samples](#def-neighboring-samples) $s$ and $s'$ and every value $y$ satisfy the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound)
>
> $$p_s(y) \le \text{e}^{\varepsilon} \, p_{s'}(y).
> \tag{2}$$
>
> Then the [mechanism](#def-mechanism) $M$ is $\varepsilon$-differentially private. If the outputs have mass functions, then the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) is also true.

> **NOTE:**
>
> *Proof*. Let $A$ be an [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) about the output. We add [Equation 2](#eq-private-values) over the values $y$ in $A$ for a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf), and we [integrate](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) it over $A$ for a [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf). The result is [Equation 1](#eq-differential-privacy).
>
> For the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse), we apply [Equation 1](#eq-differential-privacy) to the event that the output is $y$.

# 2 Random reports

> **NOTE:**
>
> **Definition 4 (Randomized response)**  
>
> Let $\varepsilon$ be a positive number. Let $x_1, \ldots, x_{n}$ be the true replies of $n$ people to a question, with $1$ for yes and $0$ for no. In **randomized response**, person $i$ does not tell the true reply $x_i$, but gives a [random](https://morrison-lab.github.io/pds/notation.html#def-random) report
>
> $$Z_i \stackrel{\text{def}}{=}\begin{cases}
> x_i & \text{with probability } \dfrac{\text{e}^{\varepsilon}}{1 + \text{e}^{\varepsilon}} \\[2ex]
> 1 - x_i & \text{with probability } \dfrac{1}{1 + \text{e}^{\varepsilon}}.
> \end{cases}
> \tag{3}$$
>
> The reports of different people are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) ([Wikipedia contributors 2026b](#ref-wikipedia_randomized_response); [Duchi 2026](#ref-duchi2026information), example 8.1.1).

> **NOTE:**
>
> **Theorem 1 (Randomized response is differentially private)**  
>
> The [mechanism](#def-mechanism) that takes the true replies and gives the reports $(Z_1, \ldots, Z_{n})$ of [randomized response](#def-randomized-response) is $\varepsilon$-differentially private. Its privacy parameter is the number in [Equation 3](#eq-randomized-response): if $M(s) = (Z_1, \ldots, Z_{n})$, then for every two [neighboring samples](#def-neighboring-samples) $s$ and $s'$ and every [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $A$,
>
> $${\Pr\mathopen{}\left(M(s) \in A\right)\mathclose{}} \le \text{e}^{\varepsilon} \, {\Pr\mathopen{}\left(M(s') \in A\right)\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $p_s$ be the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of the reports when the true replies are $s$. The reports are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so $p_s(z_1, \ldots, z_{n})$ is a product of $n$ factors. Factor $i$ depends only on $x_i$ and $z_i$.
>
> Let $s$ and $s'$ be [neighboring samples](#def-neighboring-samples). At most one factor differs between $p_s$ and $p_{s'}$. This factor is either $\text{e}^{\varepsilon} / (1 + \text{e}^{\varepsilon})$ or $1 / (1 + \text{e}^{\varepsilon})$, so the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two products is at most $\text{e}^{\varepsilon}$. [Lemma 1](#lem-private-values) gives the result.

> **NOTE:**
>
> **Example 3 (Two coin flips give a privacy parameter of** ${\ln\mathopen{}\left(3\right)\mathclose{}}$)  
>
> Each person flips a fair coin in secret. If it shows heads, then the person gives the true reply. If it shows tails, then the person flips again, and reports yes for heads and no for tails.
>
> The report is the true reply with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2 + 1/4 = 3/4$. This survey uses [randomized response](#def-randomized-response) with $\text{e}^{\varepsilon} / (1 + \text{e}^{\varepsilon}) = 3/4$. The solution is $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}} \approx 1.10$.
>
> A report of yes does not prove that the true reply is yes, because a person whose true reply is no reports yes with probability $1/4$.

> **NOTE:**
>
> **Theorem 2 (The true proportion has an unbiased estimator that uses only the reports)**  
>
> Let $m$ be the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of the true replies $x_1, \ldots, x_{n}$ that are yes. Let $\bar{Z}$ be the proportion of the reports of [randomized response](#def-randomized-response) that are yes, and let
>
> $$\hat{m} = \frac{\mathopen{}\left(1 + \text{e}^{\varepsilon}\right)\mathclose{} \bar{Z} - 1}{\text{e}^{\varepsilon} - 1}.
> \tag{5}$$
>
> The true replies are fixed, and only the reports are [random](https://morrison-lab.github.io/pds/notation.html#def-random). Then the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{m}$ is [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) for $m$, and its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is
>
> $${\operatorname{Var}\mathopen{}\left(\hat{m}\right)\mathclose{}} = \frac{\text{e}^{\varepsilon}}{n{\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2}}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $r = \text{e}^{\varepsilon} / (1 + \text{e}^{\varepsilon})$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a report is true. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $Z_i$ is $r$ if $x_i = 1$ and $1 - r$ if $x_i = 0$. One formula covers both values of $x_i$:
>
> $${\mathbb{E}\mathopen{}\left[Z_i\right]\mathclose{}} = 1 - r + (2r - 1) x_i.
> \tag{7}$$
>
> The average over the $n$ people is ${\mathbb{E}\mathopen{}\left[\bar{Z}\right]\mathclose{}} = 1 - r + (2r - 1) m$. The definition of $r$ gives
>
> $$1 - r = \frac{1}{1 + \text{e}^{\varepsilon}}
> \quad \text{and} \quad
> 2r - 1 = \frac{\text{e}^{\varepsilon} - 1}{1 + \text{e}^{\varepsilon}}.
> \tag{8}$$
>
> With these two formulas, [Equation 5](#eq-randomized-response-estimate) becomes
>
> $$\hat{m} = \frac{\bar{Z} - (1 - r)}{2r - 1}.
> \tag{9}$$
>
> The mean of the right side is $m$.
>
> Each $Z_i$ has [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $r (1 - r)$. The reports are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so [their variances add](https://morrison-lab.github.io/pds/variance-covariance.html#cor-var-sum-indpt):
>
> $${\operatorname{Var}\mathopen{}\left(\hat{m}\right)\mathclose{}}
> = \frac{r (1 - r)}{n(2r - 1)^2}
> = \frac{\text{e}^{\varepsilon}}{n{\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2}}.
> \tag{10}$$

> **NOTE:**
>
> **Example 4 (The proportion of smokers from private reports)**  
>
> In the survey of [Example 2](#exm-exact-count), $47$ of $236$ students smoke, so $m \approx 0.199$. Suppose that the students had used [randomized response](#def-randomized-response) with $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}}$.
>
> - Suppose that $78$ of the reports are yes. The [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) $78 / 236 \approx 0.331$ is too large as an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) of $m$, because many of these reports are false.
> - [Equation 5](#eq-randomized-response-estimate) corrects for the false reports and gives $\hat{m} \approx 0.161$.
> - By [Equation 6](#eq-randomized-response-variance), the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) of $\hat{m}$ is $\sqrt{3 / (236 \times 4)} \approx 0.056$.

# 3 A random change to a published number

> **NOTE:**
>
> **Definition 5 (Global sensitivity)**  
>
> Let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that gives a number to each [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). Its **global sensitivity** is the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of its change between [neighboring samples](#def-neighboring-samples) ([Duchi 2026, sec. 8.1.1](#ref-duchi2026information)):
>
> $${\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} \stackrel{\text{def}}{=}\sup_{s, s' \text{ neighboring}} \mathopen{}\left|f(s) - f(s')\right|\mathclose{}.
> \tag{11}$$

> **NOTE:**
>
> **Example 5 (A sample mean has a finite global sensitivity if the observations are bounded)**  
>
> - Let $f$ be the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of smokers in a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). One changed reply changes it by at most $1 / n$, so ${\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} = 1 / n$. In the survey of [Example 2](#exm-exact-count) it is $1 / 236 \approx 0.0042$.
> - Let $f$ be the [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$. One changed observation changes the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) by at most $b - a$, so ${\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} = (b - a) / n$.
> - Let $f$ be the sample mean of observations that can be any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). One changed observation can change it by any amount, so ${\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Definition 6 (Laplace mechanism)**  
>
> Let $\varepsilon$ be a positive number. Let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), whose [global sensitivity](#def-global-sensitivity) ${\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}}$ is positive and finite. The **Laplace mechanism** is the [mechanism](#def-mechanism)
>
> $$M(s) \stackrel{\text{def}}{=}f(s) + W, \quad W \sim {\operatorname{Laplace}\mathopen{}\left(0, {\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} / \varepsilon\right)\mathclose{}}.
> \tag{12}$$
>
> The [Laplace](https://morrison-lab.github.io/pds/distributions.html#def-laplace) variable $W$ has the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) for every sample ([Wikipedia contributors 2026a](#ref-wikipedia_differential_privacy); [Duchi 2026](#ref-duchi2026information), example 8.1.2).

> **NOTE:**
>
> **Theorem 3 (The Laplace mechanism is differentially private)**  
>
> The [Laplace mechanism](#def-laplace-mechanism) $M$ is $\varepsilon$-differentially private. The [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) and the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of its output are
>
> $${\mathbb{E}\mathopen{}\left[M(s)\right]\mathclose{}} = f(s) \quad \text{and} \quad {\operatorname{Var}\mathopen{}\left(M(s)\right)\mathclose{}} = \frac{2 {\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}}^2}{\varepsilon^2}.
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Let $\beta = {\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}} / \varepsilon$. The [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of $M(s)$ is $p_s(y) = \frac{1}{2 \beta} {\operatorname{exp}\mathopen{}\left\{-\mathopen{}\left|y - f(s)\right|\mathclose{} / \beta\right\}\mathclose{}}$. Let $s$ and $s'$ be [neighboring samples](#def-neighboring-samples). Then
>
> $$\begin{aligned}
> \frac{p_s(y)}{p_{s'}(y)}
> &= {\operatorname{exp}\mathopen{}\left\{\frac{\mathopen{}\left|y - f(s')\right|\mathclose{} - \mathopen{}\left|y - f(s)\right|\mathclose{}}{\beta}\right\}\mathclose{}} && \text{(density)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{\frac{\mathopen{}\left|f(s) - f(s')\right|\mathclose{}}{\beta}\right\}\mathclose{}} && \text{(triangle inequality)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{\frac{{\operatorname{GS}\mathopen{}\left(f\right)\mathclose{}}}{\beta}\right\}\mathclose{}} = \text{e}^{\varepsilon}. && \text{(sensitivity)}
> \end{aligned}
> \tag{14}$$
>
> The second line uses the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-triangle-inequality). [Lemma 1](#lem-private-values) gives the first claim. The second claim follows from the [formulas for the mean and the variance of a Laplace variable](https://morrison-lab.github.io/pds/distributions.html#thm-laplace-moments).

> **NOTE:**
>
> **Example 6 (A researcher who holds the true replies can publish a more accurate number)**  
>
> A researcher has the true replies of the $236$ students in [Example 2](#exm-exact-count), and publishes the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of smokers through the [Laplace mechanism](#def-laplace-mechanism). The [global sensitivity](#def-global-sensitivity) of the proportion is $1 / 236$. For $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}}$, the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) of the published number is
>
> $$\frac{\sqrt{2}}{236 {\ln\mathopen{}\left(3\right)\mathclose{}}} \approx 0.0055.
> \tag{15}$$
>
> With [randomized response](#def-randomized-response) and the same $\varepsilon$, the standard deviation of the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is $0.056$, about ten times as large ([Example 4](#exm-randomized-response-estimate)). But randomized response also hides the true replies from the researcher, who must know them for the Laplace mechanism.
>
> [Figure 1](#fig-privacy-noise) compares the two for other values of $\varepsilon$. The dotted line shows the error that is present without any privacy. In a large [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) where $20\%$ smoke, the proportion of smokers among $236$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws has standard deviation $0.026$.
>
> Show code
>
> ``` downlit
> # standard deviation added by two private mechanisms, for 236 students
> students <- 236
> privacy <- seq(0.25, 4, by = 0.01)
> curves <- cbind(
>   sqrt(exp(privacy) / students) / (exp(privacy) - 1),
>   sqrt(2) / (students * privacy)
> )
> line_colors <- c("#D55E00", "#0072B2", "black")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = privacy,
>   y = curves,
>   type = "l",
>   log = "y",
>   lty = 1:2,
>   lwd = 2,
>   col = line_colors[1:2],
>   ylim = c(0.001, 0.5),
>   yaxt = "n",
>   xlab = "Privacy parameter",
>   ylab = ""
> )
> axis(2, at = c(0.001, 0.01, 0.1), labels = c("0.001", "0.01", "0.1"))
> title(ylab = "Standard deviation", line = 4)
> abline(h = sqrt(0.2 * 0.8 / students), lty = 3, lwd = 2)
> legend(
>   "top",
>   legend = c("randomized response", "Laplace mechanism", "random sampling"),
>   col = line_colors,
>   lty = 1:3,
>   lwd = 2,
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.13),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](differential-privacy_files/figure-html/privacy-noise-1.svg)](differential-privacy_files/figure-html/privacy-noise-1.svg "Figure 1: Standard deviation that each mechanism adds to the proportion of smokers among 236 students. The dotted line is the standard deviation of the proportion among 236 independent draws from a population where 20\% smoke.")
>
> Figure 1: [Standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) that each [mechanism](#def-mechanism) adds to the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of smokers among $236$ students. The dotted line is the standard deviation of the proportion among $236$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws from a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) where $20\%$ smoke.

# 4 Using a private output, and using the data again

> **NOTE:**
>
> **Theorem 4 (A function of a private output is also private)**  
>
> Let the [mechanism](#def-mechanism) $M$ be $\varepsilon$-differentially private, and let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of its output that does not depend on the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). Then the mechanism $g(M(s))$ is also $\varepsilon$-differentially private: every two [neighboring samples](#def-neighboring-samples) $s$ and $s'$ and every [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $A$ satisfy
>
> $${\Pr\mathopen{}\left(g(M(s)) \in A\right)\mathclose{}} \le \text{e}^{\varepsilon} \, {\Pr\mathopen{}\left(g(M(s')) \in A\right)\mathclose{}}.
> \tag{16}$$

> **NOTE:**
>
> *Proof*. Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of outputs $y$ with $g(y) \in A$. Then $g(M(s)) \in A$ exactly when $M(s) \in B$. We apply [Equation 1](#eq-differential-privacy) to $B$.

> **NOTE:**
>
> **Theorem 5 (The privacy parameters of two mechanisms add)**  
>
> Let $M_1$ and $M_2$ be [mechanisms](#def-mechanism) that are [differentially private](#def-differential-privacy) with parameters $\varepsilon_1$ and $\varepsilon_2$. Suppose that for each [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) $s$ the outputs $M_1(s)$ and $M_2(s)$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). Suppose also that both outputs have [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) or both have [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf), and that these satisfy [Equation 2](#eq-private-values) with $\varepsilon_1$ for $M_1$ and $\varepsilon_2$ for $M_2$. Then the mechanism $M(s) = (M_1(s), M_2(s))$ is differentially private, and its parameter is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two parameters. Its mass function or density satisfies [Equation 2](#eq-private-values) with this sum, and every two [neighboring samples](#def-neighboring-samples) $s$ and $s'$ and every [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $A$ satisfy
>
> $${\Pr\mathopen{}\left(M(s) \in A\right)\mathclose{}} \le \text{e}^{\varepsilon_1 + \varepsilon_2} \, {\Pr\mathopen{}\left(M(s') \in A\right)\mathclose{}}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Let $p_s$ and $q_s$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) or [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of $M_1(s)$ and $M_2(s)$. The outputs are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so the pair has the mass function or density $p_s(y) q_s(z)$. For [neighboring samples](#def-neighboring-samples) $s$ and $s'$,
>
> $$p_s(y) q_s(z)
> \le \text{e}^{\varepsilon_1} p_{s'}(y) \, \text{e}^{\varepsilon_2} q_{s'}(z)
> = \text{e}^{\varepsilon_1 + \varepsilon_2} p_{s'}(y) q_{s'}(z).
> \tag{18}$$
>
> [Lemma 1](#lem-private-values) gives the result.

> **NOTE:**
>
> **Example 7 (One hundred private outputs can reveal the true count)**  
>
> In [Example 6](#exm-laplace-mechanism), the researcher publishes the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of smokers one hundred times. Each time the [Laplace](https://morrison-lab.github.io/pds/distributions.html#def-laplace) variable is new. Each output has the privacy parameter ${\ln\mathopen{}\left(3\right)\mathclose{}}$.
>
> - We apply [Theorem 5](#thm-composition) $99$ times and add one output each time. So all the outputs together are [differentially private](#def-differential-privacy) with parameter $100 {\ln\mathopen{}\left(3\right)\mathclose{}} \approx 110$. The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) $\text{e}^{110}$ on the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) gives almost no protection.
> - The average of the outputs has [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) $0.0055 / 10 = 0.00055$.
> - The true proportion is a whole number divided by $236$. A reader who rounds the average to the nearest such number gets the true count $47$, unless the average is wrong by more than $1 / 472 \approx 0.0021$. This number is about $3.9$ [standard deviations](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd).
>
> By [Theorem 4](#thm-post-processing), no calculation on *one* output weakens its privacy. The privacy parameter grows only when the researcher uses the true replies again.

# 5 Limits on the information in a private output

> **NOTE:**
>
> **Theorem 6 (The total error of a test of a private output has a positive lower bound)**  
>
> Let the [mechanism](#def-mechanism) $M$ be $\varepsilon$-differentially private, with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible outputs. Let $p$ and $q$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $M(s)$ and $M(s')$ for two [neighboring samples](#def-neighboring-samples) $s$ and $s'$. Then every [test between](testing-two-distributions.llms.md#def-two-distribution-test) $p$ and $q$ has a [total error](testing-two-distributions.llms.md#def-total-testing-error) with a positive [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound):
>
> $${{\operatorname{err}_{p, q}}\mathopen{}\left(\Psi\right)\mathclose{}} \ge \frac{2}{1 + \text{e}^{\varepsilon}}.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. Let $a$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the [test](testing-two-distributions.llms.md#def-two-distribution-test) chooses $q$ when the output comes from $p$. Let $b$ be the probability that it chooses $p$ when the output comes from $q$. The [total error](testing-two-distributions.llms.md#def-total-testing-error) is $a + b$.
>
> The [test](testing-two-distributions.llms.md#def-two-distribution-test) chooses $p$ with probability $1 - a$ under $p$ and $b$ under $q$. It chooses $q$ with probability $1 - b$ under $q$ and $a$ under $p$. So [Equation 1](#eq-differential-privacy) gives
>
> $$1 - a \le \text{e}^{\varepsilon} b
> \quad \text{and} \quad
> 1 - b \le \text{e}^{\varepsilon} a.
> \tag{20}$$
>
> We add these two [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality): $2 - (a + b) \le \text{e}^{\varepsilon} (a + b)$. Then we solve for $a + b$.

> **NOTE:**
>
> **Example 8 (Learning about one student from a private output)**  
>
> A person knows the replies of $235$ of the students in [Example 2](#exm-exact-count), and wants to know whether the last student smokes. The person sees only the output of an $\varepsilon$-differentially private [mechanism](#def-mechanism).
>
> - For $\varepsilon= {\ln\mathopen{}\left(3\right)\mathclose{}}$, [Equation 19](#eq-private-testing) gives a [total error](testing-two-distributions.llms.md#def-total-testing-error) of at least $2 / 4 = 0.5$.
> - [Randomized response](#def-randomized-response) attains this [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound). The [test](testing-two-distributions.llms.md#def-two-distribution-test) says that the student smokes when the report is yes. It is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$ for a smoker and for a nonsmoker, so the total error is $1/4 + 1/4 = 0.5$.
>
> A person who ignores the output and always says yes has total error $1$.
>
> Randomized response attains the lower bound for every $\varepsilon$, because its test is wrong with probability $1 / (1 + \text{e}^{\varepsilon})$ for each kind of student. [Figure 2](#fig-private-testing) shows this least total error.
>
> Show code
>
> ``` downlit
> # least total error of a test of one private output
> privacy_levels <- seq(0, 6, by = 0.02)
> least_total_error <- function(privacy) 2 / (1 + exp(privacy))
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = privacy_levels,
>   y = least_total_error(privacy_levels),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1),
>   xlab = "Privacy parameter",
>   ylab = "Least total error"
> )
> # the example's survey, with two coin flips per person
> points(x = log(3), y = least_total_error(log(3)), pch = 19, col = "#0072B2")
> par(old_par)
> ```
>
> [![](differential-privacy_files/figure-html/private-testing-1.svg)](differential-privacy_files/figure-html/private-testing-1.svg "Figure 2: Least total error of a test that learns about one student, over every differentially private mechanism with the given parameter. The dot marks the privacy parameter {\ln\mathopen{}\left(3\right)\mathclose{}}.")
>
> Figure 2: Least [total error of a test](testing-two-distributions.llms.md#def-total-testing-error) that learns about one student, over every [differentially private](#def-differential-privacy) [mechanism](#def-mechanism) with the given parameter. The dot marks the privacy parameter ${\ln\mathopen{}\left(3\right)\mathclose{}}$.

> **NOTE:**
>
> **Theorem 7 (Bounded ratios give a bounded divergence)**  
>
> Let $\varepsilon$ be a positive number, and let $p$ and $q$ be positive [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Suppose that for every $k$ the [ratios](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p(k) / q(k)$ and $q(k) / p(k)$ are at most $\text{e}^{\varepsilon}$. Then the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between $p$ and $q$ is [bounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \le \varepsilon^2.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. By the definition of the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}
> &= \sum_{k=1}^{K} \mathopen{}\left(p(k) - q(k)\right)\mathclose{} {\ln\mathopen{}\left(\frac{p(k)}{q(k)}\right)\mathclose{}} && \text{(divergence)} \\
> &\le \varepsilon\sum_{k=1}^{K} \mathopen{}\left|p(k) - q(k)\right|\mathclose{} && \text{(ratio)} \\
> &= 2 \varepsilon\, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}. && \text{(distance)}
> \end{aligned}
> \tag{22}$$
>
> The second line holds because the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of each [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) is between $-\varepsilon$ and $\varepsilon$. The last line uses [a formula](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) for the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance). [The least total error of a test is one minus this distance](testing-two-distributions.llms.md#thm-least-testing-error). The proof of [Theorem 6](#thm-private-testing) uses only the [ratios](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). So its [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) also holds here:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le 1 - \frac{2}{1 + \text{e}^{\varepsilon}} = \frac{\text{e}^{\varepsilon} - 1}{\text{e}^{\varepsilon} + 1}.
> \tag{23}$$
>
> It remains to show that the right side is at most $\varepsilon/ 2$. Let
>
> $$h(\varepsilon) = \varepsilon\mathopen{}\left(\text{e}^{\varepsilon} + 1\right)\mathclose{} - 2 \mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}.
> \tag{24}$$
>
> The [first](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) and [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of $h$ are
>
> $$h'(\varepsilon) = 1 + (\varepsilon- 1) \text{e}^{\varepsilon}
> \quad \text{and} \quad
> h''(\varepsilon) = \varepsilon\text{e}^{\varepsilon}.
> \tag{25}$$
>
> The second derivative is not negative for $\varepsilon\ge 0$, and both $h$ and $h'$ are zero at $0$. So $h'$ and $h$ are not negative for $\varepsilon\ge 0$. We divide $h(\varepsilon)$ by $2 \mathopen{}\left(\text{e}^{\varepsilon} + 1\right)\mathclose{}$, which shows that the right side of [Equation 23](#eq-private-tv) is at most $\varepsilon/ 2$. So the last line of [Equation 22](#eq-private-divergence-tv) is at most $\varepsilon^2$.

> **NOTE:**
>
> **Example 9 (Divergence between the reports of a smoker and a nonsmoker)**  
>
> In [Example 3](#exm-randomized-response-coins), a smoker’s report is yes with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$, and a nonsmoker’s report is yes with probability $1/4$. Each of the two [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is
>
> $$\tfrac{3}{4} {\ln\mathopen{}\left(3\right)\mathclose{}} + \tfrac{1}{4} {\ln\mathopen{}\left(\tfrac{1}{3}\right)\mathclose{}} = \tfrac{1}{2} {\ln\mathopen{}\left(3\right)\mathclose{}} \approx 0.549.
> \tag{26}$$
>
> Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is about $1.10$, and the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) in [Equation 21](#eq-private-divergence) is ${\ln\mathopen{}\left(3\right)\mathclose{}}^2 \approx 1.21$.
>
> [Figure 3](#fig-private-divergence) compares the two for other privacy parameters.
>
> Show code
>
> ``` downlit
> # sum of the two divergences between reports, and its upper bound
> privacy_levels <- seq(0, 4, by = 0.02)
> truth_gap <- (exp(privacy_levels) - 1) / (exp(privacy_levels) + 1)
> divergence_colors <- c("#0072B2", "#D55E00")
> old_par <- par(mar = c(6.5, 4, 1, 1), las = 1)
> matplot(
>   x = privacy_levels,
>   y = cbind(2 * privacy_levels * truth_gap, privacy_levels^2),
>   type = "l",
>   lty = 1:2,
>   lwd = 2,
>   col = divergence_colors,
>   xlab = "Privacy parameter",
>   ylab = "Sum of the two divergences"
> )
> legend(
>   "bottom",
>   legend = c("randomized response", "upper bound"),
>   col = divergence_colors,
>   lty = 1:2,
>   lwd = 2,
>   horiz = TRUE,
>   text.width = NA,
>   bty = "n",
>   inset = c(0, -0.4),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](differential-privacy_files/figure-html/private-divergence-1.svg)](differential-privacy_files/figure-html/private-divergence-1.svg "Figure 3: Sum of the two divergences between the reports of a smoker and a nonsmoker in randomized response, and the upper bound in Theorem 7.")
>
> Figure 3: [Sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between the reports of a smoker and a nonsmoker in [randomized response](#def-randomized-response), and the [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) in [Theorem 7](#thm-private-divergence).

> **NOTE:**
>
> **Theorem 8 (A private output contains a bounded amount of information about the sample)**  
>
> Let $X_1, \ldots, X_{n}$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $S = (X_1, \ldots, X_{n})$. Let the [mechanism](#def-mechanism) $M$ be $\varepsilon$-differentially private, with finitely many possible outputs. When $S = s$, the output has the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $M(s)$. Then the [mutual information](mutual-information.llms.md#def-mutual-information) between the output and the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample), in [nats](entropy.llms.md#def-nat), has an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound):
>
> $${\mathbb{I}\mathopen{}\left(S ; M(S)\right)\mathclose{}} \le \frac{n\varepsilon^2}{2}.
> \tag{27}$$

> **NOTE:**
>
> *Proof*. We can leave out each output that has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) zero for every [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). By [Lemma 1](#lem-private-values), an output that is possible for one [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is possible for its neighbors, and so for every sample.
>
> Let $p_i(y \mid x_1, \ldots, x_i)$ be the [conditional probability](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) of the output $y$ when the first $i$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) are $x_1, \ldots, x_i$. Then $p_0(y)$ is the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $M(S)$, and $p_{n}$ is its [conditional mass function](https://morrison-lab.github.io/pds/random-variables.html#def-cond-pmf) for the whole sample. The [formula for mutual information as a divergence](mutual-information.llms.md#thm-mutual-information-kl) gives
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(S ; M(S)\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{p_{n}(M(S) \mid S)}{p_0(M(S))}\right)\mathclose{}}\right]\mathclose{}} \\
> &= \sum_{i=1}^{n} {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{p_i(M(S) \mid X_1, \ldots, X_i)}{p_{i-1}(M(S) \mid X_1, \ldots, X_{i-1})}\right)\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{28}$$
>
> The second line holds because the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) telescopes. We show that each term of the sum is at most $\varepsilon^2 / 2$.
>
> Fix $i$ and $x_1, \ldots, x_{i-1}$. Let $u(x)$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $X_i = x$, and let $v_x(y) = p_i(y \mid x_1, \ldots, x_{i-1}, x)$. The observations are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so $v_x(y)$ is a [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the numbers $p_{n}(y \mid x_1, \ldots, x_{i-1}, x, x_{i+1}, \ldots, x_{n})$ over the values of the later observations. The [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) do not depend on $x$. By [Lemma 1](#lem-private-values), $v_x(y) \le \text{e}^{\varepsilon} v_{x'}(y)$ for every two values $x$ and $x'$ with positive probability.
>
> The mass function $p_{i-1}$ is the weighted average $\bar{v}(y) = \sum_{x'} u(x') v_{x'}(y)$. It is an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over an $x'$ that has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $u(x')$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $-{\ln\mathopen{}\left(t\right)\mathclose{}}$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) the positive numbers, so by [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#thm-jensen-expectation),
>
> $$\begin{aligned}
> \sum_x u(x) {{D_{\mathrm{KL}}}\mathopen{}\left(v_x \,\Vert\, \bar{v}\right)\mathclose{}}
> &\le \sum_{x, x'} u(x) u(x') {{D_{\mathrm{KL}}}\mathopen{}\left(v_x \,\Vert\, v_{x'}\right)\mathclose{}} \\
> &= \frac{1}{2} \sum_{x, x'} u(x) u(x') \mathopen{}\left({{D_{\mathrm{KL}}}\mathopen{}\left(v_x \,\Vert\, v_{x'}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(v_{x'} \,\Vert\, v_x\right)\mathclose{}}\right)\mathclose{} \\
> &\le \frac{\varepsilon^2}{2}.
> \end{aligned}
> \tag{29}$$
>
> The second line exchanges the names $x$ and $x'$, and the third line is [Theorem 7](#thm-private-divergence). The left side is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of term $i$ when $X_1, \ldots, X_{i-1}$ are $x_1, \ldots, x_{i-1}$. Its [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) does not depend on these values, so each of the $n$ terms is at most $\varepsilon^2 / 2$.

> **NOTE:**
>
> **Corollary 1 (The selection gap of a private choice is at most half of the privacy parameter)**  
>
> In the setting of the [selection gap](pac-bayes-bounds.llms.md#def-selection-gap), let the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) take [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let an $\varepsilon$-differentially private [mechanism](#def-mechanism) choose $J$ from the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). Then the selection gap of $J$ is at most half of the privacy parameter:
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{} \le \frac{\varepsilon}{2}.
> \tag{30}$$

> **NOTE:**
>
> *Proof*. The [theorem on choices with little information](pac-bayes-bounds.llms.md#thm-selection-gap-information) gives the first line of this display, and [Theorem 8](#thm-private-information) gives the second:
>
> $$\begin{aligned}
> \mathopen{}\left|{\mathbb{E}\mathopen{}\left[A_J - m_J\right]\mathclose{}}\right|\mathclose{}
> &\le \sqrt{\frac{{\mathbb{I}\mathopen{}\left(J ; S\right)\mathclose{}}}{2 n}} \\
> &\le \sqrt{\frac{\varepsilon^2}{4}} = \frac{\varepsilon}{2}.
> \end{aligned}
> \tag{31}$$

> **NOTE:**
>
> **Example 10 (A private choice between any number of candidates)**  
>
> In the setting of [Corollary 1](#cor-private-selection-gap), an analyst has $n= 1000$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) and chooses one of $K$ [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) after seeing them.
>
> - If the choice is [differentially private](#def-differential-privacy) with $\varepsilon= 0.05$, then the [selection gap](pac-bayes-bounds.llms.md#def-selection-gap) is at most $0.025$ for every $K$.
> - Without privacy, [the upper bound that uses the number of candidates](pac-bayes-bounds.llms.md#cor-selection-gap-count) is $\sqrt{{\ln\mathopen{}\left(K\right)\mathclose{}} / 2000}$. It is $0.048$ for $K = 100$ and $0.083$ for $K = 10^6$.
>
> So privacy for the people in the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) also protects the analyst from a choice that fits only this sample.

# 6 The cost of private reports

> **NOTE:**
>
> **Theorem 9 (The divergence between private reports has an upper bound that uses the total variation distance)**  
>
> Let $p$ and $q$ be [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Let $M$ be an $\varepsilon$-differentially private [mechanism](#def-mechanism) for a [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible outputs. Let $p_M$ and $q_M$ be the mass functions of its output when the observation comes from $p$ and from $q$. Then the [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) between $p_M$ and $q_M$ have an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that uses the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between $p$ and $q$:
>
> $$\begin{aligned}
> &{{D_{\mathrm{KL}}}\mathopen{}\left(p_M \,\Vert\, q_M\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(q_M \,\Vert\, p_M\right)\mathclose{}} \\
> &\quad \le {\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2.
> \end{aligned}
> \tag{32}$$

> **NOTE:**
>
> *Proof*. Let $v_x(y)$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the output $y$ when the [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) is $x$. We leave out each output that has probability zero for every $x$. By [Lemma 1](#lem-private-values), every other output has positive probability for every $x$. Fix $y$, let $c$ be the smallest of the numbers $v_1(y), \ldots, v_K(y)$, and let $d(x) = p(x) - q(x)$. Then $c > 0$. Two [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) of one observation are always [neighboring samples](#def-neighboring-samples), so [Lemma 1](#lem-private-values) gives $v_x(y) - c \le \mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{} c$ for every $x$.
>
> The numbers $d(x)$ add to zero, so we can subtract $c$ from each $v_x(y)$:
>
> $$p_M(y) - q_M(y) = \sum_{x=1}^{K} d(x) v_x(y) = \sum_{x=1}^{K} d(x) \mathopen{}\left(v_x(y) - c\right)\mathclose{}.
> \tag{33}$$
>
> [The absolute values of the numbers](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum) $d(x)$ add to $2 {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. So the positive ones add to ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$, and the negative ones add to $-{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. So the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the difference is at most ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{} c$. Both $p_M(y)$ and $q_M(y)$ are [weighted averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the $v_x(y)$, so $c$ is at most each of them.
>
> For every positive number $t$, ${\ln\mathopen{}\left(t\right)\mathclose{}}$ is at most $t - 1$. Let $a$ and $b$ be numbers that are at least $c$, and suppose first that $a$ is the larger one. Then the choice $t = a / b$ gives
>
> $$(a - b) {\ln\mathopen{}\left(\frac{a}{b}\right)\mathclose{}} \le \frac{(a - b)^2}{c}.
> \tag{34}$$
>
> Both sides keep their values when we exchange $a$ and $b$, so [Equation 34](#eq-local-privacy-log) also holds if $b$ is the larger one. We take $a = p_M(y)$ and $b = q_M(y)$:
>
> $$\begin{aligned}
> \mathopen{}\left(p_M(y) - q_M(y)\right)\mathclose{} {\ln\mathopen{}\left(\frac{p_M(y)}{q_M(y)}\right)\mathclose{}}
> &\le \frac{\mathopen{}\left(p_M(y) - q_M(y)\right)\mathclose{}^2}{c} \\
> &\le {\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \, c \\
> &\le {\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2 \, p_M(y).
> \end{aligned}
> \tag{35}$$
>
> We add this over $y$. The left sides add to the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), and the numbers $p_M(y)$ add to $1$.

> **NOTE:**
>
> **Corollary 2 (A test from private reports requires a minimum number of people)**  
>
> In the setting of [Theorem 9](#thm-local-privacy-contraction), let $p$ and $q$ be different. Let $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) all come from $p$ or all come from $q$. Each person gives one report through $M$, and the reports are also independent. Suppose that a [test](testing-two-distributions.llms.md#def-two-distribution-test) uses the reports to choose between $p$ and $q$, and has [total error](testing-two-distributions.llms.md#def-total-testing-error) at most $1/2$. Then the number of people has the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound)
>
> $$n\ge \frac{1}{{\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2} \, {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}^2}.
> \tag{36}$$

> **NOTE:**
>
> *Proof*. The smaller of the two [divergences](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) is at most half of their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). The [total error](testing-two-distributions.llms.md#def-total-testing-error) does not change when we exchange $p$ and $q$ and also exchange the two choices of the [test](testing-two-distributions.llms.md#def-two-distribution-test), so we can suppose that ${{D_{\mathrm{KL}}}\mathopen{}\left(p_M \,\Vert\, q_M\right)\mathclose{}}$ is the smaller one. By the [theorem on small divergences and total error](testing-two-distributions.llms.md#thm-testing-sample-size), the total error is at least
>
> $$1 - \sqrt{\tfrac{n}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_M \,\Vert\, q_M\right)\mathclose{}}}
> \ge 1 - \tfrac{1}{2} \sqrt{n} \mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{} {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}.
> \tag{37}$$
>
> If the total error is at most $1/2$, then the subtracted term is at least $1/2$. We solve for $n$.

> **NOTE:**
>
> **Example 11 (Telling a smoking rate of 20% from a rate of 25%)**  
>
> In one [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) $20\%$ of the people smoke, and in another $25\%$ do. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of one reply is $0.05$. We want a [test](testing-two-distributions.llms.md#def-two-distribution-test) with [total error](testing-two-distributions.llms.md#def-total-testing-error) at most $0.5$.
>
> - With true replies, $200$ people are enough. The test that compares the number of smokers with the best threshold has total error about $0.40$.
> - With $\varepsilon$-differentially private reports for $\varepsilon= 0.1$, [Equation 36](#eq-local-privacy-sample-size) says that at least $36{,}164$ people are necessary.
> - For the same $\varepsilon$, [randomized response](#def-randomized-response) from $100{,}000$ people has total error about $0.43$.
>
> So strong privacy for each person can multiply the necessary number of people by more than one hundred. [Figure 4](#fig-local-privacy-sample-size) shows the numbers of people for other privacy parameters. For parameters above about $1$, the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is smaller than the number of people that a test needs with true replies, so there it does not show how many extra people privacy requires.
>
> Show code
>
> ``` downlit
> # people needed to tell a smoking rate of 0.2 from 0.25 with total error 0.5
> privacy_levels <- seq(0.1, 3, by = 0.01)
> report_yes <- function(privacy, rate) {
>   (1 + (exp(privacy) - 1) * rate) / (1 + exp(privacy))
> }
> # by the normal approximation, each kind of error is 1/4
> # if the threshold is this many standard deviations from both means
> quarter <- qnorm(0.75)
> people_needed <- function(low, high) {
>   spread <- sqrt(low * (1 - low)) + sqrt(high * (1 - high))
>   (quarter * spread / (high - low))^2
> }
> needed <- cbind(
>   people_needed(
>     low = report_yes(privacy_levels, 0.2),
>     high = report_yes(privacy_levels, 0.25)
>   ),
>   1 / ((exp(privacy_levels) - 1)^2 * 0.05^2)
> )
> needed_colors <- c("#0072B2", "#D55E00", "black")
> old_par <- par(mar = c(6.5, 6, 1, 1), las = 1)
> matplot(
>   x = privacy_levels,
>   y = needed,
>   type = "l",
>   log = "y",
>   lty = 1:2,
>   lwd = 2,
>   col = needed_colors[1:2],
>   xlim = c(0, 3),
>   ylim = c(10, 100000),
>   yaxt = "n",
>   xlab = "Privacy parameter",
>   ylab = ""
> )
> people_ticks <- 10^(1:5)
> axis(
>   side = 2,
>   at = people_ticks,
>   labels = format(people_ticks, big.mark = ",", scientific = FALSE, trim = TRUE)
> )
> title(ylab = "Number of people", line = 4.5)
> abline(h = people_needed(low = 0.2, high = 0.25), lty = 3, lwd = 2)
> legend(
>   "bottom",
>   legend = c("randomized response", "lower bound", "true replies"),
>   col = needed_colors,
>   lty = 1:3,
>   lwd = 2,
>   horiz = TRUE,
>   text.width = NA,
>   bty = "n",
>   inset = c(0, -0.38),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![](differential-privacy_files/figure-html/local-privacy-sample-size-1.svg)](differential-privacy_files/figure-html/local-privacy-sample-size-1.svg "Figure 4: Number of people for a test with total error 0.5 between populations where 20\% and 25\% of the people smoke. The numbers for randomized response and for true replies use a normal approximation. The lower bound is the one in Equation 36. It continues below the plot.")
>
> Figure 4: Number of people for a [test](testing-two-distributions.llms.md#def-two-distribution-test) with [total error](testing-two-distributions.llms.md#def-total-testing-error) $0.5$ between [populations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) where $20\%$ and $25\%$ of the people smoke. The numbers for [randomized response](#def-randomized-response) and for true replies use a [normal](https://morrison-lab.github.io/pds/random-variables.html#def-normal) approximation. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is the one in [Equation 36](#eq-local-privacy-sample-size). It continues below the plot.

# 7 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources, and other definitions of privacy). Warner ([1965](#ref-warner1965randomized)) introduced [randomized response](#def-randomized-response). Dwork et al. ([2006](#ref-dwork2006calibrating)) introduced [differential privacy](#def-differential-privacy) and [global sensitivity](#def-global-sensitivity), under other names, and proved that the [Laplace mechanism](#def-laplace-mechanism) is private. Chapter 8 of Duchi ([2026](#ref-duchi2026information)) covers all of these ideas.
>
> [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 10.2.1 of Duchi ([2026](#ref-duchi2026information)) has the same form as [Theorem 9](#thm-local-privacy-contraction). It holds for any set of values, and its right side is four times as large. Duchi et al. ([2018](#ref-duchi2018minimax)) use a similar [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) for [minimax lower bounds](minimax-lower-bounds.llms.md). Dwork et al. ([2015](#ref-dwork2015reusable)) use [differential privacy](#def-differential-privacy) to keep a holdout set valid when an analyst uses it many times.
>
> In [Equation 1](#eq-differential-privacy), some definitions add a small number to the right side ([Duchi 2026, sec. 8.2](#ref-duchi2026information)). With these definitions, a [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) variable with a suitable [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) can replace the [Laplace](https://morrison-lab.github.io/pds/distributions.html#def-laplace) variable in [Equation 12](#eq-laplace-mechanism).

> **NOTE:**
>
> **Exercise 1 (A survey with one false report in ten)** In a survey, each person [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) reports the true reply with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$ and the opposite reply with probability $0.1$.
>
> For which number $\varepsilon$ is this survey [randomized response](#def-randomized-response)?

> **NOTE:**
>
> *Solution 1*. [Exercise 1](#exr-true-nine-in-ten) describes [randomized response](#def-randomized-response) with $\varepsilon= {\ln\mathopen{}\left(9\right)\mathclose{}} \approx 2.20$. In [Equation 3](#eq-randomized-response), the true reply has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\text{e}^{\varepsilon} / (1 + \text{e}^{\varepsilon})$ and the opposite reply has probability $1 / (1 + \text{e}^{\varepsilon})$. The [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two probabilities is $\text{e}^{\varepsilon}$. In this survey the ratio is $0.9 / 0.1 = 9$, so $\text{e}^{\varepsilon} = 9$.

> **NOTE:**
>
> **Exercise 2 (The number behind the reports)** In the survey of [Exercise 1](#exr-true-nine-in-ten), $1000$ people give reports, and $260$ of the reports are yes.
>
> What is the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) from [Theorem 2](#thm-randomized-response-estimate) for the [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of true replies that are yes?

> **NOTE:**
>
> *Solution 2*. The [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is $0.2$. The [proportion](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of yes among the reports is $260 / 1000 = 0.26$, and $\text{e}^{\varepsilon} = 9$ by [Exercise 1](#exr-true-nine-in-ten). So [Equation 5](#eq-randomized-response-estimate) gives
>
> $$\frac{(1 + 9) \times 0.26 - 1}{9 - 1} = \frac{1.6}{8} = 0.2.
> \tag{38}$$
>
> The estimate agrees with a direct count. If $200$ of the $1000$ true replies are yes, then about $0.9 \times 200 = 180$ of them are reported as yes, and about $0.1 \times 800 = 80$ of the others are too. These two numbers add to $260$.

> **NOTE:**
>
> **Exercise 3 (Publishing a mean age)** A researcher has the ages of $1000$ people, and treats every age as a number from $0$ to $100$. The researcher publishes the [mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) age through the [Laplace mechanism](#def-laplace-mechanism) with $\varepsilon= 0.5$.
>
> What is the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) of the number that the [mechanism](#def-mechanism) adds?

> **NOTE:**
>
> *Solution 3*. The [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) is about $0.28$ years. One changed age moves the [mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) by at most $100 / 1000 = 0.1$, so the [global sensitivity](#def-global-sensitivity) is $0.1$. The added number has the [Laplace distribution](https://morrison-lab.github.io/pds/distributions.html#def-laplace) with scale $0.1 / 0.5 = 0.2$. Its standard deviation is $\sqrt{2}$ times the scale:
>
> $$\sqrt{2} \times 0.2 \approx 0.283.
> \tag{39}$$

> **NOTE:**
>
> **Exercise 4 (Ten private means of the same people)** The researcher of [Exercise 3](#exr-private-mean-age) wants to publish the [means](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) of ten measurements on the same people, each measured on a scale from $0$ to $100$. Each mean goes through its own [Laplace mechanism](#def-laplace-mechanism), all with the same privacy parameter, and the ten added numbers are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). The researcher wants [Theorem 5](#thm-composition) to show that the ten outputs together are $0.5$-differentially private.
>
> What is the smallest [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) that the number added to each mean can have?

> **NOTE:**
>
> *Solution 4*. The smallest [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) is about $2.8$, ten times as large as for one [mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean). We apply [Theorem 5](#thm-composition) nine times and add one output each time. So the privacy parameters of the ten outputs add, and each output can have a parameter of at most $0.5 / 10 = 0.05$. The [global sensitivity](#def-global-sensitivity) of each mean is $0.1$, as in [Exercise 3](#exr-private-mean-age). The scale of each added number is $0.1 / 0.05 = 2$, and its standard deviation is $2 \sqrt{2} \approx 2.83$.

> **NOTE:**
>
> **Exercise 5 (A private output changes the odds by a bounded factor)**  
>
> A person knows that the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) is one of two [neighboring samples](#def-neighboring-samples) $s$ and $s'$, and gives them positive [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $w$ and $1 - w$. The person then sees the output $y$ of an $\varepsilon$-differentially private [mechanism](#def-mechanism) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) possible outputs.
>
> Show that the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) of $s$ after seeing $y$ are at most $\text{e}^{\varepsilon}$ times the odds before.

> **NOTE:**
>
> *Solution 5*.
>
> Let $p_s(y)$ and $p_{s'}(y)$ be the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the output $y$ for the two [samples](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample). The output $y$ is possible for one of the samples, so by [Lemma 1](#lem-private-values) it is possible for both. By [Bayes’ theorem](https://morrison-lab.github.io/pds/probability-basics.html#thm-bayes), the [odds](https://morrison-lab.github.io/pds/probability-basics.html#def-odds) of $s$ after seeing $y$ are
>
> $$\frac{w \, p_s(y)}{(1 - w) \, p_{s'}(y)}.
> \tag{40}$$
>
> The odds before are $w / (1 - w)$. By [Lemma 1](#lem-private-values), the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_s(y) / p_{s'}(y)$ is at most $\text{e}^{\varepsilon}$ ([Duchi 2026](#ref-duchi2026information), proposition 8.1.6).

# Further reading

> **NOTE:**
>
> - Duchi ([2026, chap. 8](#ref-duchi2026information)): private [mechanisms](differential-privacy.llms.md#def-mechanism) and the privacy that remains when several of them use one person’s record. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Duchi, John C., Michael I. Jordan, and Martin J. Wainwright. 2018. “Minimax Optimal Procedures for Locally Private Estimation.” *Journal of the American Statistical Association* 113 (521): 182–201. <https://doi.org/10.1080/01621459.2017.1389735>.

Dwork, Cynthia, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth. 2015. “The Reusable Holdout: Preserving Validity in Adaptive Data Analysis.” *Science* 349 (6248): 636–38. <https://doi.org/10.1126/science.aaa9375>.

Dwork, Cynthia, Frank McSherry, Kobbi Nissim, and Adam Smith. 2006. “Calibrating Noise to Sensitivity in Private Data Analysis.” In *Theory of Cryptography*, vol. 3876. Lecture Notes in Computer Science. Springer. <https://doi.org/10.1007/11681878_14>.

Venables, W. N., and B. D. Ripley. 2002. *Modern Applied Statistics with S*. 4th ed. Springer. <https://doi.org/10.1007/978-0-387-21706-2>.

Warner, Stanley L. 1965. “Randomized Response: A Survey Technique for Eliminating Evasive Answer Bias.” *Journal of the American Statistical Association* 60 (309): 63–69. <https://doi.org/10.1080/01621459.1965.10480775>.

Wikipedia contributors. 2026a. *Differential Privacy — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Differential_privacy>.

Wikipedia contributors. 2026b. *Randomized Response — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Randomized_response>.

Back to top
