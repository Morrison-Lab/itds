# Mutual information and questions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 00:11:40 (PST)

The [conditional entropy](entropy.llms.md#def-conditional-entropy) is the uncertainty that is left in one [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) once we know another. The uncertainty that is removed is the [mutual information](#def-mutual-information) of the two variables. It also tells us which questions are worth asking.

# 1 Mutual information

> **NOTE:**
>
> **Definition 1 (Mutual information)** The **mutual information** between [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is the sum of their [marginal](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) entropies minus their [joint entropy](entropy.llms.md#def-joint-entropy):
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}. \tag{1}$$

> **NOTE:**
>
> **Example 1 (Information that a second toss shares with the first)**  
>
> Take the [two tosses](entropy.llms.md#exm-joint-entropy-two-tosses) in which a fair coin is tossed again only if it lands heads. The first result $X$ has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $1$ [bit](entropy.llms.md#def-bit). The second result $Y$ has entropy about $0.811$ bits, [as computed before](entropy.llms.md#exm-entropy-chain-rule-reversed-two-tosses). Their [joint entropy](entropy.llms.md#def-joint-entropy) is $1.5$ bits. So their [mutual information](#def-mutual-information) is
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &\approx 1 + 0.811 - 1.5 \\
> &= 0.311 \text{ bits}.
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Theorem 1 (Mutual information is symmetric)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy),
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}}. \tag{3}$$

