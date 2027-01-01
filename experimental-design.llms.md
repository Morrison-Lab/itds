# Designing informative experiments

Code

Published

Last modified: 2027-01-01 06:56:12 (PST)

An experiment costs time and money, so we want to choose one that will tell us much. We must choose before we see the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). The [mutual information](mutual-information.llms.md#def-mutual-information) between the unknown quantity and the data is the amount that an experiment tells us [on average](https://morrison-lab.github.io/pds/expectation.html#def-expectation). For [linear models](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) with [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) it is half the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant). When we know little before the experiment, the most [informative](https://morrison-lab.github.io/sds/bayesian-inference.html#def-informative-prior) [design](#def-experimental-design) is a [D-optimal design](#def-d-optimal-design).

# 1 The information that an experiment gives

> **NOTE:**
>
> **Definition 1 (Experimental design)**  
>
> Let $T$ be an unknown parameter with a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p(\theta)$. An **experimental design** $d$ is a choice that we make before we see the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $Y$ ([Wiktionary contributors 2026](#ref-wiktionary_experimental_design); [Wikipedia contributors 2026a](#ref-wikipedia_design_of_experiments)). It determines the [conditional probability mass function](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-pmf) $p_d(y \mid\theta)$ of the data for each value $\theta$ of the parameter. It does not change the prior.

> **NOTE:**
>
> **Example 1 (One pool of blood from several people)**  
>
> Each of $20$ people has an infection with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. A laboratory mixes the blood of the first $k$ people into one pool, and looks for the infection in the pool once. The result is positive when at least one of these $k$ people has the infection, and it is negative otherwise.
>
> The unknown parameter $T$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of the people who have the infection. The [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $Y$ is the result for the pool. The [design](#def-experimental-design) is the number $k$, which we can choose from $1$ to $20$.

> **NOTE:**
>
> **Definition 2 (Expected information gain)**  
>
> Let $p_d(\theta\mid y)$ be the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of the parameter after an experiment with the [design](#def-experimental-design) $d$ gives the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $y$. The **expected information gain** of the design is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) from the posterior ([Lindley 1956](#ref-lindley1956measure); [Rainforth et al. 2024, sec. 2.1](#ref-rainforth2024modern)):
>
> $$G(d) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left(p_d(\cdot \mid Y) \,\Vert\, p\right)\mathclose{}}\right]\mathclose{}}.
> \tag{1}$$
>
> The mean is over the data $Y$ that the design can give. When the parameter has a [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf), the same formula holds with the prior and [posterior densities](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior).

> **NOTE:**
>
> **Example 2 (A pool with one person)**  
>
> In [Example 1](#exm-experimental-design), take the [design](#def-experimental-design) with only the first person in the pool. The result says exactly whether this person has the infection, and it says nothing about the others.
>
> - The result is positive with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$. The probability that this person has the infection rises from $0.1$ to $1$, so the [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) from the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) is $\log_2 \frac{1}{0.1} \approx 3.32$ [bits](entropy.llms.md#def-bit).
> - The result is negative with probability $0.9$. The probability that this person does not have the infection rises from $0.9$ to $1$, so the divergence is $\log_2 \frac{1}{0.9} \approx 0.15$ bits.
>
> The [expected information gain](#def-expected-information-gain) is the mean of the two divergences:
>
> $$0.1 \log_2 \frac{1}{0.1} + 0.9 \log_2 \frac{1}{0.9} \approx 0.469 \text{ bits}.
> \tag{2}$$
>
> A positive result tells us much, but it is rare.

> **NOTE:**
>
> **Theorem 1 (The expected information gain is the mutual information between the parameter and the data)**  
>
> Let the parameter $T$ and the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $Y$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy). For each [design](#def-experimental-design) $d$,
>
> $$G(d) = {\mathbb{I}\mathopen{}\left(T ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid T\right)\mathclose{}},
> \tag{3}$$
>
> where the [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) of $T$ and $Y$ is the one that the design gives.

> **NOTE:**
>
> *Proof*. Let $p_d(y)$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [marginal](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal) [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $y$. The [joint probability](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-pmf) of $\theta$ and $y$ is $p_d(y) \, p_d(\theta\mid y)$, so
>
> $$\begin{aligned}
> G(d)
> &= \sum_{y} p_d(y) \sum_{\theta} p_d(\theta\mid y) \log \frac{p_d(\theta\mid y)}{p(\theta)} && \text{(definition)} \\
> &= \sum_{\theta, y} p_d(\theta, y) \log \frac{p_d(\theta\mid y)}{p(\theta)} && \text{(joint probability)} \\
> &= \sum_{\theta, y} p_d(\theta, y) \log \frac{p_d(\theta, y)}{p(\theta) \, p_d(y)} && \text{(multiply and divide by } p_d(y) \text{)} \\
> &= {\mathbb{I}\mathopen{}\left(T ; Y\right)\mathclose{}}. && \text{(mutual information as a divergence)}
> \end{aligned}
> \tag{4}$$
>
> Every sum is over the [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) with positive joint probability. The last step is [a theorem on another page](mutual-information.llms.md#thm-mutual-information-kl). The second formula in [Equation 3](#eq-expected-information-gain-mutual) is [the reduction in the entropy of the data](mutual-information.llms.md#thm-mutual-information-reduction).

> **NOTE:**
>
> **Example 3 (The most informative pool)**  
>
> In [Example 1](#exm-experimental-design), the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of infected people determines the result, so ${\mathbb{H}\mathopen{}\left(Y \mid T\right)\mathclose{}} = 0$. By [Theorem 1](#thm-expected-information-gain), the [expected information gain](#def-expected-information-gain) is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the result. The result is negative with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9^k$, so
>
> $$G(k) = {h\mathopen{}\left(0.9^k\right)\mathclose{}} \text{ bits},
> \tag{5}$$
>
> where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). This function is largest at $1/2$, so the best pool is one that is negative about half of the time, as [Figure 1](#fig-pool-information) shows:
>
> - A pool of $1$ person gives ${h\mathopen{}\left(0.9\right)\mathclose{}} \approx 0.469$ [bits](entropy.llms.md#def-bit).
> - A pool of $7$ people gives ${h\mathopen{}\left(0.478\right)\mathclose{}} \approx 0.999$ bits.
> - A pool of $20$ people gives ${h\mathopen{}\left(0.122\right)\mathclose{}} \approx 0.534$ bits, because it is usually positive.
>
> Show code
>
> ``` downlit
> # expected information gain of one result for a pool of people
> n_pooled <- 1:20
> prob_negative <- 0.9^n_pooled
> gain_bits <- -prob_negative * log2(prob_negative) -
>   (1 - prob_negative) * log2(1 - prob_negative)
> best <- which.max(gain_bits)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = n_pooled,
>   y = gain_bits,
>   pch = 19,
>   col = ifelse(n_pooled == best, "#D55E00", "#0072B2"),
>   ylim = c(0, 1.1),
>   xlab = "Number of people in the pool",
>   ylab = "Expected information gain (bits)"
> )
> text(
>   x = best,
>   y = gain_bits[best],
>   labels = paste(best, "people"),
>   pos = 3,
>   col = "#D55E00"
> )
> par(old_par)
> ```
>
> [![](experimental-design_files/figure-html/pool-information-1.svg)](experimental-design_files/figure-html/pool-information-1.svg "Figure 1: The expected information gain of one result for a pool of people, when each person has the infection with probability 0.1.")
>
> Figure 1: The [expected information gain](#def-expected-information-gain) of one result for a pool of people, when each person has the infection with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.1$.

> **NOTE:**
>
> *Remark 1* (The information gain of a decision tree). The [information gain](mutual-information.llms.md#def-information-gain) of a split in a decision tree is also [a mutual information](mutual-information.llms.md#rem-information-gain). There, the [class](https://morrison-lab.github.io/sds/classification.html#def-class) is the unknown parameter, the branch is the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), and the split is the [design](#def-experimental-design).

> **NOTE:**
>
> *Remark 2* (Expected information is a different quantity from expected information gain). The [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) of a model is its [Fisher information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf). It is a mean [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of the negative [log-likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-loglik). The [expected information gain](#def-expected-information-gain) of a [design](#def-experimental-design) is a mean [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence).

# 2 Measurements with Gaussian noise

> **NOTE:**
>
> **Definition 3 (Linear model with a Gaussian prior)**  
>
> Let $\mathbf{D}$ be a [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) with $n$ [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and $p$ [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column). Suppose that
>
> - the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\varepsilon}}\vphantom{\varepsilon}}$ has the [Gaussian distribution](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn) ${\operatorname{N}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \sigma^2\mathbb{I}\right)\mathclose{}}$ with a known [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2> 0$,
> - the [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ have the [prior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) ${\operatorname{N}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}, \Sigma\right)\mathclose{}}$ with a known [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) $\Sigma$,
> - the noise and the coefficients are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> In a **linear model with a [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior)**, the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}= \mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\varepsilon}}\vphantom{\varepsilon}}.
> \tag{6}$$

> **NOTE:**
>
> **Example 4 (Three ways to weigh two objects)**  
>
> A balance shows the mass in its left pan minus the mass in its right pan, plus [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise). We can use it twice to find the masses of two objects. The [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) in [Definition 3](#def-bayesian-linear-model) are the two masses. Each [row of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) is one weighing. An entry is $1$ for an object in the left pan, $-1$ for an object in the right pan, and $0$ for an object that is not on the balance. We compare three [designs](#def-experimental-design):
>
> $$\mathbf{D}_1 = \begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix},
> \quad
> \mathbf{D}_2 = \begin{bmatrix}1 & 1 \\ 1 & 1\end{bmatrix},
> \quad
> \mathbf{D}_3 = \begin{bmatrix}1 & 1 \\ 1 & -1\end{bmatrix}.
> \tag{7}$$
>
> - In $\mathbf{D}_1$ we weigh each object alone.
> - In $\mathbf{D}_2$ we weigh both objects together two times.
> - In $\mathbf{D}_3$ we first weigh both objects together, and then we weigh one against the other.

> **NOTE:**
>
> **Lemma 1 (The posterior covariance matrix does not depend on the data)**  
>
> In a [linear model with a Gaussian prior](#def-bayesian-linear-model), the [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of the [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ is [Gaussian](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn). For every [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, its [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) is
>
> $$\Sigma_{\mathbf{D}} \stackrel{\text{def}}{=}{\mathopen{}\left({\Sigma^{-1}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}^{-1}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. The [posterior density](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ is the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) times the density of the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$, times a factor that does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. So it is such a factor times ${\operatorname{exp}\mathopen{}\left\{-Q(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) / 2\right\}\mathclose{}}$, where
>
> $$Q(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}}^{\top} {\Sigma^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}} + \frac{1}{\sigma^2} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}- \mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\right\rVert\mathclose{}}^2.
> \tag{9}$$
>
> The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) ${\mathbf{D}}^{\top} \mathbf{D}$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-gram-properties), and ${\Sigma^{-1}}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). At every nonzero [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) of ${\Sigma^{-1}} + {\mathbf{D}}^{\top} \mathbf{D} / \sigma^2$ is therefore a positive number plus a number that is not negative. So this matrix [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and [it has an inverse](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-pd-invertible) $\Sigma_{\mathbf{D}}$. Let
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} = \Sigma_{\mathbf{D}} \mathopen{}\left({\Sigma^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}.
> \tag{10}$$
>
> Now expand $Q$ and write it as a [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) in ${\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}$ plus a constant:
>
> $$\begin{aligned}
> Q(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}})
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} {\Sigma_{\mathbf{D}}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} \mathopen{}\left({\Sigma^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{} + \text{constant} && \text{(expand)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} {\Sigma_{\mathbf{D}}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{\top} {\Sigma_{\mathbf{D}}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} + \text{constant} && \text{(definition of } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \text{)} \\
> &= {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}}^{\top} {\Sigma_{\mathbf{D}}^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}} + \text{constant}. && \text{(complete the square)}
> \end{aligned}
> \tag{11}$$
>
> The constants do not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. So the posterior density is the density of ${\operatorname{N}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}, \Sigma_{\mathbf{D}}\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 5 (The variances after two weighings)**  
>
> In [Example 4](#exm-weighing-designs), let $\sigma^2= 1$ and $\Sigma= \mathbb{I}$ in [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) grams. The [cross products](https://morrison-lab.github.io/sds/model-validation.html#def-cross-product-matrix) of the three [designs](#def-experimental-design) are
>
> $${\mathbf{D}_1}^{\top} \mathbf{D}_1 = \begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix},
> \quad
> {\mathbf{D}_2}^{\top} \mathbf{D}_2 = \begin{bmatrix}2 & 2 \\ 2 & 2\end{bmatrix},
> \quad
> {\mathbf{D}_3}^{\top} \mathbf{D}_3 = \begin{bmatrix}2 & 0 \\ 0 & 2\end{bmatrix}.
> \tag{12}$$
>
> We add $\mathbb{I}$ to each one and [invert](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) the sum. By [Lemma 1](#lem-linear-posterior-covariance), the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) [covariance matrices](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) are
>
> $$\Sigma_{\mathbf{D}_1} = \begin{bmatrix}\frac{1}{2} & 0 \\ 0 & \frac{1}{2}\end{bmatrix},
> \quad
> \Sigma_{\mathbf{D}_2} = \begin{bmatrix}\frac{3}{5} & -\frac{2}{5} \\ -\frac{2}{5} & \frac{3}{5}\end{bmatrix},
> \quad
> \Sigma_{\mathbf{D}_3} = \begin{bmatrix}\frac{1}{3} & 0 \\ 0 & \frac{1}{3}\end{bmatrix}.
> \tag{13}$$
>
> The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of each mass falls from $1$ to $1/2$, to $3/5$, or to $1/3$. The third design is the best one. Each of its weighings involves both objects. The first one tells us about the two masses added together, and the second one tells us about the difference between the masses.

> **NOTE:**
>
> **Theorem 2 (In a linear model with a Gaussian prior, the expected information gain is half the logarithm of a ratio of determinants)**  
>
> In a [linear model with a Gaussian prior](#def-bayesian-linear-model), the [expected information gain](#def-expected-information-gain) of the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\mathbf{D}$ is
>
> $$\begin{aligned}
> G(\mathbf{D})
> &= \frac{1}{2} \log \frac{{\det\mathopen{}\left(\Sigma\right)\mathclose{}}}{{\det\mathopen{}\left(\Sigma_{\mathbf{D}}\right)\mathclose{}}} \\
> &= \frac{1}{2} \log {\det\mathopen{}\left(\mathbb{I}+ \frac{1}{\sigma^2} \Sigma{\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}.
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ be the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) mean in [Equation 10](#eq-linear-posterior-mean), with the [random](https://morrison-lab.github.io/pds/notation.html#def-random) [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ in place of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. The gain is the mean [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [posterior density](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ divided by the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. Both densities are [Gaussian](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn). In [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log),
>
> $$\begin{aligned}
> G(\mathbf{D})
> &= \frac{1}{2} \ln \frac{{\det\mathopen{}\left(\Sigma\right)\mathclose{}}}{{\det\mathopen{}\left(\Sigma_{\mathbf{D}}\right)\mathclose{}}}
> + \frac{1}{2} {\mathbb{E}\mathopen{}\left[{{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}}^{\top} {\Sigma^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}\right]\mathclose{}} \\
> &\quad - \frac{1}{2} {\mathbb{E}\mathopen{}\left[{{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}}^{\top} {\Sigma_{\mathbf{D}}^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}\right)\mathclose{}}\right]\mathclose{}}.
> \end{aligned}
> \tag{15}$$
>
> The first of the two [means](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is $p$. To find it, write the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-quadratic-forms.html#def-quadratic-form) as a [trace](https://morrison-lab.github.io/lads/linear-algebra-trace.html#def-trace), and use [the cyclic property of the trace](https://morrison-lab.github.io/lads/linear-algebra-trace.html#thm-trace-cyclic):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}}^{\top} {\Sigma^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{tr}\mathopen{}\left({\Sigma^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}} {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}}^{\top}\right)\mathclose{}}\right]\mathclose{}} && \text{(cyclic property)} \\
> &= {\operatorname{tr}\mathopen{}\left({\Sigma^{-1}} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}} {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{m}}\vphantom{m}}\right)\mathclose{}}}^{\top}\right]\mathclose{}}\right)\mathclose{}} && \text{(the trace is a sum)} \\
> &= {\operatorname{tr}\mathopen{}\left({\Sigma^{-1}} \Sigma\right)\mathclose{}} && \text{(covariance matrix)} \\
> &= {\operatorname{tr}\mathopen{}\left(\mathbb{I}\right)\mathclose{}} = p. && \text{(add the diagonal)}
> \end{aligned}
> \tag{16}$$
>
> The second mean is also $p$. Given the data, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ has mean $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ and [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) $\Sigma_{\mathbf{D}}$ by [Lemma 1](#lem-linear-posterior-covariance), so the same steps give $p$ for every value of the data. The two means cancel, and the first formula remains.
>
> For the second formula, use [the determinant of a product](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-product):
>
> $$\begin{aligned}
> \frac{{\det\mathopen{}\left(\Sigma\right)\mathclose{}}}{{\det\mathopen{}\left(\Sigma_{\mathbf{D}}\right)\mathclose{}}}
> &= {\det\mathopen{}\left(\Sigma\, {\Sigma_{\mathbf{D}}^{-1}}\right)\mathclose{}} && \text{(determinant of a product)} \\
> &= {\det\mathopen{}\left(\Sigma\mathopen{}\left({\Sigma^{-1}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}\right)\mathclose{}} && \text{(definition of } \Sigma_{\mathbf{D}} \text{)} \\
> &= {\det\mathopen{}\left(\mathbb{I}+ \frac{1}{\sigma^2} \Sigma{\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}. && \text{(multiply)}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 6 (The information from two weighings)**  
>
> In [Example 4](#exm-weighing-designs), let the two masses be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) in the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), each with [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $r \sigma^2$. The prior [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) is therefore $\Sigma= r \sigma^2\mathbb{I}$. The [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) in [Equation 14](#eq-linear-information-gain) becomes ${\det\mathopen{}\left(\mathbb{I}+ r {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$. With the [cross products](https://morrison-lab.github.io/sds/model-validation.html#def-cross-product-matrix) in [Equation 12](#eq-weighing-cross-products), the [gains](#def-expected-information-gain) are
>
> $$\begin{aligned}
> G(\mathbf{D}_1) &= \frac{1}{2} \log_2 {\mathopen{}\left(1 + r\right)\mathclose{}}^{2}, \\
> G(\mathbf{D}_2) &= \frac{1}{2} \log_2 \mathopen{}\left(1 + 4 r\right)\mathclose{}, \\
> G(\mathbf{D}_3) &= \frac{1}{2} \log_2 {\mathopen{}\left(1 + 2 r\right)\mathclose{}}^{2} \text{ bits}.
> \end{aligned}
> \tag{18}$$
>
> The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) ${\mathopen{}\left(1 + 2 r\right)\mathclose{}}^{2} = 1 + 4 r + 4 r^2$ is larger than $1 + 4 r$ and larger than ${\mathopen{}\left(1 + r\right)\mathclose{}}^{2}$, so the third [design](#def-experimental-design) is the best one for every $r > 0$. [Figure 2](#fig-weighing-gains) shows the three gains.
>
> The other two designs change places. The difference ${\mathopen{}\left(1 + r\right)\mathclose{}}^{2} - \mathopen{}\left(1 + 4 r\right)\mathclose{} = r {\mathopen{}\left(r - 2\right)\mathclose{}}$ is negative for $r < 2$ and positive for $r > 2$. When the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) is large, it is better to weigh both objects together two times than to weigh each one alone. When the noise is small, the second weighing of the same sum adds little.
>
> Show code
>
> ``` downlit
> # expected information gain of three ways to weigh two objects
> var_ratio <- 10^seq(-2, 2, length.out = 301)
> designs <- list(
>   "sum and difference" = rbind(c(1, 1), c(1, -1)),
>   "each object alone" = diag(2),
>   "sum, two times" = rbind(c(1, 1), c(1, 1))
> )
> gain_curve <- function(design) {
>   vapply(
>     var_ratio,
>     function(r) log2(det(diag(2) + r * crossprod(design))) / 2,
>     numeric(1)
>   )
> }
> gains <- vapply(designs, gain_curve, numeric(length(var_ratio)))
> line_colors <- c("#D55E00", "#0072B2", "#009E73")
> line_types <- c(1, 2, 3)
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = var_ratio,
>   y = gains,
>   type = "l",
>   log = "x",
>   xaxt = "n",
>   lwd = 2,
>   lty = line_types,
>   col = line_colors,
>   xlab = "Prior variance divided by noise variance",
>   ylab = "Expected information gain (bits)"
> )
> axis(
>   side = 1,
>   at = 10^(-2:2),
>   labels = c("0.01", "0.1", "1", "10", "100")
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = line_types,
>   col = line_colors,
>   legend = names(designs)
> )
> par(old_par)
> ```
>
> [![](experimental-design_files/figure-html/weighing-gains-1.svg)](experimental-design_files/figure-html/weighing-gains-1.svg "Figure 2: The expected information gains of three ways to use a balance two times to find the masses of two objects.")
>
> Figure 2: The [expected information gains](#def-expected-information-gain) of three ways to use a balance two times to find the masses of two objects.

# 3 D-optimal designs

> **NOTE:**
>
> **Definition 4 (D-optimal design)**  
>
> Suppose that we may choose the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) from a given set of [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix). A matrix $\mathbf{D}$ in the set is **D-optimal** if every matrix $\mathbf{D}'$ in the set has
>
> $${\det\mathopen{}\left({\mathbf{D}'}^{\top} \mathbf{D}'\right)\mathclose{}} \le {\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}
> \tag{19}$$
>
> ([Wikipedia contributors 2026b](#ref-wikipedia_optimal_experimental_design)). The letter D stands for [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant).

> **NOTE:**
>
> **Example 7 (Places for four measurements of a straight line)**  
>
> We measure the height of a straight line at four places $x_1, \ldots, x_4$, which we can choose between $-1$ and $1$. The [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) are the [intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept) and the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope). The four [rows of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) are $\mathopen{}\left(1, x_i\right)\mathclose{}$. The [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) that we want to make large is at most $16$:
>
> $$\begin{aligned}
> {\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}
> &= {\det\mathopen{}\left(\begin{bmatrix}4 & \sum_i x_i \\ \sum_i x_i & \sum_i x_i^2\end{bmatrix}\right)\mathclose{}} && \text{(multiply)} \\
> &= 4 \sum_i x_i^2 - {\mathopen{}\left(\sum_i x_i\right)\mathclose{}}^{2} && \text{(determinant)} \\
> &\le 4 \sum_i x_i^2 && \text{(a square is never negative)} \\
> &\le 16. && \text{(each } x_i^2 \text{ is at most 1)}
> \end{aligned}
> \tag{20}$$
>
> Two measurements at $-1$ and two at $1$ give exactly $16$, so this [design](#def-experimental-design) is [D-optimal](#def-d-optimal-design). Four evenly spaced measurements at $-1$, $-1/3$, $1/3$, and $1$ give $4 \cdot 20 / 9 \approx 8.9$. [Figure 3](#fig-d-optimal-line) compares the two designs.
>
> Show code
>
> ``` downlit
> # standard deviation of the fitted line for two designs with four points
> place <- seq(-1, 1, length.out = 201)
> height_sd <- function(measured_at) {
>   design <- cbind(1, measured_at)
>   coef_cov <- solve(crossprod(design))
>   new_rows <- cbind(1, place)
>   sqrt(rowSums((new_rows %*% coef_cov) * new_rows))
> }
> sds <- cbind(
>   height_sd(c(-1, -1, 1, 1)),
>   height_sd(seq(-1, 1, length.out = 4))
> )
> line_colors <- c("#D55E00", "#0072B2")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> matplot(
>   x = place,
>   y = sds,
>   type = "l",
>   lwd = 2,
>   lty = c(1, 2),
>   col = line_colors,
>   ylim = c(0, 0.9),
>   xlab = "Place on the line",
>   ylab = "Standard deviation of the height"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.17),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = line_colors,
>   legend = c("two at each end", "evenly spaced")
> )
> par(old_par)
> ```
>
> [![](experimental-design_files/figure-html/d-optimal-line-1.svg)](experimental-design_files/figure-html/d-optimal-line-1.svg "Figure 3: The standard deviation of the least squares height of a straight line from four measurements, as a multiple of the standard deviation of the noise.")
>
> Figure 3: The [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) of the [least squares](https://morrison-lab.github.io/sds/correlation-regression.html#def-ols) height of a straight line from four measurements, as a multiple of the standard deviation of the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise).

> **NOTE:**
>
> **Proposition 1 (A D-optimal design minimizes the determinant of the covariance matrix of the least squares estimate)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}= \mathbf{D}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\varepsilon}}\vphantom{\varepsilon}}$ with fixed [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$, where the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) has mean $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) $\sigma^2\mathbb{I}$. Among the [design matrices](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\mathbf{D}$ with a positive [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$, a [D-optimal design](#def-d-optimal-design) gives the smallest determinant of the covariance matrix of the [least squares estimate](https://morrison-lab.github.io/sds/correlation-regression.html#def-ols) $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$:
>
> $${\det\mathopen{}\left({\operatorname{Cov}\mathopen{}\left(\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right)\mathclose{}}\right)\mathclose{}} = \frac{\sigma^{2p}}{{\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}}.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. The [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) of $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ is $\sigma^2{\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}^{-1}$. It has $p$ [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), so the factor $\sigma^2$ multiplies the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) by $\sigma^{2p}$. The determinant of an [inverse](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the determinant. The right side of [Equation 21](#eq-least-squares-determinant) is smallest when ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$ is largest.

> **NOTE:**
>
> **Example 8 (The estimated line from two designs)**  
>
> In [Example 7](#exm-d-optimal-line), let the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) have [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2= 1$. The four places of each [design](#def-experimental-design) add up to $0$, so both [covariance matrices](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) are diagonal:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right)\mathclose{}} &= \begin{bmatrix}\frac{1}{4} & 0 \\ 0 & \frac{1}{4}\end{bmatrix} && \text{(two at each end)} \\
> {\operatorname{Cov}\mathopen{}\left(\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right)\mathclose{}} &= \begin{bmatrix}\frac{1}{4} & 0 \\ 0 & \frac{9}{20}\end{bmatrix} && \text{(evenly spaced)}
> \end{aligned}
> \tag{22}$$
>
> Their [determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) are $1/16 \approx 0.06$ and $9/80 \approx 0.11$, which are the [reciprocals](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the values in [Example 7](#exm-d-optimal-line). The first one is smaller, as [Proposition 1](#prp-d-optimal-least-squares) says. The two designs give the same variance for the [intercept](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-intercept). The [D-optimal design](#def-d-optimal-design) gives a smaller variance for the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope).

> **NOTE:**
>
> *Remark 3* (An informative design depends on the model). All these criteria assume that the model is correct ([MacKay 1992](#ref-mackay1992information)). In [Example 7](#exm-d-optimal-line), the [D-optimal design](#def-d-optimal-design) has measurements only at $-1$ and at $1$. If the true relation is a curve, these measurements cannot show it, because some straight line passes through any two heights. Some measurements between the ends would let us check the model.

> **NOTE:**
>
> **Theorem 3 (As the prior becomes wider, the difference between two expected information gains tends to half the logarithm of a ratio of determinants)**  
>
> Let the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) in a [linear model with a Gaussian prior](#def-bayesian-linear-model) be $\tau^2 \mathbf{W}$, where $\mathbf{W}$ is a fixed [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Let $\mathbf{D}_1$ and $\mathbf{D}_2$ be two [design matrices](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) for which ${\det\mathopen{}\left({\mathbf{D}_1}^{\top} \mathbf{D}_1\right)\mathclose{}}$ and ${\det\mathopen{}\left({\mathbf{D}_2}^{\top} \mathbf{D}_2\right)\mathclose{}}$ are positive. As $\tau$ tends to infinity,
>
> $$G(\mathbf{D}_1) - G(\mathbf{D}_2) \to \frac{1}{2} \log \frac{{\det\mathopen{}\left({\mathbf{D}_1}^{\top} \mathbf{D}_1\right)\mathclose{}}}{{\det\mathopen{}\left({\mathbf{D}_2}^{\top} \mathbf{D}_2\right)\mathclose{}}}.
> \tag{23}$$

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-linear-information-gain), the gain of a [design](#def-experimental-design) $\mathbf{D}$ is half the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of
>
> $$\begin{aligned}
> {\det\mathopen{}\left(\mathbb{I}+ \frac{\tau^2}{\sigma^2} \mathbf{W} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}
> &= {\det\mathopen{}\left(\tau^2 \mathbf{W} \mathopen{}\left(\frac{1}{\tau^2} {\mathbf{W}^{-1}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}\right)\mathclose{}} && \text{(factor)} \\
> &= {\det\mathopen{}\left(\tau^2 \mathbf{W}\right)\mathclose{}} {\det\mathopen{}\left(\frac{1}{\tau^2} {\mathbf{W}^{-1}} + \frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}. && \text{(product)}
> \end{aligned}
> \tag{24}$$
>
> The first factor is the same for both designs, so it cancels in the difference of the [gains](#def-expected-information-gain). A [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) is a sum of products of the entries of the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), so it changes [continuously](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) with the entries. As $\tau$ tends to infinity, the second factor therefore tends to
>
> $${\det\mathopen{}\left(\frac{1}{\sigma^2} {\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} = \frac{1}{\sigma^{2p}} {\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}},
> \tag{25}$$
>
> which is positive for both designs. The factor $1 / \sigma^{2p}$ is also the same for both designs, and the logarithm is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so the difference tends to the right side of [Equation 23](#eq-wide-prior-gain-difference).

> **NOTE:**
>
> **Example 9 (The gains approach the comparison of determinants)**  
>
> For the balance in [Example 4](#exm-weighing-designs), the values of ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$ are $1$, $0$, and $4$, so the third [design](#def-experimental-design) is [D-optimal](#def-d-optimal-design) among the three. By [Theorem 3](#thm-wide-prior-gain-difference), its advantage over the first design tends to $\frac{1}{2} \log_2 4 = 1$ [bit](entropy.llms.md#def-bit). [Equation 18](#eq-weighing-gains) gives the difference for every $r$:
>
> $$G(\mathbf{D}_3) - G(\mathbf{D}_1) = \log_2 \frac{1 + 2 r}{1 + r} \text{ bits}.
> \tag{26}$$
>
> The difference is $0.585$ bits at $r = 1$, and $0.993$ bits at $r = 100$. [Figure 4](#fig-wide-prior-gain-difference) shows it for [priors](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) of different widths.
>
> For the straight line in [Example 7](#exm-d-optimal-line), the advantage of the ends over even spacing tends to $\frac{1}{2} \log_2 \frac{16}{80 / 9} \approx 0.424$ bits.
>
> Show code
>
> ``` downlit
> # gain of the D-optimal weighings minus gain of weighing each object alone
> var_ratio <- 10^seq(-2, 3, length.out = 301)
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> plot(
>   x = var_ratio,
>   y = log2((1 + 2 * var_ratio) / (1 + var_ratio)),
>   type = "l",
>   log = "x",
>   xaxt = "n",
>   lwd = 2,
>   col = "#0072B2",
>   ylim = c(0, 1.1),
>   xlab = "Prior variance divided by noise variance",
>   ylab = "Difference in gain (bits)"
> )
> axis(
>   side = 1,
>   at = 10^(-2:3),
>   labels = c("0.01", "0.1", "1", "10", "100", "1000")
> )
> abline(h = 1, lty = 3, lwd = 2, col = "gray40")
> par(old_par)
> ```
>
> [![](experimental-design_files/figure-html/wide-prior-gain-difference-1.svg)](experimental-design_files/figure-html/wide-prior-gain-difference-1.svg "Figure 4: The expected information gain of the D-optimal design for two weighings minus the gain of weighing each object alone. The dotted line is the value that this difference approaches as the prior becomes wider, which is 1 bit. The two masses are independent in the prior, with the same variance.")
>
> Figure 4: The [expected information gain](#def-expected-information-gain) of the [D-optimal design](#def-d-optimal-design) for two weighings minus the gain of weighing each object alone. The dotted line is the value that this difference approaches as the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) becomes wider, which is $1$ [bit](entropy.llms.md#def-bit). The two masses are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) in the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), with the same [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance).

> **NOTE:**
>
> **Corollary 1 (With a wide enough prior, every most informative design is D-optimal)**  
>
> Let the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) be as in [Theorem 3](#thm-wide-prior-gain-difference). Suppose that we choose the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) from a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), and that at least one of them has ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} > 0$. Then for every large enough $\tau$, each [design](#def-experimental-design) in the set with the largest [expected information gain](#def-expected-information-gain) is [D-optimal](#def-d-optimal-design):
>
> $$G(\mathbf{D}) = \max_{\mathbf{D}'} G(\mathbf{D}')
> \implies
> {\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} = \max_{\mathbf{D}'} {\det\mathopen{}\left({\mathbf{D}'}^{\top} \mathbf{D}'\right)\mathclose{}},
> \tag{27}$$
>
> where each [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) is over the designs $\mathbf{D}'$ in the set.

> **NOTE:**
>
> *Proof*. Let $\mathbf{D}_1$ be a [D-optimal design](#def-d-optimal-design) in the set, and let $\mathbf{D}_2$ be a [design](#def-experimental-design) in the set that is not [D-optimal](#def-d-optimal-design). Then ${\det\mathopen{}\left({\mathbf{D}_1}^{\top} \mathbf{D}_1\right)\mathclose{}}$ is positive and larger than ${\det\mathopen{}\left({\mathbf{D}_2}^{\top} \mathbf{D}_2\right)\mathclose{}}$.
>
> If ${\det\mathopen{}\left({\mathbf{D}_2}^{\top} \mathbf{D}_2\right)\mathclose{}}$ is positive, the right side of [Equation 23](#eq-wide-prior-gain-difference) is positive. If it is zero, the second factor in [Equation 24](#eq-wide-prior-factor) tends to zero for $\mathbf{D}_2$ and to a positive number for $\mathbf{D}_1$, so $G(\mathbf{D}_1) - G(\mathbf{D}_2)$ tends to infinity. Either way, $G(\mathbf{D}_1) > G(\mathbf{D}_2)$ for every large enough $\tau$.
>
> The set has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) designs that are not D-optimal, so one value of $\tau$ is large enough for each of them. From that value on, none of them has the largest gain.

> **NOTE:**
>
> **Example 10 (A design for what we do not know yet)**  
>
> A scale can weigh only one object at a time. We can use it twice, and its [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) has [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2= 1$ in [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) grams. We already know the mass of object A well, with [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) variance $0.2$. We know the mass of object B badly, with prior variance $4$. The two masses are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) in the prior.
>
> By [Theorem 2](#thm-linear-information-gain), the [expected information gains](#def-expected-information-gain) are
>
> - $\frac{1}{2} \log_2 \mathopen{}\left(\mathopen{}\left(1 + 0.2\right)\mathclose{} \mathopen{}\left(1 + 4\right)\mathclose{}\right)\mathclose{} \approx 1.29$ [bits](entropy.llms.md#def-bit) for one weighing of each object,
> - $\frac{1}{2} \log_2 \mathopen{}\left(1 + 2 \cdot 0.2\right)\mathclose{} \approx 0.24$ bits for two weighings of A,
> - $\frac{1}{2} \log_2 \mathopen{}\left(1 + 2 \cdot 4\right)\mathclose{} \approx 1.58$ bits for two weighings of B.
>
> So we should weigh B twice. The [D-optimal design](#def-d-optimal-design) weighs each object once, because ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$ is $1$ for that [design](#def-experimental-design) and $0$ for the other two. The [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}}$ does not contain the prior, so it does not show that we already know the mass of A.

# 4 One measurement at a time

> **NOTE:**
>
> **Theorem 4 (The next measurement gives more information when its result is more uncertain)**  
>
> Let $\Sigma$ be the [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) of the [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ in a [linear model with a Gaussian prior](#def-bayesian-linear-model). Let the [design](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) be a single [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}$, for a nonzero [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Its [expected information gain](#def-expected-information-gain) is
>
> $$G({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}) = \frac{1}{2} \log \mathopen{}\left(1 + \frac{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}{\sigma^2}\right)\mathclose{}.
> \tag{28}$$
>
> The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the result of this measurement is ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \sigma^2$. Among several possible measurements, the one whose result has the largest variance has the largest gain.

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-linear-information-gain), we need the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{A} = \mathbb{I}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}$, where $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= \Sigma\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}/ \sigma^2$. Let $p$ be the number of [coefficients](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression). The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{A}$ has these [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector):
>
> - Every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ with ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}} = 0$ has $\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$, so its [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is $1$. There are $p - 1$ [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) vectors of this kind.
> - The vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ has $\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right)\mathclose{} = \mathopen{}\left(1 + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$, so its eigenvalue is $1 + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$.
>
> The matrix $\Sigma$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), so ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} / \sigma^2$ is positive. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$ is not a combination of the first $p - 1$ vectors, and we have $p$ linearly independent eigenvectors. Therefore $\mathbf{A} = \mathbf{V} \mathbf{L} {\mathbf{V}^{-1}}$, where the [columns of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $\mathbf{V}$ are the eigenvectors and the diagonal matrix $\mathbf{L}$ has their eigenvalues. By [the determinant of a product](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-product), the factors ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}$ and ${\det\mathopen{}\left({\mathbf{V}^{-1}}\right)\mathclose{}}$ cancel. So ${\det\mathopen{}\left(\mathbf{A}\right)\mathclose{}}$ is the product of the eigenvalues, which is $1 + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} / \sigma^2$.
>
> The result of the measurement is ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ plus [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise), so its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) is ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + \sigma^2$. The gain is half the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of this variance divided by $\sigma^2$, and it increases with the variance.

> **NOTE:**
>
> **Example 11 (The best second weighing)**  
>
> We use the balance in [Example 4](#exm-weighing-designs) again. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) is $\sigma^2= 1$. The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) is $\Sigma= \mathbb{I}$. First we weigh both objects together, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$ and ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} = 2$. By [Theorem 4](#thm-next-measurement), the first weighing gives $\frac{1}{2} \log_2 3 \approx 0.79$ [bits](entropy.llms.md#def-bit). By [Lemma 1](#lem-linear-posterior-covariance), the covariance matrix after this weighing is
>
> $$\begin{aligned}
> \Sigma_{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}}
> &= {\mathopen{}\left(\mathbb{I}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}\right)\mathclose{}}^{-1} && \text{(posterior covariance)} \\
> &= {\mathopen{}\left(\begin{bmatrix}2 & 1 \\ 1 & 2\end{bmatrix}\right)\mathclose{}}^{-1} && \text{(add)} \\
> &= \frac{1}{3} \begin{bmatrix}2 & -1 \\ -1 & 2\end{bmatrix}. && \text{(invert)}
> \end{aligned}
> \tag{29}$$
>
> The [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) after the first weighing is the [prior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) for the second one. It is [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) by the same [lemma](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma), so we can use [Theorem 4](#thm-next-measurement) again with this covariance matrix. We compare three choices for the second weighing:
>
> - Weigh the first object alone: the variance without noise is $2/3$, so the gain is $\frac{1}{2} \log_2 \frac{5}{3} \approx 0.37$ bits.
> - Weigh both objects together again: this variance is also $2/3$, so the gain is the same.
> - Weigh one object against the other: this variance is $2$, so the gain is $\frac{1}{2} \log_2 3 \approx 0.79$ bits.
>
> The last choice is the best one. The two weighings together give $\log_2 3 \approx 1.58$ bits, which is the gain of the third [design](#def-experimental-design) in [Equation 18](#eq-weighing-gains) when the prior variance and the noise variance are equal.

> **NOTE:**
>
> **Proposition 2 (In a linear model with a Gaussian prior, earlier results do not change the information gain of the next measurement)**  
>
> In a [linear model with a Gaussian prior](#def-bayesian-linear-model), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be the results of earlier measurements with the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) $\mathbf{D}$. Let $G({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [expected information gain](#def-expected-information-gain) of a next measurement with the nonzero [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top}$ after these results. This gain does not depend on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$:
>
> $$G({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}) = \frac{1}{2} \log \mathopen{}\left(1 + \frac{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \Sigma_{\mathbf{D}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}{\sigma^2}\right)\mathclose{}.
> \tag{30}$$

> **NOTE:**
>
> *Proof*. The [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) after the earlier measurements is the [prior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) for the next one, because the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) of the next one is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the earlier [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). By [Lemma 1](#lem-linear-posterior-covariance), this [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) is [Gaussian](https://morrison-lab.github.io/pds/multivariate-gaussian.html#def-mvn), and its [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) is $\Sigma_{\mathbf{D}}$ for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. Now use [Theorem 4](#thm-next-measurement) with $\Sigma_{\mathbf{D}}$ in place of $\Sigma$.

> **NOTE:**
>
> **Example 12 (Two possible results of the first weighing)**  
>
> We weigh two objects twice on a balance, as in [Example 11](#exm-next-measurement). Let both masses have [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) mean $10$ grams. The first weighing has both objects together in the left pan, and its result is $y$. By [Equation 10](#eq-linear-posterior-mean), the [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) mean of each mass is $\frac{10 + y}{3}$ grams:
>
> - For $y= 23$ grams, each mass has posterior mean $11$ grams.
> - For $y= 17$ grams, each mass has posterior mean $9$ grams.
>
> The [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) in [Equation 29](#eq-covariance-after-sum) is the same for both results. So for both results, the best second weighing is one object against the other, and it gives $0.79$ [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Remark 4* (Earlier results can change the best next measurement in other models). By [Proposition 2](#prp-next-measurement), we can choose all the measurements at the start in a [linear model with a Gaussian prior](#def-bayesian-linear-model). In other models the result can matter. If the first pool in [Example 1](#exm-experimental-design) is positive, it can help to look at some of the same people again in a smaller pool. If the first pool is negative, none of these people has the infection, so a second look at them tells us nothing.

# 5 Sources and exercises

> **NOTE:**
>
> *Remark 5* (Sources). Lindley proposed to compare experiments by the mean decrease in the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the parameter ([Lindley 1956](#ref-lindley1956measure)). The mean decrease is [the mutual information](mutual-information.llms.md#thm-mutual-information-reduction) of the parameter and the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), so it equals the [expected information gain](#def-expected-information-gain) by [Theorem 1](#thm-expected-information-gain). Chaloner and Verdinelli review the use of [prior distributions](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) in the choice of a [design](#def-experimental-design) ([Chaloner and Verdinelli 1995](#ref-chaloner1995bayesian)). Hotelling studied how to combine objects in weighings ([Hotelling 1944](#ref-hotelling1944some)). MacKay applies criteria of this kind to the choice of the next measurement ([MacKay 1992](#ref-mackay1992information)).

> **NOTE:**
>
> **Exercise 1 (A more common infection)**  
>
> In [Example 1](#exm-experimental-design), suppose that each person has the infection with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$ instead of $0.1$.
>
> Which number $k$ of people in the pool has the largest [expected information gain](#def-expected-information-gain)?

> **NOTE:**
>
> *Solution 1*.
>
> A pool of $k$ people gives a negative result with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8^k$. As in [Example 3](#exm-expected-information-gain), the [gain](#def-expected-information-gain) is ${h\mathopen{}\left(0.8^k\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit), where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). This function increases up to $1/2$ and decreases after it, so the best $k$ is one of the two values with $0.8^k$ next to $1/2$ on either side:
>
> - For $k = 3$ the probability is $0.512$, and the gain is ${h\mathopen{}\left(0.512\right)\mathclose{}} \approx 0.9996$ bits.
> - For $k = 4$ the probability is $0.4096$, and the gain is ${h\mathopen{}\left(0.4096\right)\mathclose{}} \approx 0.976$ bits.
>
> So the best pool has $3$ people.

> **NOTE:**
>
> **Exercise 2 (Three measurements of a parabola)**  
>
> We measure the height of a [parabola](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-quadratic-polynomial) at three places: $-1$, $a$, and $1$. The [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) for a place $x$ is $\mathopen{}\left(1, x, x^2\right)\mathclose{}$, so the [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) is
>
> $$\mathbf{D}= \begin{bmatrix}1 & -1 & 1 \\ 1 & a & a^2 \\ 1 & 1 & 1\end{bmatrix}.
> \tag{31}$$
>
> We may choose any $a$ from $-1$ to $1$.
>
> Which $a$ gives a [D-optimal design](#def-d-optimal-design)?

> **NOTE:**
>
> *Solution 2*.
>
> The [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{D}$ is [square](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-square-matrix), and a matrix and its [transpose](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-transpose) have the same [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant), so [the determinant of a product](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-product) gives ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} = {\det\mathopen{}\left(\mathbf{D}\right)\mathclose{}}^2$. Expand ${\det\mathopen{}\left(\mathbf{D}\right)\mathclose{}}$ along the first [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row):
>
> $$\begin{aligned}
> {\det\mathopen{}\left(\mathbf{D}\right)\mathclose{}}
> &= {\mathopen{}\left(a - a^2\right)\mathclose{}} + {\mathopen{}\left(1 - a^2\right)\mathclose{}} + {\mathopen{}\left(1 - a\right)\mathclose{}} && \text{(expand)} \\
> &= 2 {\mathopen{}\left(1 - a^2\right)\mathclose{}}. && \text{(add)}
> \end{aligned}
> \tag{32}$$
>
> So ${\det\mathopen{}\left({\mathbf{D}}^{\top} \mathbf{D}\right)\mathclose{}} = 4 {\mathopen{}\left(1 - a^2\right)\mathclose{}}^{2}$. For $a$ from $-1$ to $1$, this determinant is largest at $a = 0$, where its value is $4$. So the [D-optimal design](#def-d-optimal-design) has measurements at the two ends and in the middle.

> **NOTE:**
>
> **Exercise 3 (The information from repeated weighings)**  
>
> We weigh one object $n$ times on the same scale. The weighings follow a [linear model with a Gaussian prior](#def-bayesian-linear-model). The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of its mass is $r$ times the variance of the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise).
>
> Find the [expected information gain](#def-expected-information-gain) in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Solution 3*.
>
> The [design matrix](https://morrison-lab.github.io/sds/correlation-regression.html#def-design-matrix) is one [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $n$ ones, so ${\mathbf{D}}^{\top} \mathbf{D} = n$. The [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [covariance matrix](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov-vec-x) has one entry, $r \sigma^2$. By [Theorem 2](#thm-linear-information-gain), the [gain](#def-expected-information-gain) is
>
> $$\frac{1}{2} \log_2 \mathopen{}\left(1 + nr\right)\mathclose{} \text{ bits}.
> \tag{33}$$

> **NOTE:**
>
> **Exercise 4 (The number of weighings for one more bit)** In [Exercise 3](#exr-repeated-weighing), let the [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior) [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) be equal to the variance of the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise).
>
> How many weighings give an [expected information gain](#def-expected-information-gain) of $1$, $2$, and $3$ [bits](entropy.llms.md#def-bit)?

> **NOTE:**
>
> *Solution 4*.
>
> By [Equation 33](#eq-sol-repeated-weighing) with $r = 1$, the [gain](#def-expected-information-gain) is $b$ [bits](entropy.llms.md#def-bit) when $1 + n= 4^b$, so we need $n= 4^b - 1$ weighings. We need $3$ weighings for $1$ bit, $15$ for $2$ bits, and $63$ for $3$ bits. Each further bit multiplies $1 + n$ by $4$.

# Further reading

> **NOTE:**
>
> - Rainforth et al. ([2024, sec. 2](#ref-rainforth2024modern)): the [expected information gain](experimental-design.llms.md#def-expected-information-gain) of a [design](experimental-design.llms.md#def-experimental-design), and designs that adapt after each measurement. A free copy is on [arXiv](https://arxiv.org/abs/2302.14545).
> - Huan et al. ([2024](#ref-huan2024optimal)): a long survey of criteria for a [design](experimental-design.llms.md#def-experimental-design), and of ways to compute and optimize them. A free copy is on [arXiv](https://arxiv.org/abs/2407.16212).

# References

Chaloner, Kathryn, and Isabella Verdinelli. 1995. “Bayesian Experimental Design: A Review.” *Statistical Science* 10 (3): 273–304. <https://doi.org/10.1214/ss/1177009939>.

Hotelling, Harold. 1944. “Some Improvements in Weighing and Other Experimental Techniques.” *The Annals of Mathematical Statistics* 15 (3): 297–306. <https://doi.org/10.1214/aoms/1177731236>.

Huan, Xun, Jayanth Jagalur, and Youssef Marzouk. 2024. “Optimal Experimental Design: Formulations and Computations.” *Acta Numerica* 33: 715–840. <https://doi.org/10.1017/S0962492924000023>.

Lindley, Dennis V. 1956. “On a Measure of the Information Provided by an Experiment.” *The Annals of Mathematical Statistics* 27 (4): 986–1005. <https://doi.org/10.1214/aoms/1177728069>.

MacKay, David J. C. 1992. “Information-Based Objective Functions for Active Data Selection.” *Neural Computation* 4 (4): 590–604. <https://doi.org/10.1162/neco.1992.4.4.590>.

Rainforth, Tom, Adam Foster, Desi R. Ivanova, and Freddie Bickford Smith. 2024. “Modern Bayesian Experimental Design.” *Statistical Science* 39 (1): 100–114. <https://doi.org/10.1214/23-STS915>.

Wikipedia contributors. 2026a. *Design of Experiments — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Design_of_experiments>.

Wikipedia contributors. 2026b. *Optimal Experimental Design — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Optimal_experimental_design>.

Wiktionary contributors. 2026. *Experimental Design — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/experimental_design>.

Back to top
