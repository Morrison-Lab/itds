# Minimum description length

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 20:04:47 (PST)

A model that fits the data well gives the data a short [code](source-coding.llms.md#def-code), but a model that is itself long to describe costs [bits](entropy.llms.md#def-bit) of its own. This page counts both costs in bits, and chooses the model that makes the sum shortest.

## 1 Description length

> **NOTE:**
>
> **Definition 1 (Two-part description length)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be data, and let $p_1, \ldots, p_m$ be models, each of which gives $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_j(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$. Let a [prefix code](huffman-codes.llms.md#def-prefix-code) on the models give each model $p_j$ a codeword of ${\ell\mathopen{}\left(p_j\right)\mathclose{}}$ [bits](entropy.llms.md#def-bit).
>
> The **two-part description length** of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ under a model $p_j$ is
>
> $${\ell\mathopen{}\left(p_j\right)\mathclose{}} + {\mathbb{s}_{p_j}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}. \tag{1}$$
>
> A [code](source-coding.llms.md#def-code) that states the model first and then the data is called a two-part code ([Wikipedia contributors 2026](#ref-wikipedia_minimum_description_length)). The first part is the length of the codeword that names the model. The second part is the [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) $\log_2 \frac{1}{p_j(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ under the model, which is the length in bits of a code for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ built from the model.

> **NOTE:**
>
> **Example 1 (The two-part description lengths of coin flips)** A coin is flipped $100$ times, and it lands heads $70$ times. The chunk below follows [Definition 1](#def-two-part-description-length) with nine models, the [Bernoulli](https://morrison-lab.github.io/pds/random-variables.html#def-bernoulli) models with the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $0.1, 0.2, \ldots, 0.9$. It gives each model a codeword of the same length, and it prints the two parts and their sum for each model.
>
> Show code
>
> ``` downlit
> n_flips <- 100
> n_heads <- 70
> success_prob <- seq(0.1, 0.9, by = 0.1)
> model_bits <- log2(length(success_prob))
> heads_bits <- n_heads * log2(success_prob)
> tails_bits <- (n_flips - n_heads) * log2(1 - success_prob)
> data_bits <- -(heads_bits + tails_bits)
> total_bits <- model_bits + data_bits
> data.frame(success_prob, model_bits, data_bits, total_bits)
> ```
>
> Each model takes $3.17$ [bits](entropy.llms.md#def-bit) to name, because nine equally long codewords need $\log_2 9$ bits. The data part is smallest, at $88.1$ bits, for the model with probability of heads $0.7$.
>
> [Figure 1](#fig-two-part-description-length) stacks the two parts for each model.
>
> Show code
>
> ``` downlit
> part_bits <- rbind(rep(model_bits, length(success_prob)), data_bits)
> part_colors <- c("#E69F00", "#0072B2")
> old_par <- par(mar = c(4, 5, 2.5, 1), las = 1)
> barplot(
>   height = part_bits,
>   names.arg = success_prob,
>   col = part_colors,
>   border = NA,
>   ylim = c(0, 250),
>   xlab = "Model's probability of heads",
>   ylab = "Description length (bits)"
> )
> legend(
>   x = "top",
>   inset = c(0, -0.16),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   border = NA,
>   fill = part_colors,
>   legend = c("naming the model", "data under the model")
> )
> par(old_par)
> ```
>
> [![Stacked bar chart of description length in bits for nine models of a coin, with probability of heads from 0.1 to 0.9. The part that names the model is the same thin slice, about 3 bits, at the bottom of every bar. The part for the data falls from about 237 bits at 0.1 to about 88 bits at 0.7, then rises to about 110 bits at 0.9.](minimum-description-length_files/figure-html/two-part-description-length-bars-1.svg)](minimum-description-length_files/figure-html/two-part-description-length-bars-1.svg "Figure 1: Two-part description lengths of 70 heads in 100 flips, for nine models.")
>
> Figure 1: [Two-part description lengths](#def-two-part-description-length) of $70$ heads in $100$ flips, for nine models.

> **NOTE:**
>
> **Definition 2 (Minimum description length principle)** Given data $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and models $p_1, \ldots, p_m$, the **minimum description length principle** chooses the model with the smallest [two-part description length](#def-two-part-description-length) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. The models may have codewords of different lengths.

> **NOTE:**
>
> **Example 2 (The minimum description length model for coin flips)**  
>
> The chunk below applies [Definition 2](#def-minimum-description-length) to the [two-part description lengths](#def-two-part-description-length) of [Example 1](#exm-two-part-description-length). It prints the model with the smallest two-part description length, and it prints the length of writing the $100$ flips, with $70$ heads, out as plain heads and tails.
>
> Show code
>
> ``` downlit
> chosen <- which.min(total_bits)
> success_prob[chosen]
> #> [1] 0.7
> total_bits[chosen]
> #> [1] 91.29901
> n_flips
> #> [1] 100
> ```
>
> The principle chooses the model with the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $0.7$, with a two-part length of $91.3$ [bits](entropy.llms.md#def-bit). The two-part length is shorter than the $100$ bits of the flips themselves, because the flips are far from fair.

> **NOTE:**
>
> **Theorem 1 (Minimum description length and maximum likelihood)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be data, and let $p_1, \ldots, p_m$ be models that give $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ the [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $p_j(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > 0$, with the same [codeword length](source-coding.llms.md#def-code) ${\ell\mathopen{}\left(p_j\right)\mathclose{}} = \ell_0$ for every model. Then a model has the smallest [two-part description length](#def-two-part-description-length) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ exactly when it is a [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) of the model given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$.

> **NOTE:**
>
> *Proof*. Every model has the first part $\ell_0$, so the models differ only in the second part ${\mathbb{s}_{p_j}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}$. The [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) $\log_2 \frac{1}{u}$ decreases as the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $u$ increases. So the second part is smallest for the model with the largest $p_j(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$, which is a [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle).

> **NOTE:**
>
> **Example 3 (Equal codeword lengths for the coin flips)**  
>
> The $9$ models of [Example 1](#exm-two-part-description-length) have codewords of equal length, so [Theorem 1](#thm-minimum-description-length-maximum-likelihood) applies to the data of $70$ heads in $100$ flips. The chunk below compares the model with the shortest [two-part description length](#def-two-part-description-length) to the model that gives the flips the highest [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).
>
> Show code
>
> ``` downlit
> likelihood <- success_prob^n_heads * (1 - success_prob)^(n_flips - n_heads)
> success_prob[which.max(likelihood)]
> #> [1] 0.7
> success_prob[which.min(total_bits)]
> #> [1] 0.7
> ```
>
> Both models have the probability of heads $0.7$, as the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) says.

> **NOTE:**
>
> *Remark 1* (Where the minimum description length principle comes from). Cover and Thomas ([2006, sec. 14.13](#ref-cover2006elements)) state the principle as the choice of the model such that the model’s length plus the length of the data given the model is as short as possible. They give the model’s length as its Kolmogorov complexity, not as the length of a codeword from a [prefix code](huffman-codes.llms.md#def-prefix-code).

## 2 Exercises

> **NOTE:**
>
> **Exercise 1 (A run of heads)** A coin has two models. The fair coin has a codeword of $1$ [bit](entropy.llms.md#def-bit), and a coin that lands heads with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.9$ has a codeword of $3$ bits. Every flip so far has landed heads.
>
> After how many flips does the [minimum description length principle](#def-minimum-description-length) first choose the second model?

> **NOTE:**
>
> *Solution 1*. The [minimum description length principle](#def-minimum-description-length) first chooses the second model after three flips. After $n$ heads, the [two-part description lengths](#def-two-part-description-length) in [bits](entropy.llms.md#def-bit) are
>
> $$\begin{aligned}
> \text{fair coin}: \quad & 1 + n \log_2 2 = 1 + n, \\
> \text{second model}: \quad & 3 + n \log_2 \frac{1}{0.9} \approx 3 + 0.152 \, n.
> \end{aligned}
> \tag{2}$$
>
> The second is smaller when $1 + n > 3 + 0.152 \, n$, that is, when $n > 2 / 0.848 \approx 2.36$. After two heads the lengths are $3$ and about $3.30$ bits, so the principle keeps the fair coin. After three they are $4$ and about $3.46$ bits, so it chooses the second model.

> **NOTE:**
>
> **Exercise 2 (The longest codeword that a better model can have)** A coin lands heads in $16$ of $20$ flips. The fair coin has a [codeword](source-coding.llms.md#def-code) of $1$ [bit](entropy.llms.md#def-bit). A second model has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads $0.8$.
>
> At most how many bits can the codeword of the second model have if the [minimum description length principle](#def-minimum-description-length) chooses this model?

> **NOTE:**
>
> *Solution 2*.
>
> The [codeword](source-coding.llms.md#def-code) can have at most $6$ [bits](entropy.llms.md#def-bit). Let the codeword of the second model have $\ell$ bits. The [two-part description lengths](#def-two-part-description-length) in bits are
>
> $$\begin{aligned}
> \text{fair coin}: \quad & 1 + 20 \log_2 2 = 21, \\
> \text{second model}: \quad & \ell + 16 \log_2 \frac{1}{0.8} + 4 \log_2 \frac{1}{0.2} \approx \ell + 14.44.
> \end{aligned}
> \tag{3}$$
>
> The [principle](#def-minimum-description-length) chooses the second model when $\ell + 14.44 < 21$, and this [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is the same as $\ell < 6.56$. The number of bits is an [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers), so it is at most $6$.
>
> The second model describes the flips with about $5.56$ fewer bits than the fair coin does, and its own codeword may use up to that many more bits than the codeword of the fair coin.

## Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 14](#ref-cover2006elements)): the shortest description of a message, and [minimum description length](minimum-description-length.llms.md#def-minimum-description-length).
> - MacKay ([2003, sec. 28.3](#ref-mackay2003information)): [minimum description length](minimum-description-length.llms.md#def-minimum-description-length) and its link to Bayesian model comparison.

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Wikipedia contributors. 2026. *Minimum Description Length — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Minimum_description_length>.

Back to top
