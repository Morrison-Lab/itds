# Feature selection

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 14:39:34 (PST)

A [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) often has more [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) than a [prediction](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) needs. The [mutual information](mutual-information.llms.md#def-mutual-information) between some features and the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is the drop that they allow in the [best expected logarithmic score](proper-scoring-rules.llms.md#thm-forecast-information). So it compares sets of features before anyone chooses a model.

# 1 Adding features one by one

> **NOTE:**
>
> **Theorem 1 (Each feature adds its conditional mutual information)**  
>
> Let $X_1, \ldots, X_m$ and $Y$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization). The [mutual information](mutual-information.llms.md#def-mutual-information) between all the $X_j$ and $Y$ is the sum of what each $X_j$ adds to the ones before it:
>
> $${\mathbb{I}\mathopen{}\left(X_1, \ldots, X_m ; Y\right)\mathclose{}} = \sum_{j=1}^{m} {\mathbb{I}\mathopen{}\left(X_j ; Y \mid X_1, \ldots, X_{j-1}\right)\mathclose{}}. \tag{1}$$
>
> Each term is a [conditional mutual information](chain-rules.llms.md#def-conditional-mutual-information), and the first one is ${\mathbb{I}\mathopen{}\left(X_1 ; Y\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Apply the [chain rule for mutual information](chain-rules.llms.md#thm-mutual-information-chain-rule) with $X_m$ and the list $(X_1, \ldots, X_{m-1})$:
>
> $${\mathbb{I}\mathopen{}\left(X_1, \ldots, X_m ; Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X_1, \ldots, X_{m-1} ; Y\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(X_m ; Y \mid X_1, \ldots, X_{m-1}\right)\mathclose{}}. \tag{2}$$
>
> Then do the same to the first term on the right, until only ${\mathbb{I}\mathopen{}\left(X_1 ; Y\right)\mathclose{}}$ is left.

> **NOTE:**
>
> **Example 1 (Three facts about a passenger, in two orders)** A [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) in R, `Titanic`, describes the $2201$ people on the ship ([Dawson 1995](#ref-dawson1995unusual)). It gives each person’s sex, cabin type (first, second, third, or crew), and age group (child or adult). Choose one of them [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice), and let $Y$ say whether the person survived. The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$ is about $0.908$ [bits](entropy.llms.md#def-bit). The chunk computes the [mutual information](mutual-information.llms.md#def-mutual-information) between $Y$ and any set of the three facts.
>
> Show code
>
> ``` downlit
> titanic <- Titanic
> names(dimnames(titanic)) <- c("Cabin", "Sex", "Age", "Survived")
> entropy_bits <- function(shares) {
>   positive <- shares[shares > 0]
>   -sum(positive * log2(positive))
> }
> feature_information <- function(features) {
>   counts <- apply(titanic, c(features, "Survived"), sum)
>   shares <- counts / sum(counts)
>   outcome_margin <- length(features) + 1
>   outcome_shares <- apply(shares, outcome_margin, sum)
>   feature_shares <- apply(shares, seq_along(features), sum)
>   entropy_bits(outcome_shares) + entropy_bits(feature_shares) -
>     entropy_bits(shares)
> }
> feature_sets <- list("Sex", "Cabin", "Age", c("Sex", "Cabin"))
> feature_sets <- c(feature_sets, list(c("Sex", "Age"), c("Cabin", "Age")))
> feature_sets <- c(feature_sets, list(c("Sex", "Cabin", "Age")))
> information <- vapply(feature_sets, feature_information, numeric(1))
> facts <- vapply(feature_sets, toString, character(1))
> data.frame(facts = facts, bits = information)
> ```
>
> [Figure 1](#fig-titanic-feature-order) adds the facts in two orders. Cabin type adds nearly as much after sex as it tells alone. Both bars have the same length, as [Theorem 1](#thm-information-feature-by-feature) says.
>
> Show code
>
> ``` downlit
> added <- function(order) {
>   prefixes <- lapply(seq_along(order), function(k) order[seq_len(k)])
>   totals <- vapply(prefixes, feature_information, numeric(1))
>   diff(c(0, totals))
> }
> fact_colors <- c(Sex = "#0072B2", Cabin = "#E69F00", Age = "#009E73")
> orders <- list(c("Age", "Cabin", "Sex"), c("Sex", "Cabin", "Age"))
> heights <- vapply(orders, added, numeric(3))
> old_par <- par(mar = c(4, 7, 1, 1), las = 1)
> plot(
>   x = NULL,
>   xlim = c(0, 0.24),
>   ylim = c(0.4, 2.9),
>   axes = FALSE,
>   xlab = "Bits about survival",
>   ylab = ""
> )
> axis(side = 1)
> axis(side = 2, at = 1:2, labels = c("age first", "sex first"), tick = FALSE)
> for (bar in 1:2) {
>   ends <- cumsum(heights[, bar])
>   starts <- ends - heights[, bar]
>   rect(
>     xleft = starts,
>     ybottom = bar - 0.3,
>     xright = ends,
>     ytop = bar + 0.3,
>     col = fact_colors[orders[[bar]]]
>   )
> }
> legend(
>   x = "top",
>   horiz = TRUE,
>   bty = "n",
>   fill = fact_colors,
>   legend = names(fact_colors)
> )
> par(old_par)
> ```
>
> [![Two stacked horizontal bars of equal length, about 0.22 bits. In the top bar sex comes first with 0.142 bits, then cabin adds 0.056 and age 0.022. In the bottom bar age comes first with 0.006 bits, then cabin adds 0.071 and sex 0.143.](feature-selection_files/figure-html/titanic-feature-order-1.svg)](feature-selection_files/figure-html/titanic-feature-order-1.svg "Figure 1: What each fact adds to the ones before it about survival on the Titanic. Cabin type adds 0.056 bits after sex and 0.071 after age.")
>
> Figure 1: What each fact adds to the ones before it about survival on the Titanic. Cabin type adds $0.056$ [bits](entropy.llms.md#def-bit) after sex and $0.071$ after age.

> **NOTE:**
>
> **Example 2 (Two features that say nothing alone and everything together)**  
>
> Two switches work one lamp, and each flip of either switch turns the lamp on or off. Let $X_1$ and $X_2$ be the positions of the switches. They are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), each [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on $\mathopen{}\left\{0, 1\right\}\mathclose{}$. Let the lamp $Y$ be on when exactly one of them is $1$. Given $X_1$, the lamp is still on with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, so ${\mathbb{I}\mathopen{}\left(X_1 ; Y\right)\mathclose{}} = 0$. In the same way, ${\mathbb{I}\mathopen{}\left(X_2 ; Y\right)\mathclose{}} = 0$. Together the switches fix the lamp:
>
> $${\mathbb{I}\mathopen{}\left(X_1, X_2 ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1 \text{ bit}. \tag{3}$$

# 2 Choosing one feature at a time

> **NOTE:**
>
> **Definition 1 (Forward selection by mutual information)**  
>
> **Forward selection** by [mutual information](mutual-information.llms.md#def-mutual-information) chooses [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) for [predicting](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) $Y$ one at a time. Let $S_k$ hold the indices of the first $k$ chosen features, and let $S_0$ be empty. The next feature is the one that adds the most [conditional mutual information](chain-rules.llms.md#def-conditional-mutual-information):
>
> $$j_{k+1} \stackrel{\text{def}}{=}\arg \max_{j \notin S_k} {\mathbb{I}\mathopen{}\left(X_j ; Y \mid X_{S_k}\right)\mathclose{}}. \tag{4}$$
>
> Here $X_{S_k}$ is the list of the features with those indices. The selection stops after a number of features fixed in advance, or when the best feature adds too little.

> **NOTE:**
>
> **Example 3 (The first two facts about a passenger)**  
>
> In [Example 1](#exm-titanic-feature-order), [forward selection](#def-forward-selection) starts with sex, which has $0.142$ [bits](entropy.llms.md#def-bit) about survival. Cabin type has $0.059$, and age has $0.006$. After sex, the two other facts add these amounts:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(\text{cabin} ; Y \mid \text{sex}\right)\mathclose{}} &\approx 0.1985 - 0.1424 = 0.0561, \\
> {\mathbb{I}\mathopen{}\left(\text{age} ; Y \mid \text{sex}\right)\mathclose{}} &\approx 0.1497 - 0.1424 = 0.0073.
> \end{aligned}
> \tag{5}$$
>
> So the second choice is cabin type.

> **NOTE:**
>
> *Remark 1* (Forward selection can miss the best set).
>
> In [Example 2](#exm-two-switches) each switch alone adds $0$ [bits](entropy.llms.md#def-bit), so [forward selection](#def-forward-selection) that stops when nothing helps would choose neither. Trying every set of [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) would find the two switches, but $m$ features have $2^m$ sets. Cover ([1974](#ref-cover1974best)) judges features by the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong [guess](fano-inequality.llms.md#def-guess). In one example the best [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) leaves out the best single feature, although the features are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) given the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Battiti ([1994](#ref-battiti1994using)) proposed a rule that needs only the [mutual information](mutual-information.llms.md#def-mutual-information) between two variables at a time.

# 3 Estimates from data

> **NOTE:**
>
> **Definition 2 (Plug-in estimate of mutual information)** Let $\mathop{\hat{\mathbb{p}}}\nolimits(x, y)$ be the [share](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) of the $n$ [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) in a [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) with $X= x$ and $Y= y$, and let $\mathop{\hat{\mathbb{p}}}\nolimits(x)$ and $\mathop{\hat{\mathbb{p}}}\nolimits(y)$ be the shares with $X= x$ and with $Y= y$. The **plug-in [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate)** of the [mutual information](mutual-information.llms.md#def-mutual-information) between $X$ and $Y$ uses these shares as if they were the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\hat{\mathbb{I}} \stackrel{\text{def}}{=}\sum_{x, y} \mathop{\hat{\mathbb{p}}}\nolimits(x, y) \log_2 \frac{\mathop{\hat{\mathbb{p}}}\nolimits(x, y)}{\mathop{\hat{\mathbb{p}}}\nolimits(x) \, \mathop{\hat{\mathbb{p}}}\nolimits(y)}. \tag{6}$$
>
> The sum runs over the [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) that the data set contains.

> **NOTE:**
>
> **Example 4 (Two people and two drinks)**  
>
> A [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) describes two people. One prefers tea and has a cold, and the other prefers coffee and has none. Each person is a [share](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-proportion) $1/2$ of the data set, and so is each drink and each state of health. The [plug-in estimate](#def-plug-in-information) is
>
> $$\hat{\mathbb{I}} = 2 \cdot \frac{1}{2} \log_2 \frac{1/2}{1/4} = 1 \text{ bit}. \tag{7}$$
>
> Two people are too few to conclude that tea and colds go together.

> **NOTE:**
>
> **Theorem 2 (The plug-in estimate is too high on average for independent variables)** Let $X$ and $Y$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization), neither of them constant. From two or more [IID](https://morrison-lab.github.io/pds/independence.html#def-iid) [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation), the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the [plug-in estimate](#def-plug-in-information) $\hat{\mathbb{I}}$ of their [mutual information](mutual-information.llms.md#def-mutual-information) is positive:
>
> $${\mathbb{E}\mathopen{}\left[\hat{\mathbb{I}}\right]\mathclose{}} > 0 = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{8}$$

> **NOTE:**
>
> *Proof*. The [plug-in estimate](#def-plug-in-information) is the [mutual information](mutual-information.llms.md#def-mutual-information) of the two values in an [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) drawn [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from the [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). So [it is never negative](mutual-information.llms.md#thm-mutual-information-nonnegative), and it is $0$ only when $\mathop{\hat{\mathbb{p}}}\nolimits(x, y) = \mathop{\hat{\mathbb{p}}}\nolimits(x) \, \mathop{\hat{\mathbb{p}}}\nolimits(y)$ for every $x$ and $y$.
>
> Choose [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) $x\ne x'$ of $X$ and $y\ne y'$ of $Y$, all with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). With positive probability, the first observation is $(x, y)$ and all the others are $(x', y')$. Then no observation is $(x, y')$, but $x$ and $y'$ are both in the data set:
>
> $$\mathop{\hat{\mathbb{p}}}\nolimits(x, y') = 0 < \mathop{\hat{\mathbb{p}}}\nolimits(x) \, \mathop{\hat{\mathbb{p}}}\nolimits(y'). \tag{9}$$
>
> So $\hat{\mathbb{I}}$ is never negative and is positive with positive probability, and its [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is positive.

> **NOTE:**
>
> **Example 5 (A useless feature with many values)**  
>
> Give each person on the Titanic a label drawn [at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from $k$ labels. The label says nothing about survival, so the true [mutual information](mutual-information.llms.md#def-mutual-information) is $0$. [Figure 2](#fig-plug-in-too-high) shows the average [plug-in estimate](#def-plug-in-information) over $20$ draws for each $k$.
>
> Show code
>
> ``` downlit
> survival_counts <- apply(Titanic, "Survived", sum)
> survived <- rep(names(survival_counts), times = survival_counts)
> n_people <- length(survived)
> plug_in_information <- function(feature) {
>   joint_shares <- table(feature, survived) / n_people
>   label_shares <- rowSums(joint_shares)
>   outcome_shares <- colSums(joint_shares)
>   ratios <- joint_shares / outer(label_shares, outcome_shares)
>   occurs <- joint_shares > 0
>   sum(joint_shares[occurs] * log2(ratios[occurs]))
> }
> average_estimate <- function(n_labels) {
>   estimates <- replicate(
>     n = 20,
>     expr = {
>       labels <- sample(n_labels, size = n_people, replace = TRUE)
>       plug_in_information(labels)
>     }
>   )
>   mean(estimates)
> }
> label_counts <- c(2, 5, 10, 20, 50, 100, 200, 500, 1000, 2201)
> # feature_information() and entropy_bits() come from the Titanic example
> set.seed(187)
> estimates <- vapply(label_counts, average_estimate, numeric(1))
> sex_information <- feature_information("Sex")
> outcome_entropy <- entropy_bits(survival_counts / n_people)
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = label_counts,
>   y = estimates,
>   type = "o",
>   pch = 19,
>   lwd = 2,
>   log = "x",
>   col = "#D55E00",
>   ylim = c(0, 1),
>   bty = "l",
>   xlab = "Number of possible labels",
>   ylab = "Bits about survival"
> )
> abline(h = outcome_entropy, lty = 3, lwd = 2)
> abline(h = sex_information, lty = 2, lwd = 2, col = "#0072B2")
> text(
>   x = 2,
>   y = c(outcome_entropy, sex_information),
>   labels = c("entropy of survival", "sex"),
>   adj = c(0, -0.5)
> )
> par(old_par)
> ```
>
> [![A rising curve of estimated bits about survival against the number of possible labels, from 2 to 2201 on a logarithmic scale. The estimate is near 0 for 2 labels, passes the 0.142 bits of sex at about 350 labels, and reaches about 0.58 at 2201. A dotted line marks the 0.908 bits of the entropy of survival, which numbering the passengers would reach.](feature-selection_files/figure-html/plug-in-too-high-1.svg)](feature-selection_files/figure-html/plug-in-too-high-1.svg "Figure 2: The average plug-in estimate for labels that say nothing about survival.")
>
> Figure 2: The average [plug-in estimate](#def-plug-in-information) for labels that say nothing about survival.
>
> With enough labels, the useless [feature](https://morrison-lab.github.io/sds/model-validation.html#def-feature) looks better than sex. A passenger number, different for each person, is the extreme case. Only one person has each number, so knowing the number settles who survived, and the [estimate](#def-plug-in-information) is the whole [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of survival, $0.908$ [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Remark 2* (Checks against finding information by chance).
>
> Two checks compare a [feature](https://morrison-lab.github.io/sds/model-validation.html#def-feature) with chance:
>
> - **Shuffle the [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome).** Put the outcomes in a [random](https://morrison-lab.github.io/pds/notation.html#def-random) order many times, and compute the [plug-in estimate](#def-plug-in-information) each time. A feature has shown nothing if its [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is no larger than most of the shuffled estimates.
> - **Use a new [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set).** Fit [forecasts](proper-scoring-rules.llms.md#def-probability-forecast) with and without the feature, and compare their [logarithmic scores](proper-scoring-rules.llms.md#def-logarithmic-score) on [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that the fit did not use. With the true [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), [the expected drop is the mutual information](proper-scoring-rules.llms.md#thm-forecast-information).
>
> The more values the features have together, the fewer observations each combination gets, and the worse the plug-in estimate is. Paninski ([2003](#ref-paninski2003estimation)) studies how large its error can be, and other estimates.

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (The same feature twice)** A [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) records each person’s height in whole centimeters, $X_1$, and that number converted to inches without rounding, $X_2$.
>
> How much does $X_2$ add to $X_1$ about an [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) $Y$?

> **NOTE:**
>
> *Solution 1*. Given $X_1$, the [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of $X_2$ is known. So knowing $X_2$ as well leaves the [conditional entropy](entropy.llms.md#def-conditional-entropy) of $Y$ unchanged, and the [conditional mutual information](chain-rules.llms.md#def-conditional-mutual-information) is
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X_2 ; Y \mid X_1\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\mid X_1\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\mid X_1, X_2\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(Y\mid X_1\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\mid X_1\right)\mathclose{}} \\
> &= 0.
> \end{aligned}
> \tag{10}$$
>
> The second height adds nothing, however much each height says alone.

> **NOTE:**
>
> **Exercise 2 (A lamp with a third feature)** In [Example 2](#exm-two-switches), a third [feature](https://morrison-lab.github.io/sds/model-validation.html#def-feature) $X_3$ is a photograph of the lamp that shows its true state with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$, whatever the switches are.
>
> Which feature does [forward selection](#def-forward-selection) choose first?

> **NOTE:**
>
> *Solution 2*. Each switch alone has $0$ [bits](entropy.llms.md#def-bit) about the lamp. The photograph is the lamp’s state sent through a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel):
>
> $${\mathbb{I}\mathopen{}\left(X_3 ; Y\right)\mathclose{}} = 1 - {h\mathopen{}\left(0.1\right)\mathclose{}} \approx 0.531. \tag{11}$$
>
> Here $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy). So [forward selection](#def-forward-selection) chooses the photograph first. The best [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) is the two switches, with $1$ bit, and the photograph is not in it.

# Further reading

> **NOTE:**
>
> - Murphy ([2022, sec. 6.3](#ref-murphy2022probabilistic)): [mutual information](mutual-information.llms.md#def-mutual-information), and the use of [Fano’s inequality](fano-inequality.llms.md#thm-fano) to justify choosing variables by it. A free copy is on [the author’s book page](https://probml.github.io/pml-book/book1.html).

# References

Battiti, Roberto. 1994. “Using Mutual Information for Selecting Features in Supervised Neural Net Learning.” *IEEE Transactions on Neural Networks* 5 (4): 537–50. <https://doi.org/10.1109/72.298224>.

Cover, Thomas M. 1974. “The Best Two Independent Measurements Are Not the Two Best.” *IEEE Transactions on Systems, Man, and Cybernetics* SMC-4 (1): 116–17. <https://doi.org/10.1109/TSMC.1974.5408535>.

Dawson, Robert J. MacG. 1995. “The ‘Unusual Episode’ Data Revisited.” *Journal of Statistics Education* 3 (3). <https://doi.org/10.1080/10691898.1995.11910499>.

Murphy, Kevin P. 2022. *Probabilistic Machine Learning: An Introduction*. MIT Press. <https://probml.github.io/pml-book/book1.html>.

Paninski, Liam. 2003. “Estimation of Entropy and Mutual Information.” *Neural Computation* 15 (6): 1191–253. <https://doi.org/10.1162/089976603321780272>.

Back to top