> **NOTE:**
>
> *Proof*. The [joint entropy](entropy.llms.md#def-joint-entropy) of the pair $(X, Y)$ equals that of $(Y, X)$, because both are the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the same two values, listed in either order. So [Definition 1](#def-mutual-information) gives
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y, X\right)\mathclose{}} \\
> &= {\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}}.
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (A number and its parity tell equally much about each other)**  
>
> Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$, and let $Y$ be $1$ if $X$ is odd and $0$ if it is even. Their [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are $2$ [bits](entropy.llms.md#def-bit) and $1$ bit. The number fixes its parity, so the [joint entropy](entropy.llms.md#def-joint-entropy) is the $2$ bits of $X$ alone. The [mutual information](#def-mutual-information) is $1$ bit in either order:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} &= 2 + 1 - 2, \\
> {\mathbb{I}\mathopen{}\left(Y ; X\right)\mathclose{}} &= 1 + 2 - 2.
> \end{aligned}
> \tag{5}$$
>
> The number settles the parity, and the parity leaves two numbers possible. The two still tell the same amount, $1$ bit, about each other.

> **NOTE:**
>
> **Theorem 2 (Mutual information as a reduction in entropy)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the [mutual information](#def-mutual-information) is the reduction in the entropy of either variable from learning the other:
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}.
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Subtract ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ from both sides of the [chain rule](entropy.llms.md#thm-entropy-chain-rule):
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. \tag{7}$$
>
> Substituting into [Definition 1](#def-mutual-information) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \\
> &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \end{aligned}
> \tag{8}$$
>
> The [chain rule](entropy.llms.md#thm-entropy-chain-rule) in the other order gives
>
> $${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}. \tag{9}$$
>
> The same substitution then gives
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{10}$$

> **NOTE:**
>
> **Example 3 (Two reductions of the same size)**  
>
> For the coin tosses of [Example 1](#exm-mutual-information-two-tosses), the [conditional entropies](entropy.llms.md#def-conditional-entropy) are ${\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} = 0.5$ [bits](entropy.llms.md#def-bit) [by the definition](entropy.llms.md#exm-conditional-entropy-two-tosses) and ${\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} \approx 0.689$ bits [by averaging](entropy.llms.md#exm-entropy-chain-rule-reversed-two-tosses). Both reductions in [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are the [mutual information](#def-mutual-information):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} &\approx 0.811 - 0.5, \\
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} &\approx 1 - 0.689.
> \end{aligned}
> \tag{11}$$
>
> Each difference is $0.311$ bits.

> **NOTE:**
>
> **Exercise 1 (Hair color and eye color)**  
>
> R’s `HairEyeColor` [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) give the hair and eye colors of $592$ students in [statistics](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) courses ([Snee 1974](#ref-snee1974graphical)):
>
> Show code
>
> ``` downlit
> hair_eye <- apply(HairEyeColor, c("Hair", "Eye"), sum)
> hair_eye
> #>        Eye
> #> Hair    Brown Blue Hazel Green
> #>   Black    68   20    15     5
> #>   Brown   119   84    54    29
> #>   Red      26   17    14    14
> #>   Blond     7   94    10    16
> ```
>
> Let $X$ be the hair color and $Y$ the eye color of one of these students, [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
>
> Compute the [mutual information](#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Solution 1*.
>
> Dividing each count by $592$ gives the [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution) of $X$ and $Y$. Its [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) are the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$. Its [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) sums are the distribution of $Y$.
>
> Show code
>
> ``` downlit
> joint_hair_eye <- hair_eye / sum(hair_eye)
> bits_of <- function(p) -sum(p * log2(p))
> h_hair <- bits_of(rowSums(joint_hair_eye))
> h_eye <- bits_of(colSums(joint_hair_eye))
> h_both <- bits_of(joint_hair_eye)
> mi_hair_eye <- h_hair + h_eye - h_both
> hair_eye_bits <- c(
>   hair = h_hair, eye = h_eye, both = h_both, mutual = mi_hair_eye
> )
> round(hair_eye_bits, 3)
> #>   hair    eye   both mutual 
> #>  1.798  1.828  3.448  0.178
> ```
>
> The [mutual information](#def-mutual-information) is therefore
>
> $$\begin{alignedat}{2}
> &{\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}
> && \;\text{(definition)} \\
> &\approx 1.798 + 1.828 - 3.448
> && \;\text{(data)} \\
> &= 0.178 \text{ bits}.
> && \;\text{(subtract)}
> \end{alignedat}
> \tag{12}$$
>
> The mutual information is also [the entropy that learning](#thm-mutual-information-reduction) $X$ removes from $Y$. Learning the hair color removes about 10% of the entropy of the eye color. [Figure 1](#fig-hair-eye) shows why the percentage is small. Every eye color stays possible for every hair color, although blue is far more common beside blond hair than beside black hair.
>
> Show code
>
> ``` downlit
> eye_percent <- 100 * t(hair_eye / rowSums(hair_eye))
> eye_fill <- c("#8c510a", "#80b1d3", "#d8b365", "#7fbf7b")
> old_par <- par(mar = c(4, 6, 3.5, 1))
> barplot(
>   eye_percent[, c("Blond", "Red", "Brown", "Black")],
>   horiz = TRUE,
>   las = 1,
>   col = eye_fill,
>   xlab = "Students (%)"
> )
> title(ylab = "Hair color", line = 4)
> legend(
>   "top",
>   legend = rownames(eye_percent),
>   fill = eye_fill,
>   title = "Eye color",
>   horiz = TRUE,
>   bty = "n",
>   inset = c(0, -0.26),
>   xpd = TRUE
> )
> par(old_par)
> ```
>
> [![Four stacked horizontal bars, one for each hair color, split by eye color. Brown eyes fill about 63 percent of the bar for black hair and 6 percent of the bar for blond hair. Blue eyes fill about 19 percent of the bar for black hair and 74 percent of the bar for blond hair. Hazel and green eyes appear in every bar.](mutual-information_files/figure-html/fig-hair-eye-1.png)](mutual-information_files/figure-html/fig-hair-eye-1.png "Figure 1: The percentage of students with each eye color, for each hair color.")
>
> Figure 1: The percentage of students with each eye color, for each hair color.

> **NOTE:**
>
> **Theorem 3 (Mutual information from the conditional entropies)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the [mutual information](#def-mutual-information) is the [joint entropy](entropy.llms.md#def-joint-entropy) minus the two [conditional entropies](entropy.llms.md#def-conditional-entropy):
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}. \tag{13}$$

> **NOTE:**
>
> *Proof*. By the formula for [conditional entropy as a difference of entropies](entropy.llms.md#cor-conditional-entropy-difference) and the [chain rule](entropy.llms.md#thm-entropy-chain-rule), the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of each variable is the [joint entropy](entropy.llms.md#def-joint-entropy) minus a [conditional entropy](entropy.llms.md#def-conditional-entropy):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}.
> \end{aligned}
> \tag{14}$$
>
> Substituting both into [Definition 1](#def-mutual-information) gives
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \\
> &= \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{} + \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}\right]\mathclose{} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} - \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}.
> \end{aligned}
> \tag{15}$$

> **NOTE:**
>
> **Example 4 (Removing the unshared parts of two tosses)**  
>
> For the coin tosses of [Example 1](#exm-mutual-information-two-tosses), the [joint entropy](entropy.llms.md#def-joint-entropy) is $1.5$ [bits](entropy.llms.md#def-bit). Of these 1.5 bits, $0.689$ bits belong to the first toss alone, and $0.5$ bits to the second alone. The rest is the [mutual information](#def-mutual-information):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &\approx 1.5 - \mathopen{}\left[0.689 + 0.5\right]\mathclose{} \\
> &= 0.311 \text{ bits}.
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Theorem 4 (Decomposition of the sum of entropies)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the sum of the entropies is the sum of the two [conditional entropies](entropy.llms.md#def-conditional-entropy) plus twice the [mutual information](#def-mutual-information):
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + 2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{17}$$

> **NOTE:**
>
> *Proof*. Rearranging [Theorem 3](#thm-mutual-information-joint-minus-conditionals) gives
>
> $${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}. \tag{18}$$
>
> Rearranging [Definition 1](#def-mutual-information) gives
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}. \tag{19}$$
>
> Substituting the first display into the second gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + \mathopen{}\left[{\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{} \\
> &= {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + 2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}.
> \end{aligned}
> \tag{20}$$

> **NOTE:**
>
> **Example 5 (The shared part of two tosses counts twice)**  
>
> For the coin tosses of [Example 1](#exm-mutual-information-two-tosses), the two [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) add to $1 + 0.811 = 1.811$ [bits](entropy.llms.md#def-bit), up to rounding. The right side of [Equation 17](#eq-entropy-sum-decomposition) gives the same number:
>
> $$\begin{aligned}
> &{\mathbb{H}\mathopen{}\left(X\mid Y\right)\mathclose{}} + 2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\mid X\right)\mathclose{}} \\
> &\quad \approx 0.689 + 2 (0.311) + 0.5 \\
> &\quad = 1.811 \text{ bits}.
> \end{aligned}
> \tag{21}$$
>
> The sum is larger than the [joint entropy](entropy.llms.md#def-joint-entropy), $1.5$ bits, because it counts the shared $0.311$ bits once for each toss.

> **NOTE:**
>
> **Theorem 5 (Twice the mutual information)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), twice the [mutual information](#def-mutual-information) is the sum of the two reductions in entropy from learning the other variable:
>
> $$2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}\right]\mathclose{} + \mathopen{}\left[{\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}. \tag{22}$$

> **NOTE:**
>
> *Proof*. [Mutual information is the reduction in the entropy of either variable](#thm-mutual-information-reduction):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \end{aligned}
> \tag{23}$$
>
> Adding the two displays gives
>
> $$\begin{aligned}
> \mathopen{}\left[{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}\right]\mathclose{} + \mathopen{}\left[{\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}\right]\mathclose{}
> &= {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \\
> &= 2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}.
> \end{aligned}
> \tag{24}$$

> **NOTE:**
>
> **Example 6 (Mutual information identities with a noisy copy)**  
>
> Take the fair coin $X$ and its noisy copy $Y$ from the [noisy-copy example](entropy.llms.md#exm-entropy-chain-rule-noisy-copy). The chunk computes the [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) from the joint [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) in [bits](entropy.llms.md#def-bit), then the [mutual information](#def-mutual-information) in four ways.
>
> Show code
>
> ``` downlit
> entropy <- function(p) -sum(p * log2(p))
> joint <- matrix(
>   data = c(0.4, 0.1, 0.1, 0.4),
>   nrow = 2
> )
> h_xy <- entropy(joint)
> h_x <- entropy(rowSums(joint))
> h_y <- entropy(colSums(joint))
> h_x_given_y <- h_xy - h_y
> h_y_given_x <- h_xy - h_x
> mi_definition <- h_x + h_y - h_xy
> mi_reduction <- h_y - h_y_given_x
> mi_conditionals <- h_xy - (h_x_given_y + h_y_given_x)
> mi_twice <- ((h_x - h_x_given_y) + (h_y - h_y_given_x)) / 2
> c(mi_definition, mi_reduction, mi_conditionals, mi_twice)
> #> [1] 0.2780719 0.2780719 0.2780719 0.2780719
> ```
>
> All four agree: ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0.278$ bits ([Definition 1](#def-mutual-information), [Theorem 2](#thm-mutual-information-reduction), [Theorem 3](#thm-mutual-information-joint-minus-conditionals) and [Theorem 5](#thm-twice-mutual-information)). Also ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 2$ bits matches ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}} + 2 \, {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = 2$ bits ([Theorem 4](#thm-entropy-sum-decomposition)).

> **NOTE:**
>
> *Remark 1* (Entropies as areas). The identities above match a picture of two overlapping regions, with the area of one region standing for ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ and the area of the other for ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$. The overlap has area ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ ([Definition 1](#def-mutual-information)). The part of the first region outside the overlap has area ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$, and the part of the second region outside the overlap has area ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$. The two regions together have area ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}$ ([Theorem 3](#thm-mutual-information-joint-minus-conditionals)). The picture is a mnemonic for two variables only.

> **NOTE:**
>
> **Example 7 (Entropies of a noisy copy as bars)** Take the fair coin $X$ and its noisy copy $Y$ from the [noisy-copy example](entropy.llms.md#exm-entropy-chain-rule-noisy-copy). [Figure 2](#fig-mutual-information-bars) draws each [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) as a bar whose length is its value in [bits](entropy.llms.md#def-bit), adapting the bar diagram of the same entropies in MacKay’s book ([MacKay 2003, fig. 8.1](#ref-mackay2003information)). The bar for ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ starts at the left end of the bar for the [joint entropy](entropy.llms.md#def-joint-entropy) ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}$, and the bar for ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$ ends at its right end. The two bars overlap by the [mutual information](#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$, and the parts outside the overlap are the [conditional entropies](entropy.llms.md#def-conditional-entropy) ${\mathbb{H}\mathopen{}\left(X \mid Y\right)\mathclose{}}$ and ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$.
>
> Show code
>
> ``` downlit
> entropy_bits <- function(p) -sum(p * log2(p))
> joint_copy <- matrix(data = c(0.4, 0.1, 0.1, 0.4), nrow = 2)
> h_xy_bars <- entropy_bits(joint_copy)
> h_x_bars <- entropy_bits(rowSums(joint_copy))
> h_y_bars <- entropy_bits(colSums(joint_copy))
> h_x_given_y_bars <- h_xy_bars - h_y_bars
> bars <- data.frame(
>   label = c(
>     "ℍ(X, Y)", "ℍ(X)", "ℍ(Y)",
>     "ℍ(X | Y)", "\U1D540(X ; Y)", "ℍ(Y | X)"
>   ),
>   left = c(0, 0, h_xy_bars - h_y_bars, 0, h_x_given_y_bars, h_x_bars),
>   right = c(
>     h_xy_bars, h_x_bars, h_xy_bars,
>     h_x_given_y_bars, h_x_bars, h_xy_bars
>   ),
>   row = c(4, 3, 2, 1, 1, 1)
> )
> old_par <- par(mar = c(4, 1, 1, 1), family = "DejaVu Sans")
> plot.new()
> plot.window(xlim = c(0, h_xy_bars), ylim = c(0.5, 4.5))
> rect(
>   xleft = bars$left,
>   ybottom = bars$row - 0.35,
>   xright = bars$right,
>   ytop = bars$row + 0.35,
>   col = "grey95",
>   border = "black"
> )
> text(
>   x = (bars$left + bars$right) / 2,
>   y = bars$row,
>   labels = bars$label
> )
> axis(side = 1)
> title(xlab = "bits")
> par(old_par)
> ```
>
> [![Four rows of horizontal bars on a common axis in bits. The top bar, the joint entropy of X and Y, runs from 0 to about 1.72. The second, the entropy of X, runs from 0 to 1. The third, the entropy of Y, runs from about 0.72 to 1.72. The bottom row splits the top bar into three pieces: the conditional entropy of X given Y from 0 to about 0.72, the mutual information from about 0.72 to 1, and the conditional entropy of Y given X from 1 to about 1.72.](mutual-information_files/figure-html/fig-mutual-information-bars-1.svg)](mutual-information_files/figure-html/fig-mutual-information-bars-1.svg "Figure 2: The entropies of a fair coin X and its noisy copy Y, in bits, as bars. The bottom row splits the joint entropy into the two conditional entropies and the mutual information. Adapted from the bar diagram of [@mackay2003information, Figure 8.1].")
>
> Figure 2: The entropies of a fair coin $X$ and its noisy copy $Y$, in bits, as bars. The bottom row splits the joint entropy into the two conditional entropies and the mutual information. Adapted from the bar diagram of ([MacKay 2003, fig. 8.1](#ref-mackay2003information)).
>
> In bits, the bars for ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ and ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$ each have length $1$, and the bar for ${\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}}$ has length $1.722$. Their overlap, ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0.278$, matches [Example 6](#exm-mutual-information-identities-noisy-copy).

> **NOTE:**
>
> **Theorem 6 (Mutual information as a divergence)** Let $X$ and $Y$ be [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with [joint probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf) $p(x, y)$ and [marginal](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) $p(x)$ and $p(y)$. If their [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are finite, then their [mutual information](#def-mutual-information) is the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of the product of the [marginals](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) from the [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution):
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = \sum_{x, y} p(x, y) \log \frac{p(x, y)}{p(x) \, p(y)}, \tag{25}$$
>
> where the sum runs over the pairs with $p(x, y) > 0$.

> **NOTE:**
>
> *Proof*. The [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy) are finite, so the [expectations](https://morrison-lab.github.io/pds/expectation.html#def-expectation) below are finite and can be split and regrouped. With [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, $p(X, Y) > 0$, $p(X) > 0$ and $p(Y) > 0$. By [Definition 1](#def-mutual-information) and the definitions of [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [joint entropy](entropy.llms.md#def-joint-entropy),
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X, Y\right)\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[-\log p(Y)\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[-\log p(X, Y)\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[\log p(X, Y) - \log p(X) - \log p(Y)\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[\log \frac{p(X, Y)}{p(X) \, p(Y)}\right]\mathclose{}} \\
> &= \sum_{x, y} p(x, y) \log \frac{p(x, y)}{p(x) \, p(y)}.
> \end{aligned}
> \tag{26}$$
>
> The last line is the [definition of expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) over the pairs with $p(x, y) > 0$. It is the divergence of $p(x) \, p(y)$ from $p(x, y)$ by the [discrete formula](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-discrete).

> **NOTE:**
>
> **Example 8 (Mutual information of a noisy copy)**  
>
> Let $X$ be a fair coin toss, coded $0$ or $1$. Let $Y$ equal $X$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ and the other value with probability $0.2$. The [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) gives probability $0.4$ to $(0, 0)$ and $(1, 1)$ and $0.1$ to $(0, 1)$ and $(1, 0)$. The chunk computes the [mutual information](#def-mutual-information) in [bits](entropy.llms.md#def-bit) from the divergence formula in [Theorem 6](#thm-mutual-information-kl).
>
> Show code
>
> ``` downlit
> joint <- matrix(
>   data = c(0.4, 0.1, 0.1, 0.4),
>   nrow = 2,
>   dimnames = list(x = 0:1, y = 0:1)
> )
> p_x <- rowSums(joint)
> p_y <- colSums(joint)
> product <- outer(X = p_x, Y = p_y)
> terms <- joint * log2(joint / product)
> mutual_information <- sum(terms)
> mutual_information
> #> [1] 0.2780719
> ```
>
> So ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0.278$ bits. This matches ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$, which is $1$ [bit](entropy.llms.md#def-bit) minus the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a coin with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ and $0.2$. The difference is $1 - 0.722$ bits.

> **NOTE:**
>
> **Theorem 7 (The divergence is nonnegative)** Let $p$ and $q$ be [probability mass functions](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) on the values $x_1, x_2, \ldots$, with $q(x)$ positive wherever $p(x)$ is positive, and suppose that
>
> $$\sum_x p(x) \, \mathopen{}\left|\log_2 \mathopen{}\left(p(x) / q(x)\right)\mathclose{}\right|\mathclose{} < \infty. \tag{27}$$
>
> Then the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence), with base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), satisfies
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0, \tag{28}$$
>
> with ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $q = p$.

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) here runs over the values $x$ with $p(x) > 0$. For every $t > 0$, [the logarithm lies below its tangent line](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent): $\ln t \le t - 1$, with equality exactly when $t = 1$. Apply $\ln t \le t - 1$ with $t = q(x) / p(x)$, and multiply by $p(x) > 0$, as in the proof of [Gibbs’ inequality](https://morrison-lab.github.io/pds/entropy.html#thm-kl-divergence-nonnegative) for [finitely many](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) values:
>
> $$p(x) \ln \frac{q(x)}{p(x)} \le q(x) - p(x),
> \tag{29}$$
>
> with equality exactly when $q(x) = p(x)$. Both sides are summable over $x$. The left side does by the assumption in the statement, and the right side does because $\sum_x p(x) = 1$ and $\sum_x q(x) \le 1$. So the relation holds for the totals over $x$:
>
> $$\sum_x p(x) \ln \frac{q(x)}{p(x)}
> \le \sum_x q(x) - 1
> \le 0.
> \tag{30}$$
>
> The left side is $-\ln 2 \cdot {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, because the divergence uses base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), so ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0$.
>
> If ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$, both relations hold with equality. The first forces $q(x) = p(x)$ at every $x$ with $p(x) > 0$. The second then gives $\sum_x q(x) = 1$, so $q$ has no mass where $p$ has none, and $q = p$. Conversely, $q = p$ gives $\log_2 (p(x)/q(x)) = 0$ for every $x$.

> **NOTE:**
>
> **Example 9 (Divergence of a biased coin from a fair coin)**  
>
> Let $p = (0.9, 0.1)$ be the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of a biased coin, and let $q = (0.5, 0.5)$ be a fair coin. The code below computes the divergence both ways, in [bits](entropy.llms.md#def-bit).
>
> Show code
>
> ``` downlit
> p <- c(0.9, 0.1)
> q <- c(0.5, 0.5)
> c(
>   p_from_q = sum(p * log2(p / q)),
>   q_from_p = sum(q * log2(q / p)),
>   p_from_p = sum(p * log2(p / p))
> )
> #>  p_from_q  q_from_p  p_from_p 
> #> 0.5310044 0.7369656 0.0000000
> ```
>
> Both divergences between the two coins are positive, as [Theorem 7](#thm-kl-divergence-nonnegative) requires, and they differ, so swapping $p$ and $q$ changes the divergence. The divergence of $p$ from itself is $0$.

> **NOTE:**
>
> **Theorem 8 (Entropy is at most the logarithm of the number of values)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with exactly $k$ [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) of positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), for a [positive integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-positive-integer) $k$. With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ is at most $\log_2 k$:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le \log_2 k, \tag{31}$$
>
> with equality exactly when $X$ is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on those $k$ values.

> **NOTE:**
>
> *Proof*. Let $p$ be the [probability mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) of $X$, and let $q$ be the uniform probability mass function on the $k$ values $x$ with $p(x) > 0$, so $q(x) = 1/k$ at each of them. The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) measured by $q$ is then the same at every one of those values:
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}}
> &= -\log_2 \tfrac{1}{k} \\
> &= \log_2 k.
> \end{aligned}
> \tag{32}$$
>
> The [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) of $q$ from $p$ is the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of the surprisal measured by $q$ minus the surprisal measured by $p$:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[\log_2 k - {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \\
> &= \log_2 k - {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \\
> &= \log_2 k - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.
> \end{aligned}
> \tag{33}$$
>
> The sum in [Theorem 7](#thm-kl-divergence-nonnegative) has [finitely many](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) terms, so it is finite, and [Theorem 7](#thm-kl-divergence-nonnegative) then gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0$, with equality exactly when $q = p$. Hence $\log_2 k - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \ge 0$, with equality exactly when $p$ is uniform on its $k$ values.

> **NOTE:**
>
> **Example 10 (A fair coin and a loaded coin)**  
>
> A coin toss $X$ has $k = 2$ values, so [Theorem 8](#thm-entropy-at-most-log-values) gives ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \le \log_2 2 = 1$ [bit](entropy.llms.md#def-bit).
>
> - A fair coin is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on its two values, so by the equality case of [Theorem 8](#thm-entropy-at-most-log-values) its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) equals $\log_2 2 = 1$ bit.
>
> - A coin that lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$ has entropy below $1$ bit:
>
>   $$\begin{aligned}
>   {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
>   &= -\tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{3}{4} \log_2 \tfrac{3}{4} \\
>   &\approx 0.500 + 0.311 \\
>   &\approx 0.811 \text{ bits}.
>   \end{aligned}
>   \tag{34}$$

> **NOTE:**
>
> **Theorem 9 (Mutual information is nonnegative)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy),
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \ge 0. \tag{35}$$
>
> Equality holds exactly when $X$ and $Y$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).

> **NOTE:**
>
> *Proof*. Let $p(x, y)$ be the [joint mass function](https://morrison-lab.github.io/pds/random-variables.html#def-joint-pmf), with [marginals](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) $p(x)$ and $p(y)$. By [Theorem 6](#thm-mutual-information-kl), ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$ is the divergence of $p(x) \, p(y)$ from $p(x, y)$, and the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) defining it is absolutely summable, as the proof of that result shows. The product $p(x) \, p(y)$ is nonzero wherever $p(x, y)$ is nonzero, because each of $p(x)$ and $p(y)$ is at least $p(x, y)$ there. By [Theorem 7](#thm-kl-divergence-nonnegative), the divergence is nonnegative, with equality exactly when $p(x) \, p(y)$ and $p(x, y)$ agree. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) satisfies $\log_b t = \ln t / \ln b$, so the divergence with $\log_b$ is the divergence with $\log_2$ times $\ln 2 / \ln b$, which has the same sign and the same zero. Hence ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \ge 0$, and ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = 0$ exactly when $p(x, y) = p(x) \, p(y)$ for every pair, which is independence.

> **NOTE:**
>
> **Example 11 (Mutual information of dependent and independent coins)**  
>
> For the noisy copy in [Example 8](#exm-mutual-information-noisy-copy), the [mutual information](#def-mutual-information) is positive, because $Y$ depends on $X$. For two [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) fair coins, every joint [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is $0.25$. The chunk computes the mutual information of both pairs.
>
> Show code
>
> ``` downlit
> joint_dependent <- matrix(data = c(0.4, 0.1, 0.1, 0.4), nrow = 2)
> ratio_dependent <- joint_dependent / outer(
>   X = rowSums(joint_dependent),
>   Y = colSums(joint_dependent)
> )
> mi_dependent <- sum(joint_dependent * log2(ratio_dependent))
> joint_independent <- matrix(data = 0.25, nrow = 2, ncol = 2)
> product_independent <- outer(
>   X = rowSums(joint_independent),
>   Y = colSums(joint_independent)
> )
> ratio_independent <- joint_independent / product_independent
> terms_independent <- joint_independent * log2(ratio_independent)
> mi_independent <- sum(terms_independent)
> c(mi_dependent = mi_dependent, mi_independent = mi_independent)
> #>   mi_dependent mi_independent 
> #>      0.2780719      0.0000000
> ```
>
> So the mutual information of the independent coins is $0$ [bits](entropy.llms.md#def-bit), and that of the dependent pair is $0.278$ bits ([Theorem 9](#thm-mutual-information-nonnegative)).

> **NOTE:**
>
> **Corollary 1 (Conditioning reduces entropy)** For [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ and $Y$ with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy),
>
> $${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}. \tag{36}$$
>
> Equality holds exactly when $X$ and $Y$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-mutual-information-reduction),
>
> $${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{37}$$
>
> By [Theorem 9](#thm-mutual-information-nonnegative), the right side is nonnegative, and it is $0$ exactly when $X$ and $Y$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).

> **NOTE:**
>
> **Example 12 (Learning a noisy copy lowers the entropy)**  
>
> For the coin $X$ and noisy copy $Y$ in [Example 8](#exm-mutual-information-noisy-copy), the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$ is $1$ [bit](entropy.llms.md#def-bit). Given $X$, the variable $Y$ is a coin with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.8$ and $0.2$. The chunk computes the [conditional entropy](entropy.llms.md#def-conditional-entropy) from that coin.
>
> Show code
>
> ``` downlit
> h_y <- 1
> h_y_given_x <- -0.8 * log2(0.8) - 0.2 * log2(0.2)
> c(h_y = h_y, h_y_given_x = h_y_given_x)
> #>         h_y h_y_given_x 
> #>   1.0000000   0.7219281
> ```
>
> Here ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} = 0.722$ [bits](entropy.llms.md#def-bit), which is below ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} = 1$ bit ([Corollary 1](#cor-conditioning-reduces-entropy)).

> **NOTE:**
>
> **Exercise 2 (Learning a passenger class)**  
>
> R’s `Titanic` [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) count the people on board the *Titanic* by passenger class, and by whether they survived:
>
> Show code
>
> ``` downlit
> class_counts <- apply(Titanic, c("Class", "Survived"), sum)
> class_counts
> #>       Survived
> #> Class   No Yes
> #>   1st  122 203
> #>   2nd  167 118
> #>   3rd  528 178
> #>   Crew 673 212
> ```
>
> Let $X$ be the passenger class of one of these people, [chosen at random](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice). Let $Y$ be “yes” if that person survived, and “no” otherwise.
>
> For which passenger classes $x$ is ${\mathbb{H}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}$ larger than ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 2*.
>
> First class and second class.
>
> Show code
>
> ``` downlit
> yes_no_bits <- function(p) -p * log2(p) - (1 - p) * log2(1 - p)
> class_weight <- rowSums(class_counts) / sum(class_counts)
> class_survival <- class_counts[, "Yes"] / rowSums(class_counts)
> overall_survival <- sum(class_counts[, "Yes"]) / sum(class_counts)
> class_bits <- yes_no_bits(class_survival)
> overall_bits <- yes_no_bits(overall_survival)
> average_bits <- sum(class_weight * class_bits)
> survival_bits <- c(
>   class_bits,
>   overall = overall_bits, average = average_bits
> )
> round(survival_bits, 3)
> #>     1st     2nd     3rd    Crew overall average 
> #>   0.955   0.979   0.815   0.794   0.908   0.848
> ```
>
> Overall, 32% of the people survived. In first class 62% did, and in second class 41%. Both percentages are closer to 50%, so whether a person survived is harder to [predict](https://morrison-lab.github.io/pds/loss-risk.html#def-prediction) there ([Figure 3](#fig-titanic-class-entropy)).
>
> Show code
>
> ``` downlit
> old_par <- par(mar = c(4, 4, 1, 1))
> barplot(
>   class_bits,
>   ylim = c(0, 1),
>   las = 1,
>   col = "grey85",
>   xlab = "Class",
>   ylab = "Entropy of survival (bits)"
> )
> abline(h = overall_bits, lty = "dashed", lwd = 2)
> abline(h = average_bits, lty = "dotted", lwd = 2)
> par(old_par)
> ```
>
> [![Four bars. First class at about 0.95 bits and second class at about 0.98 bits rise above the dashed line at about 0.91 bits. Third class at about 0.81 bits and the crew at about 0.79 bits stay below the dashed line and below the dotted line at about 0.85 bits.](mutual-information_files/figure-html/fig-titanic-class-entropy-1.png)](mutual-information_files/figure-html/fig-titanic-class-entropy-1.png "Figure 3: The entropy of survival within each class. The dashed line is the entropy with the class unknown, and the dotted line is the conditional entropy given the class.")
>
> Figure 3: The entropy of survival within each class. The dashed line is the entropy with the class unknown, and the dotted line is the conditional entropy given the class.
>
> [Learning](#cor-conditioning-reduces-entropy) $X$ still cannot raise the entropy of $Y$ on average. That result is about the [conditional entropy](entropy.llms.md#def-conditional-entropy) ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$, which is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the four bars. Each bar has the fraction of people in its passenger class as its [weight](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight). The average is 0.848 [bits](entropy.llms.md#def-bit), below ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} \approx 0.908$ bits.

> **NOTE:**
>
> *Remark 2* (Mutual information as a divergence). Cover and Thomas ([2006, sec. 2.3](#ref-cover2006elements)) define [mutual information](#def-mutual-information) as the [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence) of the product of the [marginals](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal) of $(X, Y)$ from their [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution). [Theorem 6](#thm-mutual-information-kl) proves that mutual information defined this way equals ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$ ([Cover and Thomas 2006, sec. 2.4](#ref-cover2006elements)), and [Theorem 9](#thm-mutual-information-nonnegative) proves that ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \ge 0$ ([Cover and Thomas 2006, sec. 2.6](#ref-cover2006elements)). Learning $X$ never raises the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$ on average ([Corollary 1](#cor-conditioning-reduces-entropy)).

> **NOTE:**
>
> **Theorem 10 (Mutual information of a variable with itself)** For a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ with finite [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), the [mutual information](#def-mutual-information) of the variable with itself is its entropy:
>
> $${\mathbb{I}\mathopen{}\left(X ; X\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. \tag{38}$$

> **NOTE:**
>
> *Proof*. A known value of $X$ is certain:
>
> $$\mathbb{P}(X = x \mid X = x) = 1. \tag{39}$$
>
> The [conditional surprisal](entropy.llms.md#def-conditional-surprisal) of a certain value is zero. Its [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is the [entropy given one value](entropy.llms.md#def-entropy-given-value):
>
> $${\mathbb{H}\mathopen{}\left(X \mid X=x\right)\mathclose{}} = 0. \tag{40}$$
>
> The [average of the entropies given each value](entropy.llms.md#thm-conditional-entropy-average) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X \mid X\right)\mathclose{}}
> &= \sum_{x} \mathbb{P}(X=x) \, {\mathbb{H}\mathopen{}\left(X \mid X=x\right)\mathclose{}} \\
> &= 0.
> \end{aligned}
> \tag{41}$$
>
> [Mutual information is a reduction in entropy](#thm-mutual-information-reduction):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; X\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X \mid X\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.
> \end{aligned}
> \tag{42}$$

> **NOTE:**
>
> **Example 13 (A fair coin is fully informative about itself)**  
>
> Let $X$ be a fair coin toss. Its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $1$ [bit](entropy.llms.md#def-bit). Given $X$ itself, there is no uncertainty left, so ${\mathbb{H}\mathopen{}\left(X \mid X\right)\mathclose{}} = 0$. Hence ${\mathbb{I}\mathopen{}\left(X ; X\right)\mathclose{}} = 1 - 0 = 1$ bit ([Theorem 10](#thm-mutual-information-self)), the same as ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> **Definition 2 (Information gain)** A decision tree splits the points at a node into branches. The **information gain** of the split is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the labels at the node, minus the entropy of the labels in each branch, weighted by the share of the node’s points that branch holds ([Quinlan 1986](#ref-quinlan1986induction)).

> **NOTE:**
>
> *Remark 3* (Information gain is mutual information). Draw one point from the node of [Definition 2](#def-information-gain), and let $Y$ be its class and $X$ the branch it falls into. Then the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) at the node is ${\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}$, the weighted entropy left in the branches is ${\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}$, and the [information gain](#def-information-gain) is the [mutual information](#def-mutual-information) ${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}$.

> **NOTE:**
>
> **Exercise 3 (Information gain of a split)** A node holds $10$ red items and $10$ green items. Split A sends the items into two branches, as in [Table 1](#tbl-information-gain-split-a).
>
> | Branch | Red | Green |
> |:-------|----:|------:|
> | yes    | $4$ |   $0$ |
> | no     | $6$ |  $10$ |
>
> Table 1: The colors in each branch of split A.
>
> Find the [information gain](#def-information-gain) of split A in [bits](entropy.llms.md#def-bit).

> **NOTE:**
>
> *Solution 3*. Draw one item from the node, with every item equally likely. Let $Y$ be its color, and let $X$ be the branch it falls into. Half of the $20$ items are red:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{2} \log_2 \tfrac{1}{2} \\
> &= 1 \text{ bit}.
> \end{aligned}
> \tag{43}$$
>
> The “yes” branch holds one color only, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $0$. The “no” branch holds $6$ red and $10$ green items of $16$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X = \text{no}\right)\mathclose{}}
> &= -\tfrac{6}{16} \log_2 \tfrac{6}{16} - \tfrac{10}{16} \log_2 \tfrac{10}{16} \\
> &\approx 0.531 + 0.424 \\
> &\approx 0.954 \text{ bits}.
> \end{aligned}
> \tag{44}$$
>
> The “yes” branch holds $4$ of the $20$ items, and the “no” branch holds $16$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &\approx \tfrac{4}{20} \cdot 0 + \tfrac{16}{20} \cdot 0.954 \\
> &\approx 0.764 \text{ bits}.
> \end{aligned}
> \tag{45}$$
>
> The [information gain](#def-information-gain) is [the mutual information of the color and the branch](#rem-information-gain), which is [a reduction in entropy](#thm-mutual-information-reduction):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \\
> &\approx 1 - 0.764 \\
> &= 0.236 \text{ bits}.
> \end{aligned}
> \tag{46}$$

> **NOTE:**
>
> **Exercise 4 (Choosing between two splits)** Split B sends the $20$ items of [Exercise 3](#exr-information-gain) into two other branches, as in [Table 2](#tbl-information-gain-split-b).
>
> | Branch | Red | Green |
> |:-------|----:|------:|
> | yes    | $5$ |  $10$ |
> | no     | $5$ |   $0$ |
>
> Table 2: The colors in each branch of split B.
>
> Which split has the larger [information gain](#def-information-gain), A or B?

> **NOTE:**
>
> *Solution 4*. Let $Y$ be the color of an item drawn from the node, and let $X$ be the branch of split B it falls into. The “no” branch holds one color only, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $0$. The “yes” branch holds $5$ red and $10$ green items of $15$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X = \text{yes}\right)\mathclose{}}
> &= -\tfrac{1}{3} \log_2 \tfrac{1}{3} - \tfrac{2}{3} \log_2 \tfrac{2}{3} \\
> &\approx 0.528 + 0.390 \\
> &\approx 0.918 \text{ bits}.
> \end{aligned}
> \tag{47}$$
>
> The “yes” branch holds $15$ of the $20$ items, and the “no” branch holds $5$:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}}
> &\approx \tfrac{15}{20} \cdot 0.918 + \tfrac{5}{20} \cdot 0 \\
> &\approx 0.689 \text{ bits}.
> \end{aligned}
> \tag{48}$$
>
> The entropy at the node is still $1$ [bit](entropy.llms.md#def-bit), and the [information gain](#def-information-gain) is again [the mutual information of the color and the branch](#rem-information-gain):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Y \mid X\right)\mathclose{}} \\
> &\approx 1 - 0.689 \\
> &= 0.311 \text{ bits}.
> \end{aligned}
> \tag{49}$$
>
> Split A gives only $0.236$ bits by [Equation 46](#eq-sol-information-gain-4), so split B has the larger information gain. Each split has one branch of a single color, so the comparison depends on the mixed branches. The mixed branch of split B has less entropy than the mixed branch of split A, and it holds fewer of the items.

# 2 Questions and answers

> **NOTE:**
>
> **Definition 3 (Question)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $\mathcal{X}$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of its [values](https://morrison-lab.github.io/pds/random-variables.html#def-realization) with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). A **question** about $X$ is a [collection](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection) of nonempty, [disjoint](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive) [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $\mathcal{X}$ whose [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\mathcal{X}$.

> **NOTE:**
>
> **Definition 4 (Possible answer)** A **possible answer** to a [question](#def-question) about $X$ is one of the [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $\mathcal{X}$, as in [Definition 3](#def-question), that make up the question.

> **NOTE:**
>
> *Remark 4* (A question partitions the sample space). The [events](https://morrison-lab.github.io/pds/probability-basics.html#def-event) $\{X \in C\}$, one for each [possible answer](#def-possible-answer) $C$ to a [question](#def-question) about $X$, are [disjoint](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive), and together they hold every [outcome](https://morrison-lab.github.io/pds/probability-basics.html#def-experiment-outcome) at which $X$ takes a value in $\mathcal{X}$, an event of [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$. So, apart from an event of probability $0$, they form a [partition of the sample space](https://morrison-lab.github.io/pds/probability-basics.html#def-partition).

> **NOTE:**
>
> **Definition 5 (Answer)** For a [question](#def-question) about $X$, write $a(x)$ for the [possible answer](#def-possible-answer) that holds the value $x$. The **answer** to the question is the [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable)
>
> $$A \stackrel{\text{def}}{=}a(X). \tag{50}$$

> **NOTE:**
>
> **Definition 6 (Polar question, yes-no question)** A **polar question**, or **yes-no question**, about $X$ is a [question](#def-question) with exactly two [possible answers](#def-possible-answer): the values of $X$ for which some statement holds, labeled “yes”, and the values for which it fails, labeled “no”.

> **NOTE:**
>
> **Example 14 (Is the number at least 32?)**  
>
> Let $X$ be [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on the [integers](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $0, 1, \ldots, 63$, so that $\mathcal{X}= \{0, 1, \ldots, 63\}$. The question “Is $X \ge 32$?” has two [possible answers](#def-possible-answer):
>
> - “yes”, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $\{32, 33, \ldots, 63\}$;
> - “no”, the set $\{0, 1, \ldots, 31\}$.
>
> These two sets are nonempty and [disjoint](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive), and their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) is $\mathcal{X}$, so they form a [question](#def-question), and a [polar question](#def-polar-question). If $X = 35$, the [answer](#def-answer) is $a(35) = \{32, 33, \ldots, 63\}$, that is, “yes”.

> **NOTE:**
>
> **Example 15 (Overlapping sets do not form a question)**  
>
> Let $X$ be as in [Example 14](#exm-question). The two [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $\{0, 1, \ldots, 40\}$ and $\{32, 33, \ldots, 63\}$ cover $\mathcal{X}$, but both hold the values $32, 33, \ldots, 40$. They are not [disjoint](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive), so they do not form a [question](#def-question), and neither set is a [possible answer](#def-possible-answer) of a question made from these two sets. When $X = 35$, both sets hold the value of $X$, so no single set is its answer.

> **NOTE:**
>
> **Example 16 (A question with four possible answers is not polar)**  
>
> Let $X$ be as in [Example 14](#exm-question). The question “What is the remainder of $X$ divided by $4$?” has four [possible answers](#def-possible-answer), one for each remainder $r \in \{0, 1, 2, 3\}$: the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $x \in \mathcal{X}$ whose remainder is $r$. These four sets form a [question](#def-question), but not a [polar question](#def-polar-question), which has exactly two possible answers.

> **NOTE:**
>
> *Remark 5* (Questions as sets of replies in semantics). Hamblin ([1973](#ref-hamblin1973questions)) took a question in natural language to denote the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of propositions that count as its replies, so that a question “sets up a choice-situation between a set of propositions”. Hamblin’s account does not require those propositions to exclude one another. Groenendijk and Stokhof ([1984](#ref-groenendijk1984studies)) took a question’s replies to be [mutually exclusive](https://morrison-lab.github.io/pds/probability-basics.html#def-mutually-exclusive) and to cover every possibility, so that a question [partitions](https://morrison-lab.github.io/pds/probability-basics.html#def-partition) the possibilities. [Definition 3](#def-question) follows Groenendijk and Stokhof: the [possible answers](#def-possible-answer) to a [question](#def-question) partition $\mathcal{X}$.

> **NOTE:**
>
> *Remark 6* (Kinds of questions in grammar). Huddleston ([1994](#ref-huddleston1994contrast)) sorts questions into three kinds, by how each kind defines the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of its replies:
>
> - A [polar question](#def-polar-question), such as “Is it raining?”, has the two replies yes and no.
> - An *alternative question*, such as “Is it red or green?”, has one reply for each alternative it lists.
> - A *variable question*, such as “Who called?”, has one reply for each value of a variable, here the person who called. In English a variable question usually contains an interrogative word, such as *who*, *what*, *which*, *where*, *when*, *why*, or *how*, so it is often called a *wh-question*.
>
> Each kind is a [question](#def-question) with a different number of [possible answers](#def-possible-answer): two for a polar question, one per listed alternative for an alternative question, and one per value of the variable for a variable question, which can be many. Huddleston ([1994](#ref-huddleston1994contrast)) also separates these kinds of question from the *interrogative* clause, a grammatical form. The two need not match: a declarative clause said with rising intonation, such as “You’re leaving?”, asks a polar question.

> **NOTE:**
>
> **Theorem 11 (The information in an answer is its entropy)** Let $X$ be a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv), and let $A$ be the [answer](#def-answer) to a [question](#def-question) about $X$. If $X$ and $A$ have finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy), then the [mutual information](#def-mutual-information) between $X$ and the answer is the entropy of the answer:
>
> $${\mathbb{I}\mathopen{}\left(X ; A\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(A\right)\mathclose{}}. \tag{51}$$

> **NOTE:**
>
> *Proof*. Any [answer](#def-answer) is a function $A = a(X)$, so the value of $X$ makes it certain:
>
> $$\mathbb{P}(A = a(x) \mid X = x) = 1. \tag{52}$$
>
> The [conditional surprisal](entropy.llms.md#def-conditional-surprisal) of a certain value is zero. Its [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) is the [entropy given one value](entropy.llms.md#def-entropy-given-value):
>
> $${\mathbb{H}\mathopen{}\left(A \mid X=x\right)\mathclose{}} = 0. \tag{53}$$
>
> The [average of the entropies given each value](entropy.llms.md#thm-conditional-entropy-average) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(A \mid X\right)\mathclose{}}
> &= \sum_{x} p(x) \, {\mathbb{H}\mathopen{}\left(A \mid X=x\right)\mathclose{}} \\
> &= 0,
> \end{aligned}
> \tag{54}$$
>
> where $p(x) \stackrel{\text{def}}{=}\mathbb{P}(X=x)$. [Mutual information is a reduction in entropy](#thm-mutual-information-reduction):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; A\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(A\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(A \mid X\right)\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(A\right)\mathclose{}}.
> \end{aligned}
> \tag{55}$$

> **NOTE:**
>
> **Example 17 (Two polar questions about the same number)**  
>
> Let $X$ be as in [Example 14](#exm-question), let $A$ be the [answer](#def-answer) to each of the two questions below in turn, and use base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm).
>
> - **“Is** $X \ge 32$?” Each [possible answer](#def-possible-answer) has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $32/64 = 1/2$, so its [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) is $1$ [bit](entropy.llms.md#def-bit), and the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the answer, its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) surprisal, is $1$ bit. By [Theorem 11](#thm-answer-information), the answer carries ${\mathbb{I}\mathopen{}\left(X ; A\right)\mathclose{}} = 1$ bit about $X$.
>
> - **“Is** $X = 0$?” The possible answer “yes” has probability $1/64$ and the possible answer “no” has probability $63/64$, so the entropy of the answer is
>
>   $$\begin{aligned}
>   {\mathbb{H}\mathopen{}\left(A\right)\mathclose{}}
>   &= -\tfrac{1}{64} \log_2 \tfrac{1}{64} - \tfrac{63}{64} \log_2 \tfrac{63}{64} \\
>   &\approx 0.094 + 0.022 \\
>   &\approx 0.116 \text{ bits}.
>   \end{aligned}
>   \tag{56}$$
>
>   By [Theorem 11](#thm-answer-information), the answer carries about $0.116$ bits about $X$.
>
> The reply “yes” to “Is $X = 0$?” is worth $6$ bits, but it is rare, so on average asking “Is $X = 0$?” gains far less than the $1$ bit from “Is $X \ge 32$?”.

> **NOTE:**
>
> **Corollary 2 (An answer carries at most the logarithm of the number of possible answers)** Let $A$ be the [answer](#def-answer) to a [question](#def-question) with [finitely many](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) [possible answers](#def-possible-answer), $k$ of them, about a [discrete random variable](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) $X$ with finite [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy). With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), the [mutual information](#def-mutual-information) between $X$ and the answer is at most $\log_2 k$ [bits](entropy.llms.md#def-bit):
>
> $${\mathbb{I}\mathopen{}\left(X ; A\right)\mathclose{}} \le \log_2 k, \tag{57}$$
>
> with equality exactly when the $k$ possible answers are equally likely. For a [polar question](#def-polar-question), $k = 2$, so the answer carries at most $1$ bit about $X$.

> **NOTE:**
>
> *Proof*. Each [possible answer](#def-possible-answer) is a nonempty [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values of $X$ with positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), so the answer $A$ has exactly $k$ values with positive probability, and its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is finite. By [Theorem 11](#thm-answer-information) and then [Theorem 8](#thm-entropy-at-most-log-values),
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; A\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(A\right)\mathclose{}} \\
> &\le \log_2 k,
> \end{aligned}
> \tag{58}$$
>
> with equality exactly when $A$ is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on its $k$ values. A [polar question](#def-polar-question) has $k = 2$ possible answers, and $\log_2 2 = 1$.

> **NOTE:**
>
> **Example 18 (The game of sixty-three)**  
>
> In the game of twenty questions, one player thinks of an object, and the other identifies it by asking [polar questions](#def-polar-question). MacKay ([2003, 70](#ref-mackay2003information)) simplifies the game to “sixty-three”: find an [integer](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-integers) $X$ between $0$ and $63$, each equally likely, using polar questions. Six questions suffice:
>
> 1.  Is $X \ge 32$?
> 2.  Is the remainder of $X$ divided by $32$ at least $16$?
> 3.  Is the remainder of $X$ divided by $16$ at least $8$?
> 4.  Is the remainder of $X$ divided by $8$ at least $4$?
> 5.  Is the remainder of $X$ divided by $4$ at least $2$?
> 6.  Is $X$ odd?
>
> Reading “yes” as $1$ and “no” as $0$, the six [answers](#def-answer) spell the binary expansion of $X$: $X = 35$ gives $100011$. Given the answers so far, each next question splits the values still possible into two equal halves, so each answer has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$ and carries $1$ [bit](entropy.llms.md#def-bit), the most that [Corollary 2](#cor-question-information-bound) allows for a polar question. The six answers carry $6$ bits in all, which is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log_2 64 = 6$ bits. No strategy can be sure to finish in fewer than six polar questions: five polar questions have at most $2^5 = 32$ combinations of answers, too few to tell $64$ values apart.
>
> The single [variable question](#rem-question-types) “What is $X$?” has $64$ equally likely [possible answers](#def-possible-answer), so by [Corollary 2](#cor-question-information-bound) its answer carries all $\log_2 64 = 6$ bits at once.

> **NOTE:**
>
> **Exercise 5 (The best first weighing of twelve coins)**  
>
> Eleven of twelve coins weigh the same. The other coin is either heavier or lighter. Let $X$ say which coin it is, and whether it is heavy or light. The $24$ values of $X$ are equally likely.
>
> A balance compares two groups of coins. Its answer is “left is heavier”, “right is heavier”, or “equal”. Put $k$ coins on each side, for a whole number $k$ from $1$ to $6$. The puzzle is exercise 4.1 of MacKay ([2003](#ref-mackay2003information)).
>
> Which $k$ makes the [mutual information](#def-mutual-information) of $X$ and the [answer](#def-answer) largest?

> **NOTE:**
>
> *Solution 5*.
>
> With $k$ coins on each side, the left side is heavier for $2k$ of the $24$ values of $X$: a heavy coin among the $k$ on the left, or a light coin among the $k$ on the right. The right side is heavier for another $2k$ values. The two sides are equal for the values that name one of the other $12 - 2k$ coins. The three [possible answers](#def-possible-answer) therefore have the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)
>
> $$\frac{2k}{24} = \frac{k}{12},
> \qquad
> \frac{k}{12},
> \qquad
> \frac{12 - 2k}{12}.
> \tag{59}$$
>
> [An answer with three possible values carries at most](#cor-question-information-bound) $\log_2 3 \approx 1.585$ [bits](entropy.llms.md#def-bit). It carries that much only if the three are equally likely. The equation $k = 12 - 2k$ gives $k = 4$.
>
> [Figure 4](#fig-first-weighing) shows the [mutual information](#def-mutual-information) for every $k$. With six coins on each side, no coin is left out. The two sides are then never equal. The answer has two possible values, and it carries only $1$ bit.
>
> Show code
>
> ``` downlit
> coins_per_side <- 1:6
> weighing_bits <- function(k) {
>   p <- c(k, k, 12 - 2 * k) / 12
>   p <- p[p > 0]
>   -sum(p * log2(p))
> }
> bits_by_side <- vapply(coins_per_side, weighing_bits, numeric(1))
> old_par <- par(mar = c(4, 4, 1, 1))
> plot(
>   coins_per_side,
>   bits_by_side,
>   type = "b",
>   pch = 19,
>   las = 1,
>   ylim = c(0, 1.7),
>   xlab = "Coins on each side",
>   ylab = "Mutual information (bits)"
> )
> abline(h = log2(3), lty = "dashed")
> par(old_par)
> ```
>
> [![Six points, for 1 to 6 coins on each side. The mutual information rises from about 0.82 bits at 1 coin to the dashed line at about 1.58 bits at 4 coins, and falls to 1 bit at 6 coins.](mutual-information_files/figure-html/fig-first-weighing-1.png)](mutual-information_files/figure-html/fig-first-weighing-1.png "Figure 4: The mutual information of the odd coin and the answer of the first weighing. The dashed line is the most that three possible answers can carry.")
>
> Figure 4: The mutual information of the odd coin and the answer of the first weighing. The dashed line is the most that three possible answers can carry.

> **NOTE:**
>
> **Exercise 6 (Two weighings of twelve coins)**  
>
> Take the coins and the balance of [Exercise 5](#exr-first-weighing). The second weighing may depend on the result of the first.
>
> Show that two weighings cannot always identify $X$.

> **NOTE:**
>
> *Solution 6*.
>
> Two weighings give a [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of results. There are at most $3 \cdot 3 = 9$ possible pairs. The pair is therefore the [answer](#def-answer) to a [question](#def-question) about $X$ with at most nine [possible answers](#def-possible-answer). [It carries at most](#cor-question-information-bound)
>
> $$\log_2 9 \approx 3.17 \text{ bits}. \tag{60}$$
>
> Identifying $X$ takes all of its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), $\log_2 24 \approx 4.58$ [bits](entropy.llms.md#def-bit).
>
> Three weighings have at most $27$ possible results. They can carry up to $\log_2 27 \approx 4.75$ bits, so the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) does not rule three out. Three are in fact enough ([MacKay 2003, fig. 4.2](#ref-mackay2003information)).

# Further reading

> **NOTE:**
>
> - Duchi ([2026, sec. 2.1.1](#ref-duchi2026information)): [mutual information](mutual-information.llms.md#def-mutual-information), defined as the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence) between a [joint distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-joint-distribution) and the product of its [marginal distributions](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal). A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Cover and Thomas ([2006, chap. 2](#ref-cover2006elements)): [mutual information](mutual-information.llms.md#def-mutual-information) and its links to [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and the [divergence](https://morrison-lab.github.io/pds/cross-entropy.html#def-kl-divergence).
> - MacKay ([2003, sec. 8.1](#ref-mackay2003information)): [mutual information](mutual-information.llms.md#def-mutual-information), with a bar diagram of the parts of an [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Groenendijk, Jeroen, and Martin Stokhof. 1984. “Studies on the Semantics of Questions and the Pragmatics of Answers.” PhD thesis, University of Amsterdam.

Hamblin, C. L. 1973. “Questions in Montague English.” *Foundations of Language* 10 (1): 41–53. <https://www.jstor.org/stable/25000703>.

Huddleston, Rodney. 1994. “The Contrast Between Interrogatives and Questions.” *Journal of Linguistics* 30 (2): 411–39. <https://doi.org/10.1017/S0022226700016704>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Quinlan, J. R. 1986. “Induction of Decision Trees.” *Machine Learning* 1 (1): 81–106. <https://doi.org/10.1007/BF00116251>.

Snee, Ronald D. 1974. “Graphical Display of Two-Way Contingency Tables.” *The American Statistician* 28 (1): 9–12. <https://doi.org/10.1080/00031305.1974.10479053>.

Back to top
