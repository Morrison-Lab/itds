# Assouad’s method

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 13:54:47 (PST)

Many studies [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) more than one number. A trial estimates the success [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of every treatment, and a regression estimates one [coefficient](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) for every [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate). A [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) of such an estimate shows how much any other method could improve it. [Assouad’s method](minimax-lower-bounds.llms.md#thm-assouad) finds one by asking a separate question for each component: which of two values does it have? Its simple form uses one separation and one [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) the [components](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), so the worst component [limits](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) every term. [A stronger form](#thm-assouad-averages) has a separate term for each component, and gives lower bounds for groups of different sizes, for [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression), and for a whole curve. All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so divergences are in [nats](entropy.llms.md#def-nat).

# 1 One question for each component

> **NOTE:**
>
> **Definition 1 (Hypercube family)** Divide the entries of a parameter vector into $k$ blocks. A block can be a single entry. For each block $j$, choose two different values: $\theta_{j, 0}$ and $\theta_{j, 1}$. A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $v= (v_1, \ldots, v_{k})$ of zeros and ones gives the parameter
>
> $$\theta_{v} \stackrel{\text{def}}{=}\mathopen{}\left(\theta_{1, v_1}, \ldots, \theta_{k, v_{k}}\right)\mathclose{}.
> \tag{1}$$
>
> A **hypercube family** has these $2^{k}$ parameters, and for each one a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p_{v}$ of the whole [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), on one [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) ([Duchi 2026, sec. 9.5.1](#ref-duchi2026information)). The separation of block $j$ is the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between its two values, $\Delta_{j} \stackrel{\text{def}}{=}\mathopen{}\left\lVert\theta_{j, 1} - \theta_{j, 0}\right\rVert\mathclose{}$. The list ${{v}^{(j)}}$ is $v$ with entry $j$ changed.

> **NOTE:**
>
> **Example 1 (Three treatments, each with one of two success probabilities)** Each of three treatments works with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$. Every treatment is a block with one entry. The two values are $\theta_{j, 0} = 0.5$ and $\theta_{j, 1} = 0.6$, so every separation is $0.1$. The $2^3 = 8$ [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) are the corners of the cube in [Figure 1](#fig-hypercube-family). The list $v= (0, 1, 1)$ gives the parameter $(0.5, 0.6, 0.6)$, and ${{v}^{(1)}} = (1, 1, 1)$ is the other end of an edge.
>
> Show code
>
> ``` downlit
> # the corners of a cube, drawn in two dimensions
> corners <- expand.grid(first = 0:1, second = 0:1, third = 0:1)
> across <- 2.4 * corners$first + 0.9 * corners$third
> up <- 1.6 * corners$second + 0.6 * corners$third
> old_par <- par(mar = c(0, 0, 2, 0))
> plot(
>   x = across,
>   y = up,
>   type = "n",
>   axes = FALSE,
>   ann = FALSE,
>   xlim = c(-0.5, 3.8),
>   ylim = c(-0.3, 2.5)
> )
> for (start in 1:8) {
>   for (end in 1:8) {
>     changed <- which(corners[start, ] != corners[end, ])
>     if (start < end && length(changed) == 1) {
>       in_first <- changed == 1
>       segments(
>         x0 = across[start],
>         y0 = up[start],
>         x1 = across[end],
>         y1 = up[end],
>         lwd = if (in_first) 4 else 1.5,
>         lty = if (in_first) 1 else 2,
>         col = if (in_first) "#0072B2" else "gray40"
>       )
>     }
>   }
> }
> points(x = across, y = up, pch = 21, bg = "white", cex = 5)
> text(x = across, y = up, labels = do.call(paste0, corners))
> legend(
>   x = "top",
>   inset = c(0, -0.08),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = c(4, 1.5),
>   lty = c(1, 2),
>   col = c("#0072B2", "gray40"),
>   legend = c("first entry changes", "another entry changes")
> )
> par(old_par)
> ```
>
> [![](assouad-method_files/figure-html/hypercube-family-1.svg)](assouad-method_files/figure-html/hypercube-family-1.svg "Figure 1: The eight lists of a hypercube family with three blocks. Each edge joins two lists that differ in one entry.")
>
> Figure 1: The eight [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of a [hypercube family](#def-hypercube-family) with three [blocks](#def-hypercube-family). Each edge joins two lists that differ in one entry.

> **NOTE:**
>
> **Definition 2 (Average mass functions of a block)** Take a [hypercube family](#def-hypercube-family) with $k$ [blocks](#def-hypercube-family). Half of the $2^{k}$ [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) have $v_{j} = 0$, and the other half have $v_{j} = 1$. The two **average mass functions of block** $j$ average $p_{v}$ over these two halves ([Duchi 2026, sec. 9.5.2](#ref-duchi2026information)):
>
> $$\begin{aligned}
> {{{\bar{p}}_{j, 0}}\mathopen{}\left(\omega\right)\mathclose{}} &\stackrel{\text{def}}{=}\frac{1}{2^{k- 1}} \sum_{v: v_{j} = 0} p_{v}(\omega), \\
> {{{\bar{p}}_{j, 1}}\mathopen{}\left(\omega\right)\mathclose{}} &\stackrel{\text{def}}{=}\frac{1}{2^{k- 1}} \sum_{v: v_{j} = 1} p_{v}(\omega).
> \end{aligned}
> \tag{2}$$
>
> They are the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) when fair coin flips choose the entries [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) the other blocks.

> **NOTE:**
>
> **Example 2 (A report that says only whether two treatments differ)**  
>
> Each of two treatments has success [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.6$. A laboratory knows both, and reports only whether they are different. The report is $\omega= 1$ for different probabilities, and $\omega= 0$ for equal ones.
>
> | $v$      | parameter    | report    | $p_{v}(1)$ |
> |:---------|:-------------|:----------|-----------:|
> | $(0, 0)$ | $(0.5, 0.5)$ | equal     |        $0$ |
> | $(0, 1)$ | $(0.5, 0.6)$ | different |        $1$ |
> | $(1, 0)$ | $(0.6, 0.5)$ | different |        $1$ |
> | $(1, 1)$ | $(0.6, 0.6)$ | equal     |        $0$ |
>
> Table 1: The report for each of the four parameters.
>
> For the first treatment, we average these probabilities over the two [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) with $v_1 = 0$, and then over the two lists with $v_1 = 1$:
>
> $${{{\bar{p}}_{1, 0}}\mathopen{}\left(1\right)\mathclose{}} = \frac{0 + 1}{2} = \frac{1}{2}
> \quad \text{and} \quad
> {{{\bar{p}}_{1, 1}}\mathopen{}\left(1\right)\mathclose{}} = \frac{1 + 0}{2} = \frac{1}{2}.
> \tag{3}$$
>
> The two [average mass functions](#def-component-average) are equal, although changing one entry of $v$ always changes the report.

> **NOTE:**
>
> **Theorem 1 (Assouad’s method: each block adds the error of one test)** Let $\hat{\theta}$ be an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of the parameter of a [hypercube family](#def-hypercube-family), computed from the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). Its [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse), averaged over the $2^{k}$ [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), is at least a sum with one term for each block. The term contains the separation $\Delta_{j}$ and the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two [average mass functions of the block](#def-component-average):
>
> $$\frac{1}{2^{k}} \sum_{v} {\operatorname{MSE}_{\theta_{v}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> \ge \sum_{j=1}^{k} \frac{\Delta_{j}^2}{8} \mathopen{}\left(1 - {{d_{\mathrm{TV}}}\mathopen{}\left({{\bar{p}}_{j, 0}}, {{\bar{p}}_{j, 1}}\right)\mathclose{}}\right)\mathclose{}.
> \tag{4}$$
>
> If a [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) contains the $2^{k}$ parameters, then the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) ${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}$ over the parameter space is at least the right side too.

> **NOTE:**
>
> *Proof*. Let $\hat{\theta}_{j}$ be block $j$ of $\hat{\theta}$. The [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between $\hat{\theta}$ and $\theta_{v}$ is the sum of the squared distances for the [blocks](#def-hypercube-family), so
>
> $$\frac{1}{2^{k}} \sum_{v} {\operatorname{MSE}_{\theta_{v}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> = \sum_{j=1}^{k} \frac{1}{2^{k}} \sum_{v} {\mathbb{E}_{v}\mathopen{}\left[{\mathopen{}\left\lVert\hat{\theta}_{j} - \theta_{j, v_{j}}\right\rVert\mathclose{}}^2\right]\mathclose{}}.
> \tag{5}$$
>
> Fix a block $j$. The value $\theta_{j, v_{j}}$ depends only on the entry $v_{j}$. So we divide the sum over the [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) into the lists with $v_{j} = 0$ and the lists with $v_{j} = 1$. In each half, the average of the [expectations](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is one expectation under the average [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf):
>
> $$\begin{aligned}
> \frac{1}{2^{k}} \sum_{v} {\mathbb{E}_{v}\mathopen{}\left[{\mathopen{}\left\lVert\hat{\theta}_{j} - \theta_{j, v_{j}}\right\rVert\mathclose{}}^2\right]\mathclose{}}
> &= \frac{1}{2} \sum_{\omega} {{{\bar{p}}_{j, 0}}\mathopen{}\left(\omega\right)\mathclose{}} {\mathopen{}\left\lVert\hat{\theta}_{j}(\omega) - \theta_{j, 0}\right\rVert\mathclose{}}^2 \\
> &\quad + \frac{1}{2} \sum_{\omega} {{{\bar{p}}_{j, 1}}\mathopen{}\left(\omega\right)\mathclose{}} {\mathopen{}\left\lVert\hat{\theta}_{j}(\omega) - \theta_{j, 1}\right\rVert\mathclose{}}^2.
> \end{aligned}
> \tag{6}$$
>
> The right side is the average error of an [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) for a problem with the two parameter values $\theta_{j, 0}$ and $\theta_{j, 1}$. Their distance is $\Delta_{j}$, and the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) come from ${{\bar{p}}_{j, 0}}$ or from ${{\bar{p}}_{j, 1}}$. We treat the whole [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) as one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation). By [the lemma about estimators and guesses](minimax-lower-bounds.llms.md#lem-estimate-to-guess), the average error is at least $\Delta_{j}^2 / 4$ times the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a guess of the value is wrong. The guess is a [test between](testing-two-distributions.llms.md#def-two-distribution-test) the two [average mass functions](#def-component-average), and each of them is the true one with probability $\tfrac{1}{2}$. So the probability of a wrong guess is half of the [total error](testing-two-distributions.llms.md#def-total-testing-error) of the [test](testing-two-distributions.llms.md#def-two-distribution-test), which is [at least one minus the total variation distance](testing-two-distributions.llms.md#thm-least-testing-error). Therefore the average error is at least
>
> $$\frac{\Delta_{j}^2}{4} \cdot\frac{1}{2} \mathopen{}\left(1 - {{d_{\mathrm{TV}}}\mathopen{}\left({{\bar{p}}_{j, 0}}, {{\bar{p}}_{j, 1}}\right)\mathclose{}}\right)\mathclose{}.
> \tag{7}$$
>
> We add these [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) over the blocks. The largest of the $2^{k}$ [mean squared errors](https://morrison-lab.github.io/sds/estimation.html#def-mse) is at least their average, which proves the last claim.

> **NOTE:**
>
> **Example 3 (A report on the difference says little about each treatment)**  
>
> In [Example 2](#exm-component-average), the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two [average mass functions](#def-component-average) is $0$ for each treatment, and the separations are $0.1$. By [Theorem 1](#thm-assouad-averages), every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has a [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) whose average over the four [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is at least
>
> $$2 \cdot\frac{0.1^2}{8} \mathopen{}\left(1 - 0\right)\mathclose{} = 0.0025.
> \tag{8}$$
>
> The estimator that always says $(0.55, 0.55)$ has mean squared error $2 \cdot 0.05^2 = 0.005$.
>
> A [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) that looks only at [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of neighboring lists says nothing here. The reports for $v$ and ${{v}^{(j)}}$ are always different, so the total variation distance between $p_{v}$ and $p_{{{v}^{(j)}}}$ is $1$.

> **NOTE:**
>
> **Corollary 1 (It is enough to compare lists that differ in one entry)** Take a [hypercube family](#def-hypercube-family) with $k$ [blocks](#def-hypercube-family). For each block $j$, the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the two [average mass functions](#def-component-average) is at most the average distance between neighboring [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left({{\bar{p}}_{j, 0}}, {{\bar{p}}_{j, 1}}\right)\mathclose{}}
> \le \frac{1}{2^{k}} \sum_{v} {{d_{\mathrm{TV}}}\mathopen{}\left(p_{v}, p_{{{v}^{(j)}}}\right)\mathclose{}}.
> \tag{9}$$
>
> Suppose also that every block has the same separation $\Delta$. Let $B$ be the average, over the lists $v$ and the blocks $j$, of the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p_{{{v}^{(j)}}} \,\Vert\, p_{v}\right)\mathclose{}}$ in [nats](entropy.llms.md#def-nat). Then [Theorem 1](#thm-assouad-averages) gives, for every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ from the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set),
>
> $$\frac{1}{2^{k}} \sum_{v} {\operatorname{MSE}_{\theta_{v}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> \ge \frac{k\Delta^2}{8} \mathopen{}\left(1 - \sqrt{\frac{B}{2}}\right)\mathclose{}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) is [half the sum of the absolute differences](https://morrison-lab.github.io/pds/entropy.html#thm-tv-distance-half-sum). A [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $v$ with $v_{j} = 0$ has the neighbor ${{v}^{(j)}}$, and these neighbors are all the lists with entry $1$ at position $j$. So
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left({{\bar{p}}_{j, 0}}, {{\bar{p}}_{j, 1}}\right)\mathclose{}}
> &= \frac{1}{2} \sum_{\omega} \mathopen{}\left|\frac{1}{2^{k- 1}} \sum_{v: v_{j} = 0} \mathopen{}\left(p_{v}(\omega) - p_{{{v}^{(j)}}}(\omega)\right)\mathclose{}\right|\mathclose{} \\
> &\le \frac{1}{2^{k- 1}} \sum_{v: v_{j} = 0} \frac{1}{2} \sum_{\omega} \mathopen{}\left|p_{v}(\omega) - p_{{{v}^{(j)}}}(\omega)\right|\mathclose{} \\
> &= \frac{1}{2^{k- 1}} \sum_{v: v_{j} = 0} {{d_{\mathrm{TV}}}\mathopen{}\left(p_{v}, p_{{{v}^{(j)}}}\right)\mathclose{}}.
> \end{aligned}
> \tag{11}$$
>
> The last sum does not change if we take the lists with $v_{j} = 1$ instead, because the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) stays the same when its two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) change places. So it is half of the sum over all lists, which gives [Equation 9](#eq-assouad-neighbors-distance).
>
> If $B$ is infinite, the right side of the second claim is $-\infty$, so the claim is true. Now suppose that $B$ is finite. We average [Equation 9](#eq-assouad-neighbors-distance) over the [blocks](#def-hypercube-family):
>
> $$\begin{aligned}
> \frac{1}{k} \sum_{j=1}^{k} {{d_{\mathrm{TV}}}\mathopen{}\left({{\bar{p}}_{j, 0}}, {{\bar{p}}_{j, 1}}\right)\mathclose{}}
> &\le \frac{1}{k2^{k}} \sum_{j=1}^{k} \sum_{v} {{d_{\mathrm{TV}}}\mathopen{}\left(p_{v}, p_{{{v}^{(j)}}}\right)\mathclose{}} \\
> &\le \frac{1}{k2^{k}} \sum_{j=1}^{k} \sum_{v} \sqrt{\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{{{v}^{(j)}}} \,\Vert\, p_{v}\right)\mathclose{}}} \\
> &\le \sqrt{\tfrac{1}{2} B}.
> \end{aligned}
> \tag{12}$$
>
> The second step is [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker). The third step is [Jensen’s inequality](https://morrison-lab.github.io/pds/jensens-inequality.html#cor-jensen-expectation-concave), because the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) on the numbers that are at least $0$. The average over the lists and the blocks is an [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation): choose one list and one block, and give every choice the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). We insert this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) into [Equation 4](#eq-assouad-averages) with $\Delta_{j} = \Delta$.

> **NOTE:**
>
> **Example 4 (Four treatments with fifty patients each)**  
>
> Each of four treatments has success [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.5$ or $0.55$, and each is given to $50$ patients. This [hypercube family](#def-hypercube-family) has $k= 4$ [blocks](#def-hypercube-family). Each block has separation $\Delta= 0.05$. Two neighboring [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) differ in one treatment only, so the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between their results is that of $50$ tosses of one coin. The chunk [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) it over the two directions and computes the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Equation 10](#eq-assouad-neighbors).
>
> Show code
>
> ``` downlit
> success <- c(low = 0.5, high = 0.55)
> coin_divergence <- function(p, q) {
>   p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))
> }
> up <- coin_divergence(success[["low"]], success[["high"]])
> down <- coin_divergence(success[["high"]], success[["low"]])
> information <- 50 * (up + down) / 2
> separation <- success[["high"]] - success[["low"]]
> error_bound <- 4 * separation^2 / 8 * (1 - sqrt(information / 2))
> middle_error <- 4 * (separation / 2)^2
> signif(
>   c(
>     information = information,
>     error_bound = error_bound,
>     middle_error = middle_error
>   ),
>   3
> )
> ```
>
>     #>  information  error_bound middle_error 
>     #>     0.251000     0.000807     0.002500
>
> Every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has a [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) that, averaged over the $16$ lists, is at least 0.00081. The estimator that always gives $0.525$ for each treatment has the error 0.0025, about 3 times as large.

# 2 Groups of different sizes

> **NOTE:**
>
> **Corollary 2 (With groups of different sizes, the lower bound adds one over each size)**  
>
> A trial gives treatment $j$ to ${n_{j}}$ patients, for $j= 1, \ldots, k$. Every group has at least $3$ patients, and all the results are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). The success [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta_1, \ldots, \theta_{k}$ can be any numbers in $\mathopen{}\left[0, 1\right]\mathclose{}$. Every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ of the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of success probabilities has [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse)
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge \frac{3}{256} \sum_{j=1}^{k} \frac{1}{{n_{j}}}.
> \tag{13}$$
>
> The vector of the $k$ observed [proportions](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of successes has worst-case mean squared error $\tfrac{1}{4} \sum_{j=1}^{k} \tfrac{1}{{n_{j}}}$.

> **NOTE:**
>
> *Proof*. We use a [hypercube family](#def-hypercube-family) with one treatment in each block,
>
> $$\theta_{j, 0} = \frac{1}{2}
> \quad \text{and} \quad
> \theta_{j, 1} = \frac{1}{2} + \Delta_{j},
> \quad \text{where} \quad
> \Delta_{j} = \sqrt{\frac{3}{16 {n_{j}}}}.
> \tag{14}$$
>
> Let $v_{j} = 0$. The [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) for $v$ and for ${{v}^{(j)}}$ differ only in the results of group $j$, which are ${n_{j}}$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) flips of a coin. The separation $\Delta_{j}$ is at most $\tfrac{1}{4}$, because the group has at least $3$ patients. So [the divergence between a fair coin and a coin with probability](testing-two-distributions.llms.md#exr-kl-divergence-small-bias) $\tfrac{1}{2} + \Delta_{j}$ of heads is at most $\tfrac{8}{3} \Delta_{j}^2$ [nats](entropy.llms.md#def-nat). Independent results that have the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) under both [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) do not change the divergence, and [the divergence grows in proportion to the number of flips](testing-two-distributions.llms.md#thm-kl-divergence-n-fold), so
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p_{v}, p_{{{v}^{(j)}}}\right)\mathclose{}}
> &\le \sqrt{\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{v} \,\Vert\, p_{{{v}^{(j)}}}\right)\mathclose{}}} && \text{(Pinsker's inequality)} \\
> &\le \sqrt{\tfrac{1}{2} {n_{j}} \cdot\tfrac{8}{3} \Delta_{j}^2} && \text{(} {n_{j}} \text{ flips)} \\
> &= \tfrac{1}{2}. && \text{(value of } \Delta_{j} \text{)}
> \end{aligned}
> \tag{15}$$
>
> By [Equation 9](#eq-assouad-neighbors-distance), the [distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between the [average mass functions](#def-component-average) of each block is at most $\tfrac{1}{2}$ too. So the term for treatment $j$ in [Equation 4](#eq-assouad-averages) is at least $\Delta_{j}^2 / 16 = 3 / (256 {n_{j}})$.
>
> For the last claim, the [mean squared error of a proportion](minimax-lower-bounds.llms.md#exm-worst-case-mse) is largest when the true probability is $\tfrac{1}{2}$. There it is $1 / (4 {n_{j}})$, and all $k$ probabilities can be $\tfrac{1}{2}$ at the same time.

> **NOTE:**
>
> **Example 5 (The smallest group determines most of the error)**  
>
> Three treatments are given to $25$, $100$, and $400$ patients. The sum in [Equation 13](#eq-unequal-groups) is
>
> $$\frac{1}{25} + \frac{1}{100} + \frac{1}{400} = 0.0525.
> \tag{16}$$
>
> So the observed [proportions](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) have [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) $0.0525 / 4 \approx 0.0131$, and no [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has less than $\tfrac{3}{256} \cdot 0.0525 \approx 0.0006$. The group of $25$ patients gives $76\%$ of both numbers. Three groups of $175$ patients use the same number of patients, and the sum is only $3 / 175 \approx 0.0171$.

# 3 The coefficients of a logistic regression

> **NOTE:**
>
> **Lemma 1 (The divergence between two logistic outcomes is at most one eighth of the squared difference in log-odds)** Let $\eta_0$ and $\eta_1$ be [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let ${\operatorname{expit}\mathopen{}\left(\eta\right)\mathclose{}} = \text{e}^{\eta} / (1 + \text{e}^{\eta})$ be the logistic function. Let $p_0$ and $p_1$ be the [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a binary [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) that is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\operatorname{expit}\mathopen{}\left(\eta_0\right)\mathclose{}}$ and with probability ${\operatorname{expit}\mathopen{}\left(\eta_1\right)\mathclose{}}$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between $p_0$ and $p_1$, in [nats](entropy.llms.md#def-nat), is at most one eighth of the [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) difference in [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p_0 \,\Vert\, p_1\right)\mathclose{}} \le \frac{{\mathopen{}\left(\eta_1 - \eta_0\right)\mathclose{}}^2}{8}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Let $A(\eta) = {\ln\mathopen{}\left(1 + \text{e}^{\eta}\right)\mathclose{}}$. An [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) $y$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\text{e}^{y\eta- A(\eta)}$ when the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) are $\eta$. So the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) is
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_0 \,\Vert\, p_1\right)\mathclose{}}
> &= {\mathbb{E}_{0}\mathopen{}\left[\mathopen{}\left(Y\eta_0 - A(\eta_0)\right)\mathclose{} - \mathopen{}\left(Y\eta_1 - A(\eta_1)\right)\mathclose{}\right]\mathclose{}} \\
> &= A(\eta_1) - A(\eta_0) - {\mathopen{}\left(\eta_1 - \eta_0\right)\mathclose{}} \, {\operatorname{expit}\mathopen{}\left(\eta_0\right)\mathclose{}}.
> \end{aligned}
> \tag{18}$$
>
> The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $A$ is the logistic function, so the right side is the difference between $A(\eta_1)$ and the [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) of $A$ at $\eta_0$. By [Taylor’s theorem](https://morrison-lab.github.io/vcods/optimization-optimality.html#thm-taylor-1d), this difference is $\tfrac{1}{2} A''(\eta) {\mathopen{}\left(\eta_1 - \eta_0\right)\mathclose{}}^2$ for a number $\eta$ between $\eta_0$ and $\eta_1$. The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) is
>
> $$A''(\eta) = {\operatorname{expit}\mathopen{}\left(\eta\right)\mathclose{}} \mathopen{}\left(1 - {\operatorname{expit}\mathopen{}\left(\eta\right)\mathclose{}}\right)\mathclose{} \le \frac{1}{4},
> \tag{19}$$
>
> because the product of a number and one minus the number is at most $\tfrac{1}{4}$.

> **NOTE:**
>
> **Example 6 (Log-odds of zero and one)**  
>
> Let the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) be $\eta_0 = 0$ and $\eta_1 = 1$. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of success are ${\operatorname{expit}\mathopen{}\left(0\right)\mathclose{}} = 0.5$ and ${\operatorname{expit}\mathopen{}\left(1\right)\mathclose{}} \approx 0.731$. The formula in [Equation 18](#eq-logistic-divergence-exact) gives the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) in [nats](entropy.llms.md#def-nat):
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_0 \,\Vert\, p_1\right)\mathclose{}}
> &= {\ln\mathopen{}\left(1 + \text{e}^{1}\right)\mathclose{}} - {\ln\mathopen{}\left(1 + \text{e}^{0}\right)\mathclose{}} - \tfrac{1}{2} \\
> &\approx 0.120.
> \end{aligned}
> \tag{20}$$
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Lemma 1](#lem-logistic-divergence) is $1^2 / 8 = 0.125$, a little larger.

> **NOTE:**
>
> **Theorem 2 (Every estimator of logistic regression coefficients has an error of at least a sum over the covariates)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n}$ be known [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) with $k$ entries each. Let $x_{ij}$ be entry $j$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{i}$. For each $j$, at least one of the numbers $x_{1 j}, \ldots, x_{nj}$ is not zero. The [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) $Y_1, \ldots, Y_{n}$ follow the [logistic regression model](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) ${\Pr\mathopen{}\left(Y_{i} = 1\right)\mathclose{}} = {\operatorname{expit}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{i}\right)\mathclose{}}$.
>
> The [parameter space](https://morrison-lab.github.io/sds/bayesian-inference.html#def-parameter-space) contains every vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ whose entries are at least $0$, and whose entry $j$ is at most
>
> $$\Delta_{j} = \frac{2}{\sqrt{\sum_{i=1}^{n} x_{ij}^2}},
> \quad \text{for } j= 1, \ldots, k.
> \tag{21}$$
>
> Then every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ has [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse)
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge \sum_{j=1}^{k} \frac{1}{4 \sum_{i=1}^{n} x_{ij}^2}.
> \tag{22}$$

> **NOTE:**
>
> *Proof*. We use a [hypercube family](#def-hypercube-family) with one [coefficient](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) in each block. The two values of coefficient $j$ are $0$ and $\Delta_{j}$. If we change entry $j$ of a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $v$, then the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) of [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) $i$ increase or decrease by $\Delta_{j} x_{ij}$. The outcomes are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so their [divergences](https://morrison-lab.github.io/pds/entropy.html#def-divergence) add:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p_{v} \,\Vert\, p_{{{v}^{(j)}}}\right)\mathclose{}}
> &\le \sum_{i=1}^{n} \frac{\Delta_{j}^2 x_{ij}^2}{8} && \text{(divergence of each outcome)} \\
> &= \frac{1}{2}. && \text{(value of } \Delta_{j} \text{)}
> \end{aligned}
> \tag{23}$$
>
> The first step is [Lemma 1](#lem-logistic-divergence). By [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker), the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between $p_{v}$ and $p_{{{v}^{(j)}}}$ is at most $\sqrt{\tfrac{1}{2} \cdot\tfrac{1}{2}} = \tfrac{1}{2}$. By [Equation 9](#eq-assouad-neighbors-distance) and [Theorem 1](#thm-assouad-averages), coefficient $j$ adds at least $\Delta_{j}^2 / 16$ to the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), which is the term in [Equation 22](#eq-logistic-lower-bound).

> **NOTE:**
>
> **Example 7 (Survival on the Titanic)**  
>
> We use [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) to model whether each of the $2201$ people on the Titanic survived. The two [covariates](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) are the constant $1$ and an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of whether the person was a woman or girl. The chunk compares the terms of [Equation 22](#eq-logistic-lower-bound) with the large-sample [variances](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$, where each [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\tfrac{1}{2}$.
>
> Show code
>
> ``` downlit
> people <- as.data.frame(Titanic)
> female <- as.numeric(people$Sex == "Female")
> covariates <- cbind(constant = 1, female = female)
>
> # sums of squares and products over people, not over rows of the table
> cross_products <- crossprod(covariates * sqrt(people$Freq))
> lower_bound <- 1 / (4 * diag(cross_products))
> # at zero coefficients, the information matrix is a quarter of these sums
> mle_variance <- diag(solve(cross_products / 4))
> signif(rbind(lower_bound, mle_variance), 3)
> ```
>
>     #>              constant   female
>     #> lower_bound  0.000114 0.000532
>     #> mle_variance 0.002310 0.010800
>
> The [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) add to 0.00065, and the variances add to 0.013. The two numbers differ by a factor of 20. The indicator has the larger lower bound and the larger variance, because only 470 of the people were women or girls.

# 4 An unknown curve

> **NOTE:**
>
> **Definition 3 (Lipschitz function)**  
>
> Let $L$ be a positive number. A function $\mu$ on $\mathopen{}\left[0, 1\right]\mathclose{}$ is $L$-Lipschitz if the change in its value is at most $L$ times the change in its [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) ([Wikipedia contributors 2026](#ref-wikipedia_lipschitz_continuity)):
>
> $$\mathopen{}\left|{\mu\mathopen{}\left(x\right)\mathclose{}} - {\mu\mathopen{}\left(x'\right)\mathclose{}}\right|\mathclose{} \le L\mathopen{}\left|x- x'\right|\mathclose{}
> \quad \text{for all } x\text{ and } x' \text{ in } \mathopen{}\left[0, 1\right]\mathclose{}.
> \tag{24}$$

> **NOTE:**
>
> **Example 8 (A disease probability that changes slowly with age)**  
>
> Let $x$ be a person’s age divided by $100$, and let ${\mu\mathopen{}\left(x\right)\mathclose{}}$ be the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a person of that age has a disease. Suppose that this probability changes by at most $0.01$ per year of age, over parts of a year too. Then $\mu$ is $1$-[Lipschitz](#def-lipschitz-function). The line ${\mu\mathopen{}\left(x\right)\mathclose{}} = \tfrac{1}{4} + \tfrac{x}{2}$ is $1$-Lipschitz, because its [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) is $\tfrac{1}{2}$. The function that is $0$ below age $50$ and $1$ from age $50$ on is not $L$-Lipschitz for any $L$.

> **NOTE:**
>
> **Lemma 2 (Small bumps on a flat curve are hard to detect)** At each of the positions $i/ n$, for $i= 1, \ldots, n$, we observe one binary [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome). The outcomes are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and the outcome at $x$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\mu\mathopen{}\left(x\right)\mathclose{}}$. The function $\mu$ is $L$-Lipschitz, with values in $\mathopen{}\left[0, 1\right]\mathclose{}$. The parameter is the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of the $n$ numbers ${\mu\mathopen{}\left(i/ n\right)\mathclose{}}$. Let $m$ be a positive even number that is at most $n$. Suppose that it satisfies
>
> $$m(m^2 + 2) \le \frac{3 n^2}{2 L^2}.
> \tag{25}$$
>
> Then every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ of the parameter satisfies
>
> $$\frac{1}{n} {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge \frac{1}{384} {\mathopen{}\left(\frac{Lm}{n}\right)\mathclose{}}^{2}.
> \tag{26}$$
>
> The left side is the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse), averaged over the $n$ positions.

> **NOTE:**
>
> *Proof*. Let $k$ be the [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) part of $n/ m$. We divide the positions into $k$ [blocks](#def-hypercube-family) of $m$ neighboring positions, and put the positions that remain into the last block. Fewer than $m$ positions remain, so $k$ is at least $n/ (2 m)$.
>
> *The [hypercube family](#def-hypercube-family).* Block $j$ has a bump on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $(j- 1) m/ n$ to $jm/ n$. Let ${{g_{j}}\mathopen{}\left(x\right)\mathclose{}}$ be $L$ times the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) from $x$ to the nearer end of this interval if $x$ is inside it, and $0$ otherwise. For a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $v$ of $k$ zeros and ones, let
>
> $$\mu_{v}(x) = \frac{1}{2} + \sum_{j=1}^{k} v_{j} {{g_{j}}\mathopen{}\left(x\right)\mathclose{}}.
> \tag{27}$$
>
> The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of $\mu_{v}$ is always $0$, $L$, or $-L$, so the function is $L$-Lipschitz. The values of $\mu_{v}$ at the positions of block $j$ depend only on $v_{j}$, so the [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of values form a [hypercube family](#def-hypercube-family).
>
> *The separation.* At the first $m$ positions of a block, the bump has the heights $L/ n$ times $1, 2, \ldots, \tfrac{m}{2}, \ldots, 2, 1, 0$. Its height is $0$ at the positions that remain in the last block. Each number below $\tfrac{m}{2}$ appears twice, so the [formula for a sum of squares](https://morrison-lab.github.io/mcs/chapters/induction.html#exr-squares-sum-faded) gives
>
> $$\begin{aligned}
> \Delta^2
> &= \frac{L^2}{n^2} \mathopen{}\left(2 \mathopen{}\left(1^2 + 2^2 + \cdots+ {\mathopen{}\left(\tfrac{m}{2}\right)\mathclose{}}^{2}\right)\mathclose{} - {\mathopen{}\left(\tfrac{m}{2}\right)\mathclose{}}^{2}\right)\mathclose{} \\
> &= \frac{L^2}{n^2} \cdot\frac{m(m^2 + 2)}{12} \\
> &\le \frac{1}{8}.
> \end{aligned}
> \tag{28}$$
>
> The last step is [Equation 25](#eq-bumps-block-size). Every height is at most $\Delta$, so the values of $\mu_{v}$ are at least $\tfrac{1}{2}$ and at most $\tfrac{1}{2} + \sqrt{\tfrac{1}{8}} \approx 0.85$. These values are [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
>
> *The distance between neighbors.* For every positive number $y$, ${\ln\mathopen{}\left(y\right)\mathclose{}}$ is at most $y- 1$. So the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between a coin with probability $\tfrac{1}{2} + {g_{j}}$ of heads and a fair coin is at most
>
> $$\mathopen{}\left(\tfrac{1}{2} + {g_{j}}\right)\mathclose{} \cdot 2 {g_{j}} - \mathopen{}\left(\tfrac{1}{2} - {g_{j}}\right)\mathclose{} \cdot 2 {g_{j}} = 4 {g_{j}}^2.
> \tag{29}$$
>
> We add this over the positions of block $j$. If $v_{j} = 1$, then the divergence ${{D_{\mathrm{KL}}}\mathopen{}\left(p_{v} \,\Vert\, p_{{{v}^{(j)}}}\right)\mathclose{}}$ is at most $4 \Delta^2$. By [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker), the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between neighbors is at most $\sqrt{2 \Delta^2} \le \tfrac{1}{2}$.
>
> *The sum.* By [Theorem 1](#thm-assouad-averages) and [Equation 9](#eq-assouad-neighbors-distance), the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) is at least $k\Delta^2 / 16$, so
>
> $$\begin{aligned}
> \frac{1}{n} {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> &\ge \frac{k}{n} \cdot\frac{\Delta^2}{16} && \text{(add over the blocks)} \\
> &\ge \frac{\Delta^2}{32 m} && \text{(} k\ge n/ (2 m) \text{)} \\
> &= \frac{L^2 (m^2 + 2)}{384 n^2} && \text{(value of } \Delta^2 \text{)} \\
> &\ge \frac{1}{384} {\mathopen{}\left(\frac{Lm}{n}\right)\mathclose{}}^{2}.
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> **Example 9 (Ten possible bumps among 1000 people)** Take $n= 1000$ people and $L= 1$. The block size $m= 100$ satisfies [Equation 25](#eq-bumps-block-size), because $100 \cdot 10{,}002$ is less than $1{,}500{,}000$. There are $10$ [blocks](#def-hypercube-family), and each bump has height $0.05$. [Figure 2](#fig-bumps-lower-bound) shows the function for one [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of zeros and ones. By [Lemma 2](#lem-bumps-lower-bound), every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) has a [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse), averaged over the positions, of at least $0.1^2 / 384 \approx 0.000026$ for some $1$-Lipschitz function.
>
> Show code
>
> ``` downlit
> # a function with a bump on some of ten blocks, and one of its neighbors
> bump_list <- c(1, 0, 1, 1, 0, 0, 1, 1, 0, 1)
> n_blocks <- length(bump_list)
> corner <- seq(0, 1, by = 1 / (2 * n_blocks))
> bump_heights <- function(bumps) {
>   0.5 + c(0, rbind(bumps / (2 * n_blocks), 0))
> }
> neighbor <- replace(bump_list, 6, 1)
> # the ends and the middle of block 6
> in_block <- 11:13
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> plot(
>   x = corner,
>   y = bump_heights(bump_list),
>   type = "l",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 0.6),
>   xlab = "Position",
>   ylab = "Probability of the outcome"
> )
> lines(
>   x = corner[in_block],
>   y = bump_heights(neighbor)[in_block],
>   lwd = 2,
>   lty = 2,
>   col = "#D55E00"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("one function", "a neighbor, in block 6")
> )
> par(old_par)
> ```
>
> [![](assouad-method_files/figure-html/bumps-lower-bound-1.svg)](assouad-method_files/figure-html/bumps-lower-bound-1.svg "Figure 2: One function from the hypercube family in the proof of Lemma 2, for 1000 people and Lipschitz constant 1, and the part of a neighboring function that differs from it.")
>
> Figure 2: One function from the [hypercube family](#def-hypercube-family) in the proof of [Lemma 2](#lem-bumps-lower-bound), for 1000 people and [Lipschitz](#def-lipschitz-function) constant 1, and the part of a neighboring function that differs from it.

> **NOTE:**
>
> **Theorem 3 (The error for an unknown curve decreases like the sample size to the power minus two thirds)** In the setting of [Lemma 2](#lem-bumps-lower-bound), let the [Lipschitz](#def-lipschitz-function) constant $L$ be at least $1$, and let the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size $n$ be at least $3 L$. The smallest [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse), averaged over the positions, is between two multiples of ${\mathopen{}\left(L/ n\right)\mathclose{}}^{2 / 3}$:
>
> $$\frac{1}{1536} {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2/3}
> \le \inf_{\hat{\theta}} \frac{1}{n} {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \le
> 17 {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2/3}.
> \tag{31}$$

> **NOTE:**
>
> *Proof*. Let $s= {\mathopen{}\left(n/ L\right)\mathclose{}}^{2/3}$. The number $s$ is at least $3^{2/3} \approx 2.08$ and at most $n$.
>
> *The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).* Let $m$ be the largest even number that is at most $s$. Then $m$ is at least $s/ 2$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $m$ is at least $4$, so $2$ is at most half of that square. Therefore
>
> $$m(m^2 + 2)
> \le \tfrac{3}{2} m^3
> \le \tfrac{3}{2} s^3
> = \frac{3 n^2}{2 L^2}.
> \tag{32}$$
>
> So [Lemma 2](#lem-bumps-lower-bound) gives
>
> $$\begin{aligned}
> \frac{1}{n} {{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}}
> &\ge \frac{1}{384} \cdot\frac{L^2}{n^2} \cdot\frac{s^2}{4} && \text{(} m\ge s/ 2 \text{)} \\
> &= \frac{1}{1536} {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2} {\mathopen{}\left(\frac{n}{L}\right)\mathclose{}}^{4/3} && \text{(value of } s\text{)} \\
> &= \frac{1}{1536} {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2/3}.
> \end{aligned}
> \tag{33}$$
>
> *The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).* Let $m$ be $s$ rounded up to an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers), so $m$ is at most $s+ 1 \le 2 s$. We divide the positions into blocks of neighboring positions. Every block has at least $m$ positions and fewer than $2 m$. At each position of a block, the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of the [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) in that block that are $1$.
>
> The mean of this estimate is an average of values of $\mu$ at positions that are less than $2 m/ n$ apart. So its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) is at most $2 Lm/ n$. Its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is at most $1 / (4 m)$, because each outcome has variance at most $\tfrac{1}{4}$. [The mean squared error is the squared bias plus the variance](https://morrison-lab.github.io/sds/estimation.html#thm-mse-bias-variance), so at every position it is at most
>
> $$\begin{aligned}
> {\mathopen{}\left(\frac{2 Lm}{n}\right)\mathclose{}}^{2} + \frac{1}{4 m}
> &\le \frac{16 L^2 s^2}{n^2} + \frac{1}{4 s} && \text{(} m\text{ is between } s\text{ and } 2 s\text{)} \\
> &= \mathopen{}\left(16 + \tfrac{1}{4}\right)\mathclose{} {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2/3} && \text{(value of } s\text{)} \\
> &\le 17 {\mathopen{}\left(\frac{L}{n}\right)\mathclose{}}^{2/3}.
> \end{aligned}
> \tag{34}$$

> **NOTE:**
>
> **Example 10 (An unknown curve needs more people than an unknown number)**  
>
> For one unknown [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), [the minimax risk is between two multiples](minimax-lower-bounds.llms.md#cor-coin-minimax-risk) of $1 / n$. So $10$ times as many people divide these multiples by $10$. For a [Lipschitz](#def-lipschitz-function) curve, the error is between two multiples of $n^{-2/3}$. There, $10$ times as many people divide these multiples only by $10^{2/3} \approx 4.6$.
>
> The block size in the proof of [Theorem 3](#thm-curve-rate) grows with the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size. It is about ${\mathopen{}\left(n/ L\right)\mathclose{}}^{2/3}$, so for $L= 1$ it is $100$ people out of $1000$ and $10{,}000$ people out of $1{,}000{,}000$. A much smaller block has too few [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) to average, and in a much larger block the curve can change too much.

# 5 Exercises and sources

> **NOTE:**
>
> **Exercise 1 (Halving the error for an unknown curve)** In [Theorem 3](#thm-curve-rate), the [Lipschitz](#def-lipschitz-function) constant $L$ stays the same. In [Corollary 2](#cor-unequal-groups), every group grows by the same factor.
>
> By what factor must the [sample](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample) size $n$ increase to halve the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Equation 31](#eq-curve-rate)? Compare this factor with the one that halves the lower bound in [Equation 13](#eq-unequal-groups).

> **NOTE:**
>
> *Solution 1*. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the curve is a constant times $n^{-2/3}$. If $n$ increases by the factor $c$, then the lower bound is multiplied by $c^{-2/3}$. We solve $c^{-2/3} = \tfrac{1}{2}$:
>
> $$c= 2^{3/2} \approx 2.83.
> \tag{35}$$
>
> In [Equation 13](#eq-unequal-groups), every term is a constant divided by a group size. So the lower bound for the success [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is halved when every group has twice as many patients.

> **NOTE:**
>
> **Exercise 2 (Ages in decades)** A [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) in [Theorem 2](#thm-logistic-lower-bound) is a person’s age in years. We record the same ages in decades instead.
>
> By what factor does the term for this covariate in [Equation 22](#eq-logistic-lower-bound) change?

> **NOTE:**
>
> *Solution 2*. An age in decades is one tenth of the age in years, so each value $x_{ij}$ is divided by $10$. The term for the [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) becomes
>
> $$\begin{aligned}
> \frac{1}{4 \sum_{i=1}^{n} {\mathopen{}\left(x_{ij} / 10\right)\mathclose{}}^{2}}
> &= \frac{1}{4 \cdot\tfrac{1}{100} \sum_{i=1}^{n} x_{ij}^2} && \text{(factor)} \\
> &= 100 \cdot\frac{1}{4 \sum_{i=1}^{n} x_{ij}^2}. && \text{(divide)}
> \end{aligned}
> \tag{36}$$
>
> The term is $100$ times as large. The [coefficient](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) is now the change in the [log-odds](https://morrison-lab.github.io/pds/probability-basics.html#def-log-odds) for ten years of age, which is ten times the change for one year. Its errors are ten times as large, and their [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) are $100$ times as large.

> **NOTE:**
>
> *Remark 1* (Sources, and other uses of the method). Section 9.5 of Duchi ([2026](#ref-duchi2026information)) covers Assouad’s method for [estimation errors](https://morrison-lab.github.io/sds/estimation.html#def-estimation-error) of many kinds. Its [Theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) 9.5.2 is the source of [Theorem 1](#thm-assouad-averages), and its [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) (9.5.4) corresponds to [Corollary 1](#cor-assouad-neighbors). Its Example 9.5.4 finds a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) from the sum of all the [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) $x_{ij}^2$. [Theorem 2](#thm-logistic-lower-bound) chooses a different separation for each [coefficient](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression), so every [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) has its own term in the lower bound.
>
> Section 12.1.2 of that book uses the method for an unknown [Lipschitz](#def-lipschitz-function) curve with [Gaussian](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn) [outcomes](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome). Its Theorem 12.1.4 corresponds to the lower bound in [Theorem 3](#thm-curve-rate). Section 12.2.3 uses Fano’s method for the largest error over the whole curve.
>
> [The simple form of the method](minimax-lower-bounds.llms.md#thm-assouad) has one separation and one [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) for every block. [Theorem 1](#thm-assouad-averages) is also useful when the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) depend on all the [blocks](#def-hypercube-family) together.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 9.5](#ref-duchi2026information)): Assouad’s method, with examples. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Wikipedia contributors. 2026. *Lipschitz Continuity — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Lipschitz_continuity>.

Back to top
