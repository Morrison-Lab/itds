# Gaussian channels

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 10:00:16 (PST)

A radio, a wire, and a measuring instrument all send numbers, and each adds some [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise). If the numbers could be as large as we like, widely spaced values would get through almost any noise. When their size is restricted, the noise decides how many [bits](entropy.llms.md#def-bit) get through.

# 1 Adding noise to a number

> **NOTE:**
>
> **Definition 1 (Gaussian channel)**  
>
> A **Gaussian channel** adds [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) to a number. At each use, its output $Y$ is the sum of its [input](channel-capacity.llms.md#def-channel) $X$ and the noise $Z$:
>
> $$Y \stackrel{\text{def}}{=}X + Z. \tag{1}$$
>
> The noise has [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and positive [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$, and it is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the input and of the noise at other uses ([Cover and Thomas 2006, chap. 9](#ref-cover2006elements)).

> **NOTE:**
>
> **Definition 2 (Power limit)**  
>
> A **power limit** on a [Gaussian channel](#def-gaussian-channel) is a positive number $P$ that the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [input](#def-gaussian-channel) cannot exceed:
>
> $${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} \le P. \tag{2}$$

> **NOTE:**
>
> **Example 1 (Two voltages in noise)** A wire carries a [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) binary digit as one of two voltages. The digit $1$ is sent as the voltage $1$, and the digit $0$ as the voltage $-1$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the voltage is always $1$, so a [power limit](#def-power-limit) of $1$ allows both. The wire adds [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [noise](#def-gaussian-channel) with [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2= 1$. [Figure 1](#fig-gaussian-channel) shows the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of the output for each voltage, and overall.
>
> Show code
>
> ``` downlit
> outputs <- seq(-5, 5, length.out = 1001)
> given_low <- dnorm(outputs, mean = -1)
> given_high <- dnorm(outputs, mean = 1)
> overall <- (given_low + given_high) / 2
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = outputs,
>   y = overall,
>   type = "l",
>   lwd = 2.5,
>   ylim = c(0, 0.5),
>   bty = "l",
>   xlab = "Output",
>   ylab = "Density"
> )
> lines(x = outputs, y = given_low, lwd = 2, lty = 2, col = "#0072B2")
> lines(x = outputs, y = given_high, lwd = 2, lty = 3, col = "#D55E00")
> legend(
>   x = "topright",
>   bty = "n",
>   lwd = 2,
>   lty = c(2, 3, 1),
>   col = c("#0072B2", "#D55E00", "black"),
>   legend = c("input -1", "input 1", "overall")
> )
> par(old_par)
> ```
>
> [![Three density curves against the output, from minus 5 to 5. A blue dashed bell is centered at minus 1, and an orange dotted bell is centered at 1. The two bells overlap a great deal. A black solid curve, the average of the two bells, is lower and wider, with a flat top around 0.](gaussian-channel_files/figure-html/gaussian-channel-1.svg)](gaussian-channel_files/figure-html/gaussian-channel-1.svg "Figure 1: The density of the output for each voltage, and the overall density.")
>
> Figure 1: The [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of the output for each voltage, and the overall density.
>
> The two bells overlap, so an output near $0$ says little about the digit.

> **NOTE:**
>
> **Definition 3 (Signal-to-noise ratio)**  
>
> The **signal-to-noise ratio** of a [Gaussian channel](#def-gaussian-channel) is its [power limit](#def-power-limit) $P$ divided by the [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2$ of its [noise](#def-gaussian-channel):
>
> $$\text{signal-to-noise ratio} \stackrel{\text{def}}{=}\frac{P}{\sigma^2}. \tag{3}$$

> **NOTE:**
>
> **Example 2 (Changing the units leaves the ratio alone)**  
>
> A [Gaussian channel](#def-gaussian-channel) with [power limit](#def-power-limit) $P = 12$ and [noise](#def-gaussian-channel) [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $\sigma^2= 4$ has [signal-to-noise ratio](#def-signal-to-noise-ratio) $3$. Measure the voltages in units half as large. Every number doubles, so $P$ becomes $48$ and $\sigma^2$ becomes $16$, and the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) is still $3$.

# 2 Information through the noise

> **NOTE:**
>
> **Definition 4 (Information through a Gaussian channel)**  
>
> Let $X$ be an [input](#def-gaussian-channel) of a [Gaussian channel](#def-gaussian-channel) and $Y$ its output. Let $g$ be the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) of the [noise](#def-gaussian-channel). The output has a density too, $f_Y(y) = {\mathbb{E}\mathopen{}\left[g(y - X)\right]\mathclose{}}$. The **information** that the channel carries is the [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) of the density of the output given the input to its overall density:
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\log_2 \frac{g(Y - X)}{f_Y(Y)}\right]\mathclose{}}. \tag{4}$$
>
> It is the [mutual information](mutual-information.llms.md#def-mutual-information) of a [discrete memoryless channel](channel-capacity.llms.md#def-channel) in the form of a [mean information density](random-codes.llms.md#prp-mean-information-density), with densities in place of [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).

> **NOTE:**
>
> **Example 3 (The information in two voltages)**  
>
> Show code
>
> ``` downlit
> # bits that an input of +1 or -1 carries through noise with sd noise_sd
> voltage_information <- function(noise_sd) {
>   log_ratio <- function(noise) {
>     # log2 of the density given input 1, over the average of the two densities
>     1 - log2(1 + exp(-2 * (1 + noise) / noise_sd^2))
>   }
>   integrand <- function(noise) dnorm(noise, sd = noise_sd) * log_ratio(noise)
>   limit <- 8 * noise_sd
>   result <- integrate(integrand, lower = -limit, upper = limit)
>   result$value
> }
> two_voltages <- voltage_information(noise_sd = 1)
> round(two_voltages, 3)
> #> [1] 0.486
> ```
>
> In [Example 1](#exm-gaussian-channel), the [information](#def-gaussian-channel-information) is an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) with no simple formula, and the R chunk computes it numerically. The digit carries $1$ [bit](entropy.llms.md#def-bit), and about 0.486 bits of it get through the [noise](#def-gaussian-channel) at each use.

> **NOTE:**
>
> **Proposition 1 (The information is the entropy of the output minus the entropy of the noise)**  
>
> Let $X$ be an [input](#def-gaussian-channel) of a [Gaussian channel](#def-gaussian-channel) that meets a [power limit](#def-power-limit), and $Y$ its output. The [information](#def-gaussian-channel-information) is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the output minus the entropy of the [noise](#def-gaussian-channel), in [bits](entropy.llms.md#def-bit):
>
> $${\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}}. \tag{5}$$

> **NOTE:**
>
> *Proof*. By [Definition 1](#def-gaussian-channel), $Y - X$ is the [noise](#def-gaussian-channel) $Z$. Split the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient):
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\log_2 g(Z) - \log_2 f_Y(Y)\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[-\log_2 f_Y(Y)\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[-\log_2 g(Z)\right]\mathclose{}} \\
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}}.
> \end{aligned}
> \tag{6}$$
>
> The second line needs both [expectations](https://morrison-lab.github.io/pds/expectation.html#def-expectation) to be finite. The one for $Z$ is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of a [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) variable, which is finite. For the other, the [density](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) $f_Y$ is an average of values of $g$, so it is never above the largest value of $g$, and $-\log_2 f_Y(Y)$ is never below some constant. It is not too large either. Choose $m$ so that $\mathopen{}\left|X\right|\mathclose{}$ is at most $m$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1/2$. The noise density $g$ falls as we move away from $0$, so
>
> $$f_Y(y) \ge \frac{1}{2} \, g\mathopen{}\left(\mathopen{}\left|y\right|\mathclose{} + m\right)\mathclose{}. \tag{7}$$
>
> So $-\log_2 f_Y(Y)$ is at most a constant plus a multiple of $\mathopen{}\left(\mathopen{}\left|Y\right|\mathclose{} + m\right)\mathclose{}^2$, and that [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has a finite expectation because ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}}$ are finite.

> **NOTE:**
>
> **Example 4 (The two entropies for two voltages)**  
>
> Show code
>
> ``` downlit
> output_density <- function(output) {
>   (dnorm(output, mean = -1) + dnorm(output, mean = 1)) / 2
> }
> surprisal_density <- function(output) {
>   -output_density(output) * log2(output_density(output))
> }
> output_integral <- integrate(surprisal_density, lower = -9, upper = 9)
> entropies <- c(
>   output = output_integral$value,
>   noise = log2(2 * pi * exp(1)) / 2
> )
> round(entropies, 3)
> #> output  noise 
> #>  2.533  2.047
> ```
>
> In [Example 1](#exm-gaussian-channel), the [noise](#def-gaussian-channel) is [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) with [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$, so its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $\frac{1}{2} \log_2 \mathopen{}\left(2 \pi\text{e}\right)\mathclose{} \approx 2.047$ [bits](entropy.llms.md#def-bit). The entropy of the output is about 2.533 bits. The difference is about 0.486 bits, the [information](#def-gaussian-channel-information) found in [Example 3](#exm-two-voltages-information).

# 3 The most that gets through

> **NOTE:**
>
> **Definition 5 (Capacity of a Gaussian channel)**  
>
> The **capacity** of a [Gaussian channel](#def-gaussian-channel) is the largest [information](#def-gaussian-channel-information) that any [input](#def-gaussian-channel) within the [power limit](#def-power-limit) gives:
>
> $$C \stackrel{\text{def}}{=}\max_{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} \le P} {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}. \tag{8}$$
>
> It is measured in [bits](entropy.llms.md#def-bit) per channel use, like the [capacity of a discrete channel](channel-capacity.llms.md#def-channel-capacity). An input with a [Gaussian density](https://morrison-lab.github.io/pds/random-variables.html#def-normal) attains the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum).

> **NOTE:**
>
> **Theorem 1 (The capacity grows with the logarithm of the signal-to-noise ratio)**  
>
> The [capacity of a Gaussian channel](#def-gaussian-channel-capacity) depends only on its [signal-to-noise ratio](#def-signal-to-noise-ratio) $P / \sigma^2$:
>
> $$C = \frac{1}{2} \log_2 \mathopen{}\left(1 + \frac{P}{\sigma^2}\right)\mathclose{}. \tag{9}$$
>
> A [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) [input](#def-gaussian-channel) with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $P$ reaches it.

> **NOTE:**
>
> *Proof*. **No [input](#def-gaussian-channel) does better.** Let $X$ meet the [power limit](#def-power-limit). The input and the [noise](#def-gaussian-channel) are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so their [variances](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) add:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + \sigma^2\\
> &\le {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} + \sigma^2\\
> &\le P + \sigma^2.
> \end{aligned}
> \tag{10}$$
>
> The [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $Y$ is finite, as the proof of [Proposition 1](#prp-gaussian-channel-entropy-difference) shows. Among [densities](https://morrison-lab.github.io/pds/random-variables.html#def-pdf) with a given variance and a finite entropy, [the Gaussian one has the largest entropy](maximum-entropy.llms.md#thm-normal-maximum-entropy), and the noise is [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal), so
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; Y\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(Y\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(Z\right)\mathclose{}} \\
> &\le \frac{1}{2} \log_2 \mathopen{}\left(2 \pi\text{e}{\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}\right)\mathclose{} - \frac{1}{2} \log_2 \mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{} \\
> &\le \frac{1}{2} \log_2 \mathopen{}\left(2 \pi\text{e}\mathopen{}\left(P + \sigma^2\right)\mathclose{}\right)\mathclose{} - \frac{1}{2} \log_2 \mathopen{}\left(2 \pi\text{e}\sigma^2\right)\mathclose{} \\
> &= \frac{1}{2} \log_2 \mathopen{}\left(1 + \frac{P}{\sigma^2}\right)\mathclose{}.
> \end{aligned}
> \tag{11}$$
>
> **A Gaussian input reaches the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).** Let $X$ be Gaussian with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and variance $P$. Both steps with an [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) are equalities if ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = P + \sigma^2$ and $Y$ is Gaussian. The first holds because ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = P$. For the second, complete the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) in the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) of $f_X(x) \, g(y - x)$:
>
> $$\frac{x^2}{P} + \frac{{\mathopen{}\left(y - x\right)\mathclose{}}^2}{\sigma^2}
> = \frac{y^2}{P + \sigma^2} + \frac{P + \sigma^2}{P \sigma^2} {\mathopen{}\left(x - \frac{P y}{P + \sigma^2}\right)\mathclose{}}^2.
> \tag{12}$$
>
> The density of $Y$ at $y$ is the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of $f_X(x) \, g(y - x)$ over $x$. The last square is the only part that depends on $x$, and its factor has the same integral for every $y$, so $f_Y(y)$ is a constant times ${\operatorname{exp}\mathopen{}\left\{-y^2 / \mathopen{}\left(2 \mathopen{}\left(P + \sigma^2\right)\mathclose{}\right)\mathclose{}\right\}\mathclose{}}$, which is the density of a Gaussian variable.

> **NOTE:**
>
> **Example 5 (Two voltages against the best input)** With [signal-to-noise ratio](#def-signal-to-noise-ratio) $1$, the [capacity](#def-gaussian-channel-capacity) is $\frac{1}{2} \log_2 2 = 0.5$ [bits](entropy.llms.md#def-bit) per use. The two voltages of [Example 3](#exm-two-voltages-information) carry 0.486 bits, which is nearly as much. [Figure 2](#fig-gaussian-channel-capacity) compares the two at other [ratios](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient).
>
> Show code
>
> ``` downlit
> ratios <- seq(0.1, 20, by = 0.1)
> capacities <- log2(1 + ratios) / 2
> voltage_bits <- vapply(
>   X = 1 / sqrt(ratios), FUN = voltage_information, FUN.VALUE = numeric(1)
> )
> old_par <- par(mar = c(4, 4, 1, 1), las = 1)
> plot(
>   x = ratios,
>   y = capacities,
>   type = "l",
>   lwd = 2.5,
>   col = "#D55E00",
>   xlim = c(0, 20),
>   ylim = c(0, 2.3),
>   bty = "l",
>   xlab = "Signal-to-noise ratio",
>   ylab = "Bits per use"
> )
> lines(x = ratios, y = voltage_bits, lwd = 2.5, lty = 2, col = "#0072B2")
> legend(
>   x = "topleft",
>   bty = "n",
>   lwd = 2.5,
>   lty = 1:2,
>   col = c("#D55E00", "#0072B2"),
>   legend = c("capacity", "two voltages")
> )
> par(old_par)
> ```
>
> [![Two curves of bits per use against the signal-to-noise ratio, from 0.1 to 20. Both start near 0.07 bits and are close together up to a ratio of about 1. The capacity keeps rising, to about 2.2 bits at a ratio of 20. The curve for two voltages levels off just below 1 bit from a ratio of about 8.](gaussian-channel_files/figure-html/gaussian-channel-capacity-1.svg)](gaussian-channel_files/figure-html/gaussian-channel-capacity-1.svg "Figure 2: The capacity of a Gaussian channel, and the information that two voltages carry.")
>
> Figure 2: The [capacity of a Gaussian channel](#def-gaussian-channel-capacity), and the [information](#def-gaussian-channel-information) that two voltages carry.
>
> Two voltages can never carry more than $1$ [bit](entropy.llms.md#def-bit). The capacity is more than $1$ bit when the signal-to-noise ratio is above $3$, so an [input](#def-gaussian-channel) with only two values cannot reach it there.

> **NOTE:**
>
> *Remark 1* (Sources). Cover and Thomas ([2006, chap. 9](#ref-cover2006elements)) prove [Theorem 1](#thm-gaussian-channel-capacity). They also prove a coding [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) for this channel: as for a [discrete memoryless channel](channel-capacity.llms.md#def-channel), [codes](channel-capacity.llms.md#def-channel-code) with few errors exist at every [rate](channel-capacity.llms.md#def-code-rate) below the [capacity](#def-gaussian-channel-capacity), and at no rate above it.

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (The power for one more bit)**  
>
> A [Gaussian channel](#def-gaussian-channel) has [noise](#def-gaussian-channel) with [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$ and a [power limit](#def-power-limit) of $P$.
>
> Find the power limit that raises its [capacity](#def-gaussian-channel-capacity) by one [bit](entropy.llms.md#def-bit) per use, in terms of $P$.

> **NOTE:**
>
> *Solution 1*.
>
> Let the new [power limit](#def-power-limit) be $P'$. By [Theorem 1](#thm-gaussian-channel-capacity),
>
> $$\begin{aligned}
> \frac{1}{2} \log_2 \mathopen{}\left(1 + P'\right)\mathclose{} &= \frac{1}{2} \log_2 \mathopen{}\left(1 + P\right)\mathclose{} + 1 \\
> \log_2 \mathopen{}\left(1 + P'\right)\mathclose{} &= \log_2 \mathopen{}\left(1 + P\right)\mathclose{} + 2 \\
> 1 + P' &= 4 \mathopen{}\left(1 + P\right)\mathclose{} \\
> P' &= 4 P + 3.
> \end{aligned}
> \tag{13}$$
>
> When $P$ is large, each extra [bit](entropy.llms.md#def-bit) needs a power limit about four times as large.

> **NOTE:**
>
> **Exercise 2 (Keeping only the sign of the output)** In [Example 1](#exm-gaussian-channel), a receiver records only the sign of each output, and reads it as the voltage $1$ or $-1$.
>
> Find the [capacity](channel-capacity.llms.md#def-channel-capacity) of the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) from the voltage to the recorded sign, to two decimal places.

> **NOTE:**
>
> *Solution 2*.
>
> When the voltage is $1$, the sign is wrong if $1 + Z$ is negative, which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability)
>
> $${\mathbb{P}\mathopen{}\left(Z < -1\right)\mathclose{}} = \Phi(-1) \approx 0.159, \tag{14}$$
>
> where $\Phi$ is the [cumulative distribution function](https://morrison-lab.github.io/pds/random-variables.html#def-cdf) of a [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) variable with [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation) $0$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) $1$. The [noise](#def-gaussian-channel) is as likely to be above $1$ as below $-1$, so the probability is the same for the voltage $-1$. The [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) has crossover probability $0.159$, and by the [formula for its capacity](channel-capacity.llms.md#thm-bsc-capacity),
>
> $$1 - {h\mathopen{}\left(0.159\right)\mathclose{}} \approx 0.37, \tag{15}$$
>
> where $h$ is the [binary entropy function](channel-capacity.llms.md#def-binary-entropy).
>
> The outputs before rounding carry about $0.49$ [bits](entropy.llms.md#def-bit), by [Example 3](#exm-two-voltages-information), so about a quarter of the [information](#def-gaussian-channel-information) is lost by keeping only the sign.

# Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 9](#ref-cover2006elements)): the [Gaussian channel](gaussian-channel.llms.md#def-gaussian-channel).
> - MacKay ([2003, secs. 11.1–11.3](#ref-mackay2003information)): the [Gaussian channel](gaussian-channel.llms.md#def-gaussian-channel) and its [capacity](channel-capacity.llms.md#def-channel-capacity).

# References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.

Back to top
