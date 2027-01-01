# Perfect secrecy

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 02:14:47 (PST)

A cipher hides a message from an eavesdropper who sees only the ciphertext. [Mutual information](mutual-information.llms.md#def-mutual-information) says exactly how much the ciphertext can reveal, and so how much key a cipher needs.

## 1 Perfect secrecy

> **NOTE:**
>
> **Definition 1 (Perfect secrecy)** Let $M$ be a message, let $K$ be a key [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $M$, and let $C$ be the ciphertext made from $M$ and $K$, all [discrete random variables](https://morrison-lab.github.io/pds/random-variables.html#def-discrete-rv) with finite [entropies](https://morrison-lab.github.io/pds/entropy.html#def-entropy). The key and the ciphertext together determine the message. The cipher has **perfect secrecy** when the ciphertext tells an eavesdropper nothing about the message, that is, when $M$ and $C$ have zero [mutual information](mutual-information.llms.md#def-mutual-information):
>
> $${\mathbb{I}\mathopen{}\left(M ; C\right)\mathclose{}} = 0. \tag{1}$$
>
> The definition is from ([Shannon 1949](#ref-shannon1949communication)).

> **NOTE:**
>
> **Example 1 (The one-time pad with a two-bit message)**  
>
> Let the message take the four values $0, 1, 2, 3$ (two [bits](entropy.llms.md#def-bit)) with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.4, 0.3, 0.2, 0.1$. The key is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on the same four values, and the ciphertext is the bitwise exclusive or of message and key. The R chunk below builds the [joint distribution](https://morrison-lab.github.io/pds/random-variables.html#def-joint-distribution) of message and ciphertext, and computes the [mutual information](mutual-information.llms.md#def-mutual-information) between them.
>
> Show code
>
> ``` downlit
> prior <- c(0.4, 0.3, 0.2, 0.1)
> joint <- matrix(0, nrow = 4, ncol = 4)
> for (m in 0:3) {
>   for (k in 0:3) {
>     c_value <- bitwXor(m, k)
>     joint[m + 1, c_value + 1] <- joint[m + 1, c_value + 1] + prior[m + 1] / 4
>   }
> }
> cipher_prob <- colSums(joint)
> product <- outer(prior, cipher_prob)
> max_gap <- max(abs(joint - product))
> mutual_info <- sum(joint * log2(joint / product))
> c(max_gap = max_gap, mutual_info = mutual_info)
> #>     max_gap mutual_info 
> #>           0           0
> ```
>
> The ciphertext is uniform, with probability $0.25$ on each value, and the largest gap between the joint distribution and the product of the two [marginal distributions](https://morrison-lab.github.io/pds/random-variables.html#def-marginal) is $0$. So the mutual information is $0$ bits: the pad has [perfect secrecy](#def-perfect-secrecy) for these message probabilities.

> **NOTE:**
>
> **Theorem 1 (Perfect secrecy needs a key with at least the entropy of the message)** Let $M$, $K$ and $C$ be as in [Definition 1](#def-perfect-secrecy), and suppose the cipher has [perfect secrecy](#def-perfect-secrecy). Then the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the key is at least the entropy of the message:
>
> $${\mathbb{H}\mathopen{}\left(K\right)\mathclose{}} \ge {\mathbb{H}\mathopen{}\left(M\right)\mathclose{}}. \tag{2}$$

> **NOTE:**
>
> *Proof*. [Perfect secrecy](#def-perfect-secrecy) makes the [mutual information](mutual-information.llms.md#def-mutual-information) of the message and the ciphertext zero. [Zero mutual information makes them independent](mutual-information.llms.md#thm-mutual-information-nonnegative), so [conditioning on the ciphertext leaves the entropy of the message unchanged](mutual-information.llms.md#cor-conditioning-reduces-entropy):
>
> $${\mathbb{H}\mathopen{}\left(M\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(M \mid C\right)\mathclose{}}. \tag{3}$$
>
> The [chain rule](entropy.llms.md#thm-entropy-chain-rule) expands both [conditional entropies](entropy.llms.md#def-conditional-entropy) below:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(M \mid C\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(M, C\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(C\right)\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(K \mid C\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(K, C\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(C\right)\mathclose{}}.
> \end{aligned}
> \tag{4}$$
>
> Apply the chain rule to $(M, C)$ and $K$ jointly in two orders:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(M, C, K\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(C, K\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(M \mid C, K\right)\mathclose{}} \\
> {\mathbb{H}\mathopen{}\left(M, C, K\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(M, C\right)\mathclose{}} + {\mathbb{H}\mathopen{}\left(K \mid M, C\right)\mathclose{}}.
> \end{aligned}
> \tag{5}$$
>
> The key and the ciphertext determine the message:
>
> $${\mathbb{H}\mathopen{}\left(M \mid C, K\right)\mathclose{}} = 0. \tag{6}$$
>
> A conditional entropy is nonnegative:
>
> $${\mathbb{H}\mathopen{}\left(K \mid M, C\right)\mathclose{}} \ge 0. \tag{7}$$
>
> Equating the two expansions then gives
>
> $${\mathbb{H}\mathopen{}\left(M, C\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(K, C\right)\mathclose{}}. \tag{8}$$
>
> Subtract ${\mathbb{H}\mathopen{}\left(C\right)\mathclose{}}$ from both sides:
>
> $${\mathbb{H}\mathopen{}\left(M \mid C\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(K \mid C\right)\mathclose{}}. \tag{9}$$
>
> [Conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy) for the key too:
>
> $${\mathbb{H}\mathopen{}\left(K \mid C\right)\mathclose{}} \le {\mathbb{H}\mathopen{}\left(K\right)\mathclose{}}. \tag{10}$$
>
> The three comparisons together give
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(M\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(M \mid C\right)\mathclose{}} && \text{(perfect secrecy)} \\
> &\le {\mathbb{H}\mathopen{}\left(K \mid C\right)\mathclose{}} && \text{(the key fixes the message)} \\
> &\le {\mathbb{H}\mathopen{}\left(K\right)\mathclose{}} && \text{(conditioning reduces entropy)}.
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> **Example 2 (The key of a one-time pad is as long as the message)** The R chunk below computes the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the message and of the key of [Example 1](#exm-perfect-secrecy).
>
> Show code
>
> ``` downlit
> prior <- c(0.4, 0.3, 0.2, 0.1)
> key_prob <- rep(1 / 4, 4)
> message_entropy <- -sum(prior * log2(prior))
> key_entropy <- -sum(key_prob * log2(key_prob))
> c(message_entropy = message_entropy, key_entropy = key_entropy)
> #> message_entropy     key_entropy 
> #>        1.846439        2.000000
> ```
>
> The message has $1.846$ [bits](entropy.llms.md#def-bit) of entropy, and the key has $2$ bits, so the key’s entropy is at least the message’s, as [Theorem 1](#thm-perfect-secrecy-key-entropy) requires. A key with fewer than $1.846$ bits of entropy could not give this message [perfect secrecy](#def-perfect-secrecy).
>
> [Figure 1](#fig-perfect-secrecy-key-entropy) shows what an eavesdropper learns from the ciphertext $0$ with two different keys. The first is the two-digit key of [Example 1](#exm-perfect-secrecy). The second is one fair binary digit, used for both digits of the message.
>
> Show code
>
> ``` downlit
> after_ciphertext <- function(keys) {
>   could_send <- vapply(0:3, function(m) mean(bitwXor(m, keys) == 0), numeric(1))
>   joint_prob <- prior * could_send
>   joint_prob / sum(joint_prob)
> }
> beliefs <- rbind(
>   before = prior,
>   two_digit_key = after_ciphertext(keys = 0:3),
>   one_digit_key = after_ciphertext(keys = c(0, 3))
> )
> bar_colors <- c("gray70", "#0072B2", "#D55E00")
> old_par <- par(mar = c(4, 5, 1, 1), las = 1)
> barplot(
>   height = beliefs,
>   beside = TRUE,
>   names.arg = 0:3,
>   col = bar_colors,
>   ylim = c(0, 1),
>   xlab = "Message",
>   ylab = "Probability"
> )
> legend(
>   x = "topright",
>   bty = "n",
>   fill = bar_colors,
>   legend = c("before", "after, two-digit key", "after, one-digit key")
> )
> par(old_par)
> ```
>
> [![Grouped bars for the four messages 0, 1, 2 and 3. Before the ciphertext is seen, their probabilities are 0.4, 0.3, 0.2 and 0.1. With the two-digit key they stay the same after it is seen. With the one-digit key they become 0.8, 0, 0 and 0.2.](perfect-secrecy_files/figure-html/perfect-secrecy-key-entropy-figure-1.svg)](perfect-secrecy_files/figure-html/perfect-secrecy-key-entropy-figure-1.svg "Figure 1: The probability of each message before and after the ciphertext 0 is seen.")
>
> Figure 1: The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of each message before and after the ciphertext $0$ is seen.
>
> With the one-digit key, the messages 1 and 2 are ruled out.

> **NOTE:**
>
> *Remark 1* (Source of the definition and the theorem). [Perfect secrecy](#def-perfect-secrecy) and the [theorem on the key](#thm-perfect-secrecy-key-entropy) are from ([Shannon 1949](#ref-shannon1949communication)). The proof above uses only the [chain rule](entropy.llms.md#thm-entropy-chain-rule) and [conditioning reduces entropy](mutual-information.llms.md#cor-conditioning-reduces-entropy), both of which are results about [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

## 2 Exercises

> **NOTE:**
>
> **Exercise 1 (A key shorter than the message)** A message is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) on the $2^8$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of eight binary digits. The key is a string of four binary digits.
>
> Can the cipher have [perfect secrecy](#def-perfect-secrecy)?

> **NOTE:**
>
> *Solution 1*. No, the key is too short for [perfect secrecy](#def-perfect-secrecy). The message has [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) $\log_2 2^8 = 8$ [bits](entropy.llms.md#def-bit). A key with at most $2^4$ values has entropy at most $\log_2 2^4 = 4$ bits. [Theorem 1](#thm-perfect-secrecy-key-entropy) says that perfect secrecy needs a key with at least the entropy of the message.

> **NOTE:**
>
> **Exercise 2 (One pad for two messages)** A sender enciphers two messages with the same key. The two messages and the key are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $100$ binary digits, each [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set). Each ciphertext is the bitwise exclusive or of its message and the key.
>
> How many [bits](entropy.llms.md#def-bit) of [mutual information](mutual-information.llms.md#def-mutual-information) do the two ciphertexts share with the two messages?

> **NOTE:**
>
> *Solution 2*. The ciphertexts share $100$ [bits](entropy.llms.md#def-bit) with the messages.
>
> For a known key, the $2^{200}$ possible [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of messages give $2^{200}$ different pairs of ciphertexts. So the pair of ciphertexts is [uniform](https://morrison-lab.github.io/pds/random-variables.html#def-uniform-set) whatever the key is, and its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is $200$ bits.
>
> For known messages, each key gives a different pair of ciphertexts. So the [conditional entropy](entropy.llms.md#def-conditional-entropy) of the ciphertexts given the messages is the entropy of the key, which is $100$ bits.
>
> By [the entropy form of mutual information](mutual-information.llms.md#thm-mutual-information-reduction), the [mutual information](mutual-information.llms.md#def-mutual-information) is the difference:
>
> $$200 - 100 = 100 \text{ bits}. \tag{12}$$
>
> An eavesdropper can see where the bits come from: the key cancels in the exclusive or of the two ciphertexts, which leaves the exclusive or of the two messages.

## Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 9](#ref-arora2009computational)): the [one-time pad](perfect-secrecy.llms.md#exm-perfect-secrecy), and why no pad should be used twice.
> - Shannon ([1949](#ref-shannon1949communication)): the paper that defined [perfect secrecy](perfect-secrecy.llms.md#def-perfect-secrecy).

## References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Shannon, C. E. 1949. “Communication Theory of Secrecy Systems.” *Bell System Technical Journal* 28 (4): 656–715. <https://doi.org/10.1002/j.1538-7305.1949.tb00928.x>.

Back to top
