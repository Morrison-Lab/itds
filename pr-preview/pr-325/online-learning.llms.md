# Online learning with the logarithmic loss

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 23:50:38 (PST)

A forecaster sees [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) one at a time, and gives a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) before each one. Most of this page assumes nothing about how the outcomes arise. It only compares the forecaster with a set of [experts](#def-expert), and asks how much worse than the best expert it can do. For the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score), a [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the experts does almost as well as the best of them, on every [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence). Only the [redundancy](#def-redundancy) lets one of the experts make the outcomes. All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), except where another base is given.

# 1 Forecasts one at a time

> **NOTE:**
>
> **Definition 1 (Sequential forecaster)**  
>
> Let $y_1, \ldots, y_{n}$ be a [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) from a [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set). The outcomes before round $t$ are ${y_{<t}}$. A **sequential forecaster** $q$ is a rule that turns every possible past into a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) of the next outcome. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that it gives to the value $y$ in round $t$ is ${q\mathopen{}\left(y\mid{y_{<t}}\right)\mathclose{}}$, and these probabilities add to $1$:
>
> $$\sum_{y} {q\mathopen{}\left(y\mid{y_{<t}}\right)\mathclose{}} = 1.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (A forecaster that expects a change)**  
>
> Let each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) be $0$ or $1$. One [sequential forecaster](#def-sequential-forecaster) gives each value the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\frac{1}{2}$ in the first round. In every later round, it gives $\frac{2}{3}$ to the value that differs from the last outcome, and $\frac{1}{3}$ to the other value.
>
> For the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$, its probabilities of the four outcomes are $\frac{1}{2}$, $\frac{1}{3}$, $\frac{2}{3}$, and $\frac{2}{3}$.

> **NOTE:**
>
> **Definition 2 (Add-one rule)**  
>
> Let each [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) be $0$ or $1$. The **add-one rule** is the [sequential forecaster](#def-sequential-forecaster) that adds one to the count of each value. After $k$ ones in the $t- 1$ earlier rounds, its [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a one is
>
> $${q\mathopen{}\left(1 \mid{y_{<t}}\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{k + 1}{t+ 1}.
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Two ones, and then a zero)**  
>
> For the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$, the [add-one rule](#def-add-one-rule) gives a one the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\frac{1}{2}$, $\frac{2}{3}$, $\frac{3}{4}$, and $\frac{3}{5}$ in the four rounds. The third [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is a zero, so the rule gave it the probability $\frac{1}{4}$.

> **NOTE:**
>
> **Definition 3 (Probability that a sequential forecaster gives to a sequence)**  
>
> Let $q$ be a [sequential forecaster](#def-sequential-forecaster), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be a [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). Multiply the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $q$ gives to the outcomes of the $n$ rounds. The product is the **probability that** $q$ gives to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$:
>
> $${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \stackrel{\text{def}}{=}\prod_{t=1}^{n} {q\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}.
> \tag{3}$$
>
> The probability that $q$ gives to a past ${y_{<t}}$ is the same product over the rounds before $t$.

> **NOTE:**
>
> **Example 3 (The probability of four outcomes)**  
>
> By [Example 2](#exm-add-one-rule), the [probability that the add-one rule gives](#def-forecaster-probability) to $1, 1, 0, 1$ is
>
> $$\frac{1}{2} \cdot \frac{2}{3} \cdot \frac{1}{4} \cdot \frac{3}{5} = \frac{1}{20}.
> \tag{4}$$

> **NOTE:**
>
> **Lemma 1 (Every mass function on sequences is given by a sequential forecaster)** The [probabilities that a sequential forecaster gives](#def-forecaster-probability) to all [finite sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of length $n$ add to $1$:
>
> $$\sum_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = 1.
> \tag{5}$$
>
> In the other direction, let $q$ be a [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on these [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence). Then the [sequential forecaster](#def-sequential-forecaster) that uses its [conditional probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) gives every sequence the probability ${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Add the products in [Equation 3](#eq-forecaster-probability) over the last [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) first. By [Equation 1](#eq-sequential-forecaster), the last factor adds to $1$, so the sum is the same sum for [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of length $n- 1$. Repeat this step until no factors are left.
>
> In the other direction, the [chain rule](https://morrison-lab.github.io/pds/probability-basics.html#thm-chain-rule-events) writes the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a sequence as the product of the [conditional probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) of its outcomes given the earlier ones. After a past with the probability $0$, the forecaster may use any [forecast](proper-scoring-rules.llms.md#def-probability-forecast), because the product is $0$ either way.

> **NOTE:**
>
> **Example 4 (An unknown coin)**  
>
> Choose one of two coins, each with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\frac{1}{2}$. One gives a one with probability $0.2$, and the other with probability $0.8$. Toss the chosen coin twice. The first toss is a one with probability $\mathopen{}\left(0.2 + 0.8\right)\mathclose{} / 2 = 0.5$. Both tosses are ones with probability $\mathopen{}\left(0.04 + 0.64\right)\mathclose{} / 2 = 0.34$. After a one, the [sequential forecaster](#def-sequential-forecaster) of [Lemma 1](#lem-sequence-distribution) therefore gives another one the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob)
>
> $$\frac{0.34}{0.5} = 0.68.
> \tag{6}$$

> **NOTE:**
>
> **Definition 4 (Total logarithmic score)**  
>
> Let $q$ be a [sequential forecaster](#def-sequential-forecaster). Its **total logarithmic score** on a [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) is the sum of its [logarithmic scores](proper-scoring-rules.llms.md#def-logarithmic-score) over the rounds:
>
> $$\sum_{t=1}^{n} {L\mathopen{}\left(q, y_{t}\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{t=1}^{n} -{\ln\mathopen{}\left({q\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}\right)\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> **Example 5 (The total score of the add-one rule)**  
>
> By [Example 2](#exm-add-one-rule), the [add-one rule](#def-add-one-rule) has this [total logarithmic score](#def-total-logarithmic-score) on the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$:
>
> $${\ln\mathopen{}\left(2\right)\mathclose{}} + {\ln\mathopen{}\left(\frac{3}{2}\right)\mathclose{}} + {\ln\mathopen{}\left(4\right)\mathclose{}} + {\ln\mathopen{}\left(\frac{5}{3}\right)\mathclose{}} = {\ln\mathopen{}\left(20\right)\mathclose{}}.
> \tag{8}$$
>
> It is about $3.00$ [nats](entropy.llms.md#def-nat).

> **NOTE:**
>
> **Theorem 1 (The total logarithmic score is the surprisal of the whole sequence)** Let $q$ be a [sequential forecaster](#def-sequential-forecaster). Its [total logarithmic score](#def-total-logarithmic-score) is minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of [the probability that it gives to the whole sequence](#def-forecaster-probability):
>
> $$\sum_{t=1}^{n} -{\ln\mathopen{}\left({q\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}\right)\mathclose{}} = -{\ln\mathopen{}\left({q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}}.
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Take minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of [Equation 3](#eq-forecaster-probability). The logarithm of a product is the sum of the logarithms.

> **NOTE:**
>
> **Example 6 (A code from a sequential forecaster)**  
>
> By [Example 3](#exm-forecaster-probability), the [add-one rule](#def-add-one-rule) gives the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$ the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 / 20$. A [code](source-coding.llms.md#def-code) built from this forecaster would use about $\log_2 20 \approx 4.32$ [bits](entropy.llms.md#def-bit) for the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence). By [Theorem 1](#thm-total-logarithmic-score), this length is the [total logarithmic score](#def-total-logarithmic-score) in bits.

# 2 Mixtures of experts

> **NOTE:**
>
> **Definition 5 (Expert)**  
>
> Choose a set of [sequential forecasters](#def-sequential-forecaster) to compare with, and give each one an index $j$. Each forecaster in this set is an **expert**. The [probability that expert](#def-forecaster-probability) $j$ gives to the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ is
>
> $${{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = \prod_{t=1}^{n} {{p_{j}}\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}.
> \tag{10}$$

> **NOTE:**
>
> **Example 7 (Three coins as experts)**  
>
> Let the [experts](#def-expert) be three coins, which give a one the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$, $0.5$, and $0.8$ in every round. They ignore the past. The third coin gives the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$ the probability $0.8^3 \cdot 0.2 = 0.1024$. The first gives it $0.0064$, and the second gives it $0.0625$.

> **NOTE:**
>
> **Definition 6 (Regret)**  
>
> Let the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ have a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under at least one [expert](#def-expert). The **regret** of a [sequential forecaster](#def-sequential-forecaster) $q$ on this [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is its [total logarithmic score](#def-total-logarithmic-score) minus the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the experts’ [total logarithmic scores](#def-total-logarithmic-score):
>
> $${\operatorname{Reg}\mathopen{}\left(q, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \stackrel{\text{def}}{=}-{\ln\mathopen{}\left({q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}} - \inf_{j} \mathopen{}\left\{-{\ln\mathopen{}\left({{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}}\right\}\mathclose{}.
> \tag{11}$$
>
> An expert that gives the sequence the probability $0$ has an infinite score and does not change the infimum.

> **NOTE:**
>
> **Example 8 (Regret against three coins)**  
>
> Of the three [experts](#def-expert) in [Example 7](#exm-expert), the third has the best [total score](#def-total-logarithmic-score) on $1, 1, 0, 1$. The [regret](#def-regret) of the [add-one rule](#def-add-one-rule) is
>
> $${\ln\mathopen{}\left(20\right)\mathclose{}} - {\ln\mathopen{}\left(\frac{1}{0.1024}\right)\mathclose{}} \approx 3.00 - 2.28 = 0.72.
> \tag{12}$$

> **NOTE:**
>
> **Definition 7 (Mixture forecaster)**  
>
> Give the [experts](#def-expert) positive [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) ${{w_{1}}\mathopen{}\left(1\right)\mathclose{}}, {{w_{1}}\mathopen{}\left(2\right)\mathclose{}}, \ldots$ with the sum $1$. There may be $N$ experts, or one for every [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer). The **mixture forecaster** is the [sequential forecaster](#def-sequential-forecaster) that gives each [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the experts give it:
>
> $${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \stackrel{\text{def}}{=}\sum_{j} {{w_{1}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}.
> \tag{13}$$

> **NOTE:**
>
> **Example 9 (A mixture of three coins)**  
>
> The [averages](https://morrison-lab.github.io/pds/expectation.html#def-expectation) in [Equation 13](#eq-mixture-forecaster) add to $1$ over the [finite sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), so [Lemma 1](#lem-sequence-distribution) gives a forecaster with these [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
>
> Give the three coins of [Example 7](#exm-expert) the equal [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) $\frac{1}{3}$. The [mixture forecaster](#def-mixture-forecaster) gives the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 0, 1$ the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)
>
> $$\frac{0.0064 + 0.0625 + 0.1024}{3} = 0.0571.
> \tag{14}$$
>
> Its [total logarithmic score](#def-total-logarithmic-score) is $2.86$, and its [regret](#def-regret) is $2.86 - 2.28 = 0.58$.

> **NOTE:**
>
> **Theorem 2 (The regret of a mixture is at most the logarithm of the number of experts)** Let $q$ be the [mixture forecaster](#def-mixture-forecaster) of $N$ [experts](#def-expert) with equal [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight). On every [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) that has a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under some expert, its [regret](#def-regret) is at most ${\ln\mathopen{}\left(N\right)\mathclose{}}$:
>
> $${\operatorname{Reg}\mathopen{}\left(q, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \le {\ln\mathopen{}\left(N\right)\mathclose{}}.
> \tag{15}$$

> **NOTE:**
>
> *Proof*. Let $j$ be the [expert](#def-expert) with the best [total score](#def-total-logarithmic-score). Every term of the sum in [Equation 13](#eq-mixture-forecaster) is at least $0$, so the sum is at least its term for this expert:
>
> $${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \ge \frac{1}{N} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}.
> \tag{16}$$
>
> Take minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of both sides:
>
> $$-{\ln\mathopen{}\left({q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}} \le -{\ln\mathopen{}\left({{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}} + {\ln\mathopen{}\left(N\right)\mathclose{}}.
> \tag{17}$$
>
> Subtract the total score of this expert from both sides. The left side is then the [regret](#def-regret), by [Equation 11](#eq-regret).

> **NOTE:**
>
> **Example 10 (Long and short eruptions of Old Faithful)**  
>
> The R [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) `faithful` hold the lengths of $272$ eruptions of a geyser ([Härdle 1991](#ref-hardle1991smoothing)). This example treats neighboring [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) as eruptions that follow each other. Azzalini and Bowman ([1990](#ref-azzalini1990look)) study a fuller version of these data. Call an eruption long if it lasts more than $3$ minutes. Three [experts](#def-expert) [forecast](proper-scoring-rules.llms.md#def-probability-forecast) whether the next eruption is long:
>
> - The first always gives the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\frac{1}{2}$.
> - The second always gives the probability $0.65$.
> - The third expects a change, as in [Example 1](#exm-sequential-forecaster).
>
> Show code
>
> ``` downlit
> is_long <- faithful$eruptions > 3
> rounds <- length(is_long)
> is_change <- is_long[-1] != is_long[-rounds]
> expert_prob <- cbind(
>   even = rep(1 / 2, rounds),
>   mostly_long = ifelse(is_long, 0.65, 0.35),
>   change = c(1 / 2, ifelse(is_change, 2 / 3, 1 / 3))
> )
> expert_total <- -colSums(log(expert_prob))
> best_total <- min(expert_total)
> mixture_total <- best_total - log(mean(exp(best_total - expert_total)))
> round(c(expert_total, mixture = mixture_total), 2)
> ```
>
>     #>        even mostly_long      change     mixture 
>     #>      188.54      177.22      172.26      173.36
>
> The [mixture](#def-mixture-forecaster) with equal [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) does not know in advance that the third expert is the best. Its [regret](#def-regret) after all $272$ rounds is 1.09, and the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 2](#thm-mixture-regret) is ${\ln\mathopen{}\left(3\right)\mathclose{}} \approx 1.10$.

> **NOTE:**
>
> **Theorem 3 (The forecast of a mixture is a weighted average of the experts’ forecasts)** Let $q$ be a [mixture forecaster](#def-mixture-forecaster) of $N$ [experts](#def-expert), and let ${y_{<t}}$ be a past with a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under $q$. The [forecast](proper-scoring-rules.llms.md#def-probability-forecast) of round $t$ is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the experts’ forecasts:
>
> $${q\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}} = \sum_{j=1}^{N} {{w_{t}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}.
> \tag{18}$$
>
> The [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) of an expert is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to its first weight times its probability of the past:
>
> $${{w_{t}}\mathopen{}\left(j\right)\mathclose{}} = \frac{{{w_{1}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left({y_{<t}}\right)\mathclose{}}}{\sum_{i=1}^{N} {{w_{1}}\mathopen{}\left(i\right)\mathclose{}} {{p_{i}}\mathopen{}\left({y_{<t}}\right)\mathclose{}}}.
> \tag{19}$$

> **NOTE:**
>
> *Proof*. Add [Equation 13](#eq-mixture-forecaster) over all [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) after some round. Each [expert](#def-expert)‘s later factors add to $1$ by [Equation 1](#eq-sequential-forecaster), so the [mixture](#def-mixture-forecaster)’s [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of every past is the same [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the experts’ probabilities of it.
>
> The [forecast](proper-scoring-rules.llms.md#def-probability-forecast) of round $t$ is the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) of $y_{t}$ given the past. It is the probability of the first $t$ outcomes divided by the probability of the past. By [Equation 3](#eq-forecaster-probability), each expert’s probability of the first $t$ outcomes is its probability of the past times its probability of $y_{t}$:
>
> $$\begin{aligned}
> {q\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}
> &= \frac{\sum_{j=1}^{N} {{w_{1}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left({y_{<t}}\right)\mathclose{}} {{p_{j}}\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}}{\sum_{i=1}^{N} {{w_{1}}\mathopen{}\left(i\right)\mathclose{}} {{p_{i}}\mathopen{}\left({y_{<t}}\right)\mathclose{}}} \\
> &= \sum_{j=1}^{N} {{w_{t}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left(y_{t} \mid{y_{<t}}\right)\mathclose{}}.
> \end{aligned}
> \tag{20}$$

> **NOTE:**
>
> **Example 11 (The weights of the three geyser experts)** The [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) in [Equation 19](#eq-mixture-weights-update) would be [posterior probabilities](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of the [experts](#def-expert) if one expert, chosen with the first weights, made the [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set). By [Theorem 1](#thm-total-logarithmic-score), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the past under an expert is $\text{e}$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of minus its [total score](#def-total-logarithmic-score). [Figure 1](#fig-mixture-weights) draws the weights of the experts in [Example 10](#exm-mixture-regret). The second and the third expert take turns in the lead for the first $101$ rounds. After round $119$, the weight of the third expert stays above $0.9$.
>
> Show code
>
> ``` downlit
> # weight of each expert before every round, from the probabilities of the past
> log_past <- apply(rbind(0, log(expert_prob)), 2, cumsum)[seq_len(rounds), ]
> past <- exp(log_past - apply(log_past, 1, max))
> expert_weight <- past / rowSums(past)
> line_colors <- c("#D55E00", "#0072B2", "#009E73")
> line_types <- c(2, 4, 1)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = seq_len(rounds),
>   y = expert_weight,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 1),
>   xlab = "Round",
>   ylab = "Weight"
> )
> legend(
>   "top",
>   legend = c("always 1/2", "always 0.65", "expects a change"),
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
> [![](online-learning_files/figure-html/mixture-weights-1.svg)](online-learning_files/figure-html/mixture-weights-1.svg "Figure 1: Each curve is the weight of one of three experts that forecast long and short eruptions of Old Faithful.")
>
> Figure 1: Each curve is the [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) of one of three [experts](#def-expert) that [forecast](proper-scoring-rules.llms.md#def-probability-forecast) long and short eruptions of Old Faithful.

# 3 The least possible regret

> **NOTE:**
>
> **Theorem 4 (The add-one rule has a small regret against every coin)** Let the [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) be $0$ or $1$, and let the [experts](#def-expert) be all the coins: the coin $\theta\in \mathopen{}\left[0, 1\right]\mathclose{}$ gives $1$ the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta$ in every round. Let $q$ be the [add-one rule](#def-add-one-rule). On every [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), its [regret](#def-regret) is at most the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of $n+ 1$:
>
> $${\operatorname{Reg}\mathopen{}\left(q, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \le {\ln\mathopen{}\left(n+ 1\right)\mathclose{}}.
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Let the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) have $k$ ones. The [numerators](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) that the [add-one rule](#def-add-one-rule) uses for the ones are $1, 2, \ldots, k$, and those for the zeros are $1, 2, \ldots, n- k$. The [denominators](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) are $2, 3, \ldots, n+ 1$, so
>
> $${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = \frac{{{k}!} {{\mathopen{}\left(n- k\right)\mathclose{}}!}}{{{\mathopen{}\left(n+ 1\right)\mathclose{}}!}} = \frac{1}{\mathopen{}\left(n+ 1\right)\mathclose{} {\binom{n}{k}}}.
> \tag{22}$$
>
> The coin $\theta$ gives [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta^k \mathopen{}\left(1 - \theta\right)\mathclose{}^{n- k}$ to each of the ${\binom{n}{k}}$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) with $k$ ones. Together they have at most the probability $1$, so
>
> $$\theta^k \mathopen{}\left(1 - \theta\right)\mathclose{}^{n- k} \le \frac{1}{{\binom{n}{k}}} = \mathopen{}\left(n+ 1\right)\mathclose{} {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}.
> \tag{23}$$
>
> Here $0^0$ counts as $1$. Take the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) over $\theta$ on the left, and then take [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm). The result is [Equation 21](#eq-laplace-regret), by [Equation 11](#eq-regret).

> **NOTE:**
>
> **Example 12 (The add-one rule on the geyser)**  
>
> Of the $272$ eruptions in [Example 10](#exm-mixture-regret), $175$ are long. The best coin has the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $175 / 272 \approx 0.643$ of a long eruption. Its [total score](#def-total-logarithmic-score) is $177.194$. The [add-one rule](#def-add-one-rule) has the total score $179.816$. Its [regret](#def-regret) against all coins is about $2.62$, and the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 4](#thm-laplace-regret) is ${\ln\mathopen{}\left(273\right)\mathclose{}} \approx 5.61$. The [expert](#def-expert) that expects a change is not a coin, and it still does better than all of them.

> **NOTE:**
>
> **Definition 8 (Shtarkov sum)**  
>
> Choose a set of [experts](#def-expert) for [finite sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ [outcomes](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome). The **Shtarkov sum** of the experts takes the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of each [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence), and adds over all sequences:
>
> $${C_{n}} \stackrel{\text{def}}{=}\sum_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} \sup_{j} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}.
> \tag{24}$$

> **NOTE:**
>
> **Example 13 (The Shtarkov sum of all coins for two tosses)**  
>
> Let the [experts](#def-expert) be all coins, and let $n= 2$. The best coin for the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1$ gives it the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, and so does the best coin for $0, 0$. The best coin for $1, 0$ and for $0, 1$ is fair, and gives $\frac{1}{4}$. The [Shtarkov sum](#def-shtarkov-sum) is
>
> $${C_{2}} = 1 + 1 + \frac{1}{4} + \frac{1}{4} = \frac{5}{2}.
> \tag{25}$$

> **NOTE:**
>
> **Theorem 5 (The least worst regret is the logarithm of the Shtarkov sum)** Let every [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) have a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under at least one [expert](#def-expert). Consider the [sequential forecaster](#def-sequential-forecaster) that makes the probability of each [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of its probabilities under the experts:
>
> $$q^{*}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{} = \frac{1}{{C_{n}}} \sup_{j} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}.
> \tag{26}$$
>
> Its [regret](#def-regret) is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [Shtarkov sum](#def-shtarkov-sum) on every sequence. Every forecaster with other probabilities has a larger regret on some sequence:
>
> $$\inf_{q} \max_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}} {\operatorname{Reg}\mathopen{}\left(q, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = {\ln\mathopen{}\left({C_{n}}\right)\mathclose{}}.
> \tag{27}$$

> **NOTE:**
>
> *Proof*. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) in [Equation 26](#eq-shtarkov-forecaster) add to $1$, so [Lemma 1](#lem-sequence-distribution) gives the [sequential forecaster](#def-sequential-forecaster) $q^{*}$.
>
> By [Equation 11](#eq-regret), the [regret](#def-regret) of a forecaster $q$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio):
>
> $${\operatorname{Reg}\mathopen{}\left(q, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = {\ln\mathopen{}\left(\frac{\sup_{j} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}}{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}}\right)\mathclose{}} = {\ln\mathopen{}\left({C_{n}}\right)\mathclose{}} + {\ln\mathopen{}\left(\frac{q^{*}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}}\right)\mathclose{}}.
> \tag{28}$$
>
> For $q= q^{*}$, the last term is $0$. Let $q$ give some [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) a different probability. The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of all [finite sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) add to $1$ under both, by [Lemma 1](#lem-sequence-distribution), so some sequence has ${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} < q^{*}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}$. On that sequence, the last term is positive, or infinite if ${q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = 0$.

> **NOTE:**
>
> **Example 14 (The least worst regret against all coins)** For coins, the [Shtarkov sum](#def-shtarkov-sum) groups the [finite sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) by their number $k$ of ones:
>
> $${C_{n}} = \sum_{k = 0}^{n} {\binom{n}{k}} {\mathopen{}\left(\frac{k}{n}\right)\mathclose{}}^{k} {\mathopen{}\left(1 - \frac{k}{n}\right)\mathclose{}}^{n- k}.
> \tag{29}$$
>
> Here $0^0$ counts as $1$. Stirling’s formula ${{m}!} \approx \sqrt{2 \pi m} {\mathopen{}\left(m / \text{e}\right)\mathclose{}}^{m}$ approximates the term of $k$ by $\sqrt{n/ \mathopen{}\left(2 \pi k \mathopen{}\left(n- k\right)\mathclose{}\right)\mathclose{}}$, when $k$ and $n- k$ are large. The two terms for $k = 0$ and $k = n$ are $1$, which is small beside $\sqrt{n}$. For large $n$, an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral-nonneg) over $r = k / n$ replaces the sum:
>
> $$\begin{aligned}
> {C_{n}}
> &\approx \sqrt{\frac{n}{2 \pi}} \int_0^1 \frac{1}{\sqrt{r \mathopen{}\left(1 - r\right)\mathclose{}}} \, dr \\
> &= \sqrt{\frac{n}{2 \pi}} \cdot \pi&& \text{(substitute } r = \sin^2 u \text{)} \\
> &= \sqrt{\frac{\pi n}{2}}.
> \end{aligned}
> \tag{30}$$
>
> So the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the sum grows like $\frac{1}{2} {\ln\mathopen{}\left(n\right)\mathclose{}}$, as Duchi ([2026](#ref-duchi2026information), example 19.4.2) also finds. [Figure 2](#fig-shtarkov-regret) compares this logarithm with the largest [regret](#def-regret) of the [add-one rule](#def-add-one-rule). That regret is ${\ln\mathopen{}\left(n+ 1\right)\mathclose{}}$: by [Equation 22](#eq-laplace-regret-probability), the rule gives a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of ones the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 / \mathopen{}\left(n+ 1\right)\mathclose{}$, and the coin that always gives a one gives it $1$. It is about twice as large as necessary. Both regrets grow slowly, so the regret per round goes to $0$.
>
> Show code
>
> ``` downlit
> # worst regret against all coins: add-one rule and best forecaster
> shtarkov_sum <- function(rounds) {
>   ones <- 0:rounds
>   sum(dbinom(ones, size = rounds, prob = ones / rounds))
> }
> round_counts <- 1:272
> worst_regret <- cbind(
>   log(round_counts + 1),
>   log(vapply(round_counts, shtarkov_sum, numeric(1))),
>   log(round_counts) / 2 + log(pi / 2) / 2
> )
> line_colors <- c("#D55E00", "#0072B2", "black")
> line_types <- c(2, 1, 3)
> old_par <- par(mar = c(4, 4, 2.5, 1), las = 1)
> matplot(
>   x = round_counts,
>   y = worst_regret,
>   type = "l",
>   lty = line_types,
>   lwd = 2,
>   col = line_colors,
>   ylim = c(0, 6),
>   xlab = "Number of rounds",
>   ylab = "Worst regret (nats)"
> )
> legend(
>   "top",
>   legend = c("add-one rule", "best possible", "approximation"),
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
> [![](online-learning_files/figure-html/shtarkov-regret-1.svg)](online-learning_files/figure-html/shtarkov-regret-1.svg "Figure 2: The dashed and solid curves are the largest regret against all coins, for the add-one rule and for the forecaster of Theorem 5. The dotted curve is the logarithm of the approximation in Equation 30.")
>
> Figure 2: The dashed and solid curves are the largest [regret](#def-regret) against all coins, for the [add-one rule](#def-add-one-rule) and for the forecaster of [Theorem 5](#thm-shtarkov-regret). The dotted curve is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the approximation in [Equation 30](#eq-exm-shtarkov-regret-large).

> **NOTE:**
>
> **Definition 9 (Redundancy)**  
>
> Let the [random](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) ${p_{j}}$ of an [expert](#def-expert). The **redundancy** of a [sequential forecaster](#def-sequential-forecaster) $q$ under this expert is the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [total logarithmic score](#def-total-logarithmic-score) of $q$ minus that of the expert. It is the [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence)
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left({p_{j}} \,\Vert\, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{{{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}\right)\mathclose{}}\right]\mathclose{}}
> \tag{31}$$
>
> ([Duchi 2026](#ref-duchi2026information), equation 19.2.3).

> **NOTE:**
>
> **Example 15 (One toss of a biased coin)**  
>
> Let the [expert](#def-expert) be a coin that gives a one with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$, and let the forecaster always say $\frac{1}{2}$. For one toss, the [redundancy](#def-redundancy) is
>
> $$0.8 {\ln\mathopen{}\left(\frac{0.8}{0.5}\right)\mathclose{}} + 0.2 {\ln\mathopen{}\left(\frac{0.2}{0.5}\right)\mathclose{}} \approx 0.193.
> \tag{32}$$
>
> The [regret](#def-regret) compares with the best expert after the toss is known. The redundancy compares with the coin that makes the toss.

> **NOTE:**
>
> **Theorem 6 (The least average redundancy is a mutual information)** Let there be $N$ [experts](#def-expert). Let $J$ be a [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) that equals $j$ with the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${{w_{1}}\mathopen{}\left(j\right)\mathclose{}}$. Given $J = j$, let the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ have the [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) ${p_{j}}$. Let $q$ be the [mixture forecaster](#def-mixture-forecaster) with these [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight). The average [redundancy](#def-redundancy) of a [sequential forecaster](#def-sequential-forecaster) $q'$ is the [mutual information](mutual-information.llms.md#def-mutual-information) of $J$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ plus a [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence):
>
> $$\sum_{j=1}^{N} {{w_{1}}\mathopen{}\left(j\right)\mathclose{}} {{D_{\mathrm{KL}}}\mathopen{}\left({p_{j}} \,\Vert\, q'\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(J ; \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, q'\right)\mathclose{}}.
> \tag{33}$$
>
> It is least when $q'$ gives every sequence the same probability as the [mixture](#def-mixture-forecaster).

> **NOTE:**
>
> *Proof*. If the [mixture](#def-mixture-forecaster) gives a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) to a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) to which $q'$ gives $0$, both sides of [Equation 33](#eq-average-redundancy) are infinite. Otherwise, the average [redundancy](#def-redundancy) is the [expected value](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), which splits at the [mixture forecaster](#def-mixture-forecaster):
>
> $${\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{{{p_{J}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}{q'\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{{{p_{J}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}\right)\mathclose{}}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\ln\mathopen{}\left(\frac{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}}{q'\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}}.
> \tag{34}$$
>
> The [marginal distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ is $q$. So the first term is the [mutual information](mutual-information.llms.md#thm-mutual-information-kl), and the second is the [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, q'\right)\mathclose{}}$. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) [is never negative](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative), and it is $0$ only when the two [mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) are equal.

> **NOTE:**
>
> **Example 16 (Two coins and a noisy channel)**  
>
> Let two coins give a one with the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.2$ and $0.8$. Choose one with equal [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight), and toss it once. The [mixture forecaster](#def-mixture-forecaster) always says $\frac{1}{2}$. Its [redundancy](#def-redundancy) is $0.193$ [nats](entropy.llms.md#def-nat) for both coins, as in [Example 15](#exm-redundancy). By [Theorem 6](#thm-average-redundancy), this number is the [mutual information](mutual-information.llms.md#def-mutual-information) of the coin and the toss, and no forecaster has a smaller average redundancy. The coin is the [input](channel-capacity.llms.md#def-channel) of a [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) with crossover probability $0.2$, and the toss is its output.
>
> With more tosses, the mutual information grows toward ${\ln\mathopen{}\left(2\right)\mathclose{}}$, the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the choice. It never passes ${\ln\mathopen{}\left(2\right)\mathclose{}}$, which is also the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Theorem 2](#thm-mixture-regret) for two [experts](#def-expert).

# 4 Sources and exercises

> **NOTE:**
>
> *Remark 1* (Sources). Chapter 19 of Duchi ([2026](#ref-duchi2026information)) is the source of these definitions and [theorems](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem):
>
> - [Definition 6](#def-regret) takes the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum), over the [experts](#def-expert), of the [regret](#def-regret) in equation 19.2.1.
> - [Theorem 5](#thm-shtarkov-regret) is [proposition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) 19.4.1.
> - The [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) in [Theorem 3](#thm-mixture-weights) are equation 19.5.3.
> - [Theorem 6](#thm-average-redundancy) gives equation 19.3.6. [Corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) 19.3.2 says that the largest [mutual information](mutual-information.llms.md#def-mutual-information) there, over all weights, is also the least worst [redundancy](#def-redundancy).
> - The [add-one rule](#def-add-one-rule) is the rule in example 19.5.2 with $1$ for both of its constants. There, the [experts](#def-expert) are all coins, and the coin has a [uniform distribution](https://morrison-lab.github.io/pds/random-variables.html#def-uniform).
>
> Krichevsky and Trofimov ([1981](#ref-krichevsky1981performance)) add $\frac{1}{2}$ instead of $1$ to each count. They show that the worst regret against all coins then grows like $\frac{1}{2} {\ln\mathopen{}\left(n\right)\mathclose{}}$, as the least worst regret does. Cesa-Bianchi and Lugosi ([2006](#ref-cesabianchi2006prediction)) give a full account of [prediction](#def-sequential-forecaster) with experts.

> **NOTE:**
>
> **Exercise 1 (An endless list of experts)** Let there be an [expert](#def-expert) for every [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) $j$, and give it the [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight) ${{w_{1}}\mathopen{}\left(j\right)\mathclose{}} = \frac{1}{j\mathopen{}\left(j+ 1\right)\mathclose{}}$. These weights add to $1$, because each one is the difference $\frac{1}{j} - \frac{1}{j+ 1}$.
>
> Let a [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) have a positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) under expert $j$.
>
> Find an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) that depends only on $j$ for the [total score](#def-total-logarithmic-score) of the [mixture forecaster](#def-mixture-forecaster) minus that of expert $j$.

> **NOTE:**
>
> *Solution 1*. The [mixture forecaster](#def-mixture-forecaster) gives each [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) at least the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${{w_{1}}\mathopen{}\left(j\right)\mathclose{}} {{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}$. Take minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm):
>
> $$-{\ln\mathopen{}\left({q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}} \le -{\ln\mathopen{}\left({{p_{j}}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}\right)\mathclose{}} + {\ln\mathopen{}\left(j\right)\mathclose{}} + {\ln\mathopen{}\left(j+ 1\right)\mathclose{}}.
> \tag{35}$$
>
> The [mixture](#def-mixture-forecaster) loses at most ${\ln\mathopen{}\left(j\right)\mathclose{}} + {\ln\mathopen{}\left(j+ 1\right)\mathclose{}}$ to [expert](#def-expert) $j$, so it loses little to the experts early in the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list).

> **NOTE:**
>
> **Exercise 2 (Three tosses of a coin)** Let the [experts](#def-expert) be all coins, and let $n= 3$.
>
> Find the least worst [regret](#def-regret).

> **NOTE:**
>
> *Solution 2*. By [Equation 29](#eq-exm-shtarkov-regret), the [Shtarkov sum](#def-shtarkov-sum) is
>
> $${C_{3}} = 1 + 3 \cdot \frac{1}{3} \cdot \frac{4}{9} + 3 \cdot \frac{4}{9} \cdot \frac{1}{3} + 1 = \frac{26}{9}.
> \tag{36}$$
>
> By [Theorem 5](#thm-shtarkov-regret), the least worst [regret](#def-regret) is ${\ln\mathopen{}\left(26 / 9\right)\mathclose{}} \approx 1.06$.
>
> For comparison, the [add-one rule](#def-add-one-rule) gives the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $1, 1, 1$ the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\frac{1}{4}$ by [Equation 22](#eq-laplace-regret-probability), and the coin $\theta= 1$ gives it the probability $1$. Its regret there is ${\ln\mathopen{}\left(4\right)\mathclose{}} \approx 1.39$, which is the largest value that [Theorem 4](#thm-laplace-regret) allows.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 19.2–19.5](#ref-duchi2026information)): [regret](online-learning.llms.md#def-regret), [redundancy](online-learning.llms.md#def-redundancy), and [mixtures](online-learning.llms.md#def-mixture-forecaster) for the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, secs. 13.1 and 13.2](#ref-cover2006elements)): the [redundancy](online-learning.llms.md#def-redundancy) of [codes](source-coding.llms.md#def-code), and a [mixture](online-learning.llms.md#def-mixture-forecaster) for binary [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence).
> - Cesa-Bianchi and Lugosi ([2006](#ref-cesabianchi2006prediction)): [sequential forecasts](online-learning.llms.md#def-sequential-forecaster) with the [logarithmic score](proper-scoring-rules.llms.md#def-logarithmic-score).

# References

Azzalini, Adelchi, and Adrian W. Bowman. 1990. “A Look at Some Data on the Old Faithful Geyser.” *Applied Statistics* 39 (3): 357–65. <https://doi.org/10.2307/2347385>.

Cesa-Bianchi, Nicolò, and Gábor Lugosi. 2006. *Prediction, Learning, and Games*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511546921>.

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Härdle, Wolfgang. 1991. *Smoothing Techniques: With Implementation in S*. Springer Series in Statistics. Springer. <https://doi.org/10.1007/978-1-4612-4432-5>.

Krichevsky, Raphail E., and Victor K. Trofimov. 1981. “The Performance of Universal Encoding.” *IEEE Transactions on Information Theory* 27 (2): 199–207. <https://doi.org/10.1109/TIT.1981.1056331>.

Back to top
