# Lower bounds for private and short messages

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 02:14:47 (PST)

Many studies do not see the full [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) of each person. A long questionnaire is split, so that each person gets only a few of the questions. A sensor sends a short summary to save its battery. A person gives a [randomized response](differential-privacy.llms.md#def-randomized-response) in place of the true reply. In each case the investigator sees one message from each person, and the message contains a limited amount of [information](mutual-information.llms.md#def-mutual-information). This page turns the largest possible amount of information into a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for the error of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), and compares it with simple [designs](experimental-design.llms.md#def-experimental-design). With enough people and a small privacy parameter, these designs reach the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) up to a constant factor. It uses [Assouad’s method](assouad-method.llms.md#cor-assouad-neighbors). All [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) on this page are [natural](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), so information and [divergences](https://morrison-lab.github.io/pds/entropy.html#def-divergence) are in [nats](entropy.llms.md#def-nat).

# 1 Estimates from messages

> **NOTE:**
>
> **Definition 1 (Study in which each person sends one message)**  
>
> Each of $n$ people has $k$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) yes-or-no values. Entry $j$ of the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{i}$ is $1$ for yes and $0$ for no, and ${\Pr\mathopen{}\left(X_{ij} = 1\right)\mathclose{}} = \theta_{j}$ is the same for every person. In a **message study**, the investigator does not see the vectors. Person $i$ puts $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{i}$ into a [channel](channel-capacity.llms.md#def-channel) with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) outputs, and sends the output $M_{i}$. The vectors of different people are independent, and the people do not see each other’s messages, so the messages are independent too. An [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) of $\theta= (\theta_1, \ldots, \theta_{k})$ uses only the $n$ messages.

> **NOTE:**
>
> **Example 1 (Three ways to send a message about twenty symptoms)**  
>
> A survey asks each person about $20$ symptoms, and $\theta_{j}$ is the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of people with symptom $j$. We suppose that the symptoms are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> - *The full reply.* The message is the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of all $20$ replies.
> - *A split questionnaire.* Each person is asked about only $4$ of the symptoms, so the message has $4$ [bits](entropy.llms.md#def-bit).
> - *A private reply.* Each person is asked about one symptom, and replies by [randomized response](differential-privacy.llms.md#def-randomized-response).
>
> All three are [message studies](#def-message-study). The second one has a short message, and the third one hides the true reply of the person.

> **NOTE:**
>
> **Lemma 1 (A change in one probability is hard to see in a message that says little about that entry)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have $k$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) entries, where entry $j$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta_{j}$, a number strictly between $0$ and $1$. Let $M$ be the output of a [channel](channel-capacity.llms.md#def-channel) $W$ with [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, and let $p$ be its [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf). Let $q$ be the mass function of $M$ after $\theta_{j}$ changes to another probability $\theta_{j} + \Delta$ and the other probabilities stay the same. The [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence) between the two mass functions is at most a multiple of the mean [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) change in the probability of a yes at entry $j$ that the message causes:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \le \frac{\Delta^2}{\theta_{j}^2 (1 - \theta_{j})^2} \, {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\Pr\mathopen{}\left(X_{j} = 1 \mid M\right)\mathclose{}} - \theta_{j}\right)\mathclose{}}^{2}\right]\mathclose{}}.
> \tag{1}$$
>
> The mean on the right side uses the probability $\theta_{j}$ before the change.

> **NOTE:**
>
> *Proof*. Take a message $m$ with ${p\mathopen{}\left(m\right)\mathclose{}} > 0$. The change in $\theta_{j}$ does not affect the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $m$ given $X_{j} = 1$, or given $X_{j} = 0$, because the entries are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). So [Bayes’ theorem](https://morrison-lab.github.io/pds/probability-basics.html#thm-bayes) gives the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio)
>
> $$\begin{aligned}
> \frac{{q\mathopen{}\left(m\right)\mathclose{}}}{{p\mathopen{}\left(m\right)\mathclose{}}}
> &= {\Pr\mathopen{}\left(X_{j} = 1 \mid M= m\right)\mathclose{}} \frac{\theta_{j} + \Delta}{\theta_{j}}
> + {\Pr\mathopen{}\left(X_{j} = 0 \mid M= m\right)\mathclose{}} \frac{1 - \theta_{j} - \Delta}{1 - \theta_{j}} \\
> &= 1 + \Delta\, \frac{{\Pr\mathopen{}\left(X_{j} = 1 \mid M= m\right)\mathclose{}} - \theta_{j}}{\theta_{j} (1 - \theta_{j})}.
> \end{aligned}
> \tag{2}$$
>
> A message with ${p\mathopen{}\left(m\right)\mathclose{}} = 0$ also has ${q\mathopen{}\left(m\right)\mathclose{}} = 0$, so we leave it out. For every positive number $y$, ${\ln\mathopen{}\left(y\right)\mathclose{}}$ is at most $y- 1$, so
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}
> &\le \sum_{m} {q\mathopen{}\left(m\right)\mathclose{}} \mathopen{}\left(\frac{{q\mathopen{}\left(m\right)\mathclose{}}}{{p\mathopen{}\left(m\right)\mathclose{}}} - 1\right)\mathclose{} \\
> &= \sum_{m} {p\mathopen{}\left(m\right)\mathclose{}} {\mathopen{}\left(\frac{{q\mathopen{}\left(m\right)\mathclose{}}}{{p\mathopen{}\left(m\right)\mathclose{}}} - 1\right)\mathclose{}}^{2}.
> \end{aligned}
> \tag{3}$$
>
> The two lines are equal because the numbers ${q\mathopen{}\left(m\right)\mathclose{}} - {p\mathopen{}\left(m\right)\mathclose{}}$ add to zero. We insert [Equation 2](#eq-one-component-ratio) into the last sum.

> **NOTE:**
>
> **Lemma 2 (The mean squared changes in the probabilities are at most half of the information)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have $k$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) entries, where entry $j$ is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta_{j}$ and $0$ otherwise. Let $M$ be the output of a [channel](channel-capacity.llms.md#def-channel) with [input](https://morrison-lab.github.io/pds/loss-risk.html#def-input) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. Over all entries, the mean [squared](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) changes that the message causes in the probabilities of a yes add to at most half of the [mutual information](mutual-information.llms.md#def-mutual-information) in [nats](entropy.llms.md#def-nat):
>
> $$\sum_{j=1}^{k} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\Pr\mathopen{}\left(X_{j} = 1 \mid M\right)\mathclose{}} - \theta_{j}\right)\mathclose{}}^{2}\right]\mathclose{}} \le \frac{1}{2} {\mathbb{I}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} ; M\right)\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. The [mutual information is a mean of divergences](mutual-information.llms.md#thm-mutual-information-kl). For each message $m$ there is the divergence between the [conditional distribution](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-distribution) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ given $m$ and the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.
>
> Fix $m$. Let $q$ be the [conditional mass function](https://morrison-lab.github.io/pds/joint-conditional.html#def-cond-pmf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ given $m$, and let $q_{j}$ be its [marginal](https://morrison-lab.github.io/pds/joint-conditional.html#def-marginal) [mass function](https://morrison-lab.github.io/pds/random-variables.html#def-pmf) for entry $j$. The mass function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is a product of mass functions $p_1, \ldots, p_{k}$, because its entries are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). We multiply and divide by the product of the marginal mass functions:
>
> $$\begin{aligned}
> \sum_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} {\ln\mathopen{}\left(\frac{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}}{p_1(x_1) \cdots p_{k}(x_{k})}\right)\mathclose{}}
> &= \sum_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}} {q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} {\ln\mathopen{}\left(\frac{{q\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}}{q_1(x_1) \cdots q_{k}(x_{k})}\right)\mathclose{}} \\
> &\quad + \sum_{j=1}^{k} {{D_{\mathrm{KL}}}\mathopen{}\left(q_{j} \,\Vert\, p_{j}\right)\mathclose{}}.
> \end{aligned}
> \tag{5}$$
>
> The first sum on the right side is a divergence too, so it is [at least zero](mutual-information.llms.md#thm-kl-divergence-nonnegative). The [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance) between $q_{j}$ and $p_{j}$ is the difference between their [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of $1$. So [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) gives
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(q_{j} \,\Vert\, p_{j}\right)\mathclose{}} \ge 2 {\mathopen{}\left({\Pr\mathopen{}\left(X_{j} = 1 \mid M= m\right)\mathclose{}} - \theta_{j}\right)\mathclose{}}^{2}.
> \tag{6}$$
>
> We add over the entries, and take the mean over the messages.

> **NOTE:**
>
> **Example 2 (A message that reports one of three fair coins)**  
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be the results of three fair coins, and let the message be the result of the first one. After the message, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of heads for the first coin is $0$ or $1$, and it is still $\tfrac{1}{2}$ for the other two. So the left side of [Equation 4](#eq-message-accuracy) is
>
> $${\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}}^{2} + 0 + 0 = 0.25.
> \tag{7}$$
>
> The message has one [bit](entropy.llms.md#def-bit) of [information](mutual-information.llms.md#def-mutual-information), which is ${\ln\mathopen{}\left(2\right)\mathclose{}}$ [nats](entropy.llms.md#def-nat). So the right side is ${\ln\mathopen{}\left(2\right)\mathclose{}} / 2 \approx 0.35$.

> **NOTE:**
>
> **Theorem 1 (Messages with little information give a large error)** Take a [message study](#def-message-study) with $n$ people and $k$ entries, where $\theta$ can be any [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $k$ [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Let $B$ be a positive number. Suppose that for every $\theta$ and every person, the message $M_{i}$ has at most $B$ [nats](entropy.llms.md#def-nat) of [mutual information](mutual-information.llms.md#def-mutual-information) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{i}$. Then the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ is at least the smaller of two numbers:
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge {\min\mathopen{}\left(\frac{9 k^2}{4096 \, nB}, \; \frac{k}{256}\right)\mathclose{}}.
> \tag{8}$$

> **NOTE:**
>
> *Proof*. *The construction.* We use a [hypercube family](assouad-method.llms.md#def-hypercube-family) with one entry of $\theta$ in each block. The two values of each entry are $\tfrac{1}{2}$ and $\tfrac{1}{2} + \Delta$, where
>
> $$\Delta^2 = {\min\mathopen{}\left(\frac{9 k}{256 \, nB}, \; \frac{1}{16}\right)\mathclose{}}.
> \tag{9}$$
>
> The separation $\Delta$ is at most $\tfrac{1}{4}$, so every [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta_{j}$ in the [family](assouad-method.llms.md#def-hypercube-family) is between $\tfrac{1}{2}$ and $\tfrac{3}{4}$. Therefore $\theta_{j} (1 - \theta_{j})$ is at least $\tfrac{3}{16}$.
>
> *The average [divergence](https://morrison-lab.github.io/pds/entropy.html#def-divergence).* Fix a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) $v$. The messages are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so the divergence between the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of all the messages for ${{v}^{(j)}}$ and for $v$ is the sum of the divergences for the $n$ people. We add over the $k$ entries, and use the two [lemmas](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma) for each person:
>
> $$\begin{aligned}
> \sum_{j=1}^{k} {{D_{\mathrm{KL}}}\mathopen{}\left(p_{{{v}^{(j)}}} \,\Vert\, p_{v}\right)\mathclose{}}
> &\le {\mathopen{}\left(\tfrac{16}{3}\right)\mathclose{}}^{2} \Delta^2 \sum_{i=1}^{n} \sum_{j=1}^{k} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\Pr\mathopen{}\left(X_{ij} = 1 \mid M_{i}\right)\mathclose{}} - \theta_{j}\right)\mathclose{}}^{2}\right]\mathclose{}} \\
> &\le \tfrac{256}{9} \Delta^2 \cdot n\cdot\tfrac{1}{2} B\\
> &\le \tfrac{1}{2} k.
> \end{aligned}
> \tag{10}$$
>
> The first step is [Lemma 1](#lem-one-component-divergence), the second step is [Lemma 2](#lem-message-accuracy), and the last step is [Equation 9](#eq-message-separation). So the average divergence over the lists and the entries is at most $\tfrac{1}{2}$ [nat](entropy.llms.md#def-nat).
>
> *The error.* The [corollary for lists that differ in one entry](assouad-method.llms.md#cor-assouad-neighbors) uses this average divergence, which is at most $\tfrac{1}{2}$ nat here. So the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) is at least
>
> $$\frac{k\Delta^2}{8} \mathopen{}\left(1 - \sqrt{\frac{1}{4}}\right)\mathclose{} = \frac{k\Delta^2}{16}.
> \tag{11}$$
>
> The two numbers in [Equation 9](#eq-message-separation) give the two numbers in [Equation 8](#eq-message-lower-bound).

> **NOTE:**
>
> **Example 3 (One bit from each of 10,000 people)**  
>
> A [message study](#def-message-study) has $n= 10{,}000$ people and $k= 100$ entries. Each message has at most one [bit](entropy.llms.md#def-bit) of [information](mutual-information.llms.md#def-mutual-information), so $B= {\ln\mathopen{}\left(2\right)\mathclose{}}$ [nats](entropy.llms.md#def-nat). The first number in [Equation 8](#eq-message-lower-bound) is
>
> $$\frac{9 \cdot 100^2}{4096 \cdot 10{,}000 \cdot{\ln\mathopen{}\left(2\right)\mathclose{}}} \approx 0.0032.
> \tag{12}$$
>
> The second number is $100 / 256 \approx 0.39$, so the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) is at least about $0.0032$. If every person sends all $100$ entries, then the observed [proportions](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) have the smaller error $100 / 40{,}000 = 0.0025$.

> **NOTE:**
>
> *Remark 1* (The square of the number of entries).
>
> When every person sends the full [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), the observed [proportions](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) have [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) $k/ (4 n)$. That error grows in proportion to the number of entries. With enough people, the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) in [Equation 8](#eq-message-lower-bound) is its first number, which grows with the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the number of entries, because a message has a limited amount of [information](mutual-information.llms.md#def-mutual-information) and the $k$ entries divide it among them.
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) does not depend on how the people choose their messages. The bound still holds if every message depends on all the replies of one person.

# 2 Short messages

> **NOTE:**
>
> **Corollary 1 (With short messages, the error grows with the square of the number of questions)** Take a [message study](#def-message-study) with $n$ people and $k$ questions, where every [channel](channel-capacity.llms.md#def-channel) has at most $2^{b}$ outputs for a [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) $b$, and $\theta$ can be any [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $k$ [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Then the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ satisfies
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge {\min\mathopen{}\left(\frac{k^2}{316 \, nb}, \; \frac{k}{256}\right)\mathclose{}}.
> \tag{13}$$
>
> If $b$ is at most $k$ and $nb$ is a multiple of $k$, then a split questionnaire with $b$ questions for each person has worst-case mean squared error $k^2 / (4 nb)$.

> **NOTE:**
>
> *Proof*. *The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).* A message is one of at most $2^{b}$ outputs, so $b$ [bits](entropy.llms.md#def-bit) can encode it. The [mutual information is at most the entropy of the message](mutual-information.llms.md#thm-mutual-information-reduction), and [this entropy is at most the logarithm of the number of values](mutual-information.llms.md#thm-entropy-at-most-log-values). So the message has at most $b{\ln\mathopen{}\left(2\right)\mathclose{}}$ [nats](entropy.llms.md#def-nat) of [information](mutual-information.llms.md#def-mutual-information). We use [Theorem 1](#thm-message-lower-bound) with $B= b{\ln\mathopen{}\left(2\right)\mathclose{}}$, and $4096 {\ln\mathopen{}\left(2\right)\mathclose{}} / 9 \approx 315.5$ is less than $316$.
>
> *The split questionnaire.* We divide the questions among the people in turn, so that every question goes to $nb/ k$ people, and nobody gets the same question twice. The [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) for each question is the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of yes replies. Its [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) is $\theta_{j} (1 - \theta_{j})$ divided by the number of replies, which is at most $k/ (4 nb)$, with equality at $\theta_{j} = \tfrac{1}{2}$. We add over the $k$ questions.

> **NOTE:**
>
> **Example 4 (A survey of 10,000 people with one question for each person)** [Figure 1](#fig-short-messages) shows the error of three [designs](experimental-design.llms.md#def-experimental-design) against the number of questions in the survey. Each person replies to all the questions, or sends only one [bit](entropy.llms.md#def-bit). With $100$ questions, the full replies have [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) $100 / 40{,}000 = 0.0025$. With one question for each person the error is $100^2 / 40{,}000 = 0.25$, which is $100$ times as large. The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for one-bit messages is parallel to the error of the split questionnaire. So for these numbers of questions, the split questionnaire is best up to a constant factor.
>
> Show code
>
> ``` downlit
> n_people <- 10000
> n_questions <- 10^seq(0, 3, length.out = 100)
> full_replies <- n_questions / (4 * n_people)
> one_question <- n_questions^2 / (4 * n_people)
> one_bit_bound <- pmin(n_questions^2 / (316 * n_people), n_questions / 256)
> old_par <- par(mar = c(4, 6.5, 2.5, 1), las = 1)
> matplot(
>   x = n_questions,
>   y = cbind(one_question, one_bit_bound, full_replies),
>   type = "l",
>   log = "xy",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("#0072B2", "#D55E00", "#009E73"),
>   xaxt = "n",
>   yaxt = "n",
>   xlab = "Number of questions in the survey",
>   ylab = ""
> )
> axis(side = 1, at = 10^(0:3))
> axis(
>   side = 2,
>   at = 10^(-6:1),
>   labels = c(
>     "0.000001", "0.00001", "0.0001", "0.001",
>     "0.01", "0.1", "1", "10"
>   )
> )
> title(ylab = "Worst-case mean squared error", line = 5.3)
> legend(
>   x = "top",
>   inset = c(0, -0.15),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2, 3),
>   col = c("#0072B2", "#D55E00", "#009E73"),
>   legend = c("one question each", "bound for one bit", "full replies")
> )
> par(old_par)
> ```
>
> [![](constrained-lower-bounds_files/figure-html/short-messages-1.svg)](constrained-lower-bounds_files/figure-html/short-messages-1.svg "Figure 1: The worst-case mean squared error, added over the questions, in a survey of 10,000 people. The dashed line is a lower bound for every rule that sends one bit from each person.")
>
> Figure 1: The [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse), added over the questions, in a survey of 10,000 people. The dashed line is a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for every rule that sends one [bit](entropy.llms.md#def-bit) from each person.

# 3 Private messages

> **NOTE:**
>
> **Corollary 2 (With private messages, the error also grows with the square of the number of questions)** Take a [message study](#def-message-study) with $n$ people and $k$ questions, where every [channel](channel-capacity.llms.md#def-channel) is an $\varepsilon$-differentially private [mechanism](differential-privacy.llms.md#def-mechanism) for the reply of one person, and $\theta$ can be any [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of $k$ [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Then the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) $\hat{\theta}$ satisfies
>
> $${{\operatorname{MSE}_{\sup}}\mathopen{}\left(\hat{\theta}\right)\mathclose{}} \ge {\min\mathopen{}\left(\frac{9 k^2}{2048 \, n\varepsilon^2}, \; \frac{k}{256}\right)\mathclose{}}.
> \tag{14}$$
>
> If $n$ is a multiple of $k$, then [randomized response](differential-privacy.llms.md#def-randomized-response) with one question for each person gives an estimator with worst-case mean squared error at most
>
> $$\frac{k^2}{n} \mathopen{}\left(\frac{1}{\varepsilon^2} + \frac{1}{4}\right)\mathclose{}.
> \tag{15}$$
>
> If $\varepsilon$ is at most $1$ and there are enough people for the first number in [Equation 14](#eq-private-messages) to be the smaller one, then the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) differ by a factor of at most $285$.

> **NOTE:**
>
> *Proof*. *The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).* [The mutual information between a private output and the data of one person is at most](differential-privacy.llms.md#thm-private-information) $\varepsilon^2 / 2$ nats. We use [Theorem 1](#thm-message-lower-bound) with $B= \varepsilon^2 / 2$.
>
> *The [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator).* Every question goes to $n/ k$ people. The [estimator for randomized response](differential-privacy.llms.md#thm-randomized-response-estimate) is [unbiased](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) for the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of yes among the true replies to a question. Its [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) for fixed true replies is
>
> $$\frac{k}{n} \cdot\frac{\text{e}^{\varepsilon}}{{\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2}} = \frac{k}{n} \cdot\frac{1}{{\mathopen{}\left(\text{e}^{\varepsilon/ 2} - \text{e}^{-\varepsilon/ 2}\right)\mathclose{}}^{2}} \le \frac{k}{n\varepsilon^2}.
> \tag{16}$$
>
> The difference $\text{e}^{\varepsilon/ 2} - \text{e}^{-\varepsilon/ 2}$ starts at $0$ for $\varepsilon= 0$. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is at least $1$, so the difference is at least $\varepsilon$, which gives the last step. The proportion among the true replies has a [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) of at most $k/ (4 n)$. The [law of total variance](https://morrison-lab.github.io/pds/variance-covariance.html#thm-total-variance) adds the two parts, and we add over the $k$ questions.
>
> *The factor.* The second [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) divided by the first number in the lower bound is
>
> $$\frac{2048}{9} \mathopen{}\left(1 + \frac{\varepsilon^2}{4}\right)\mathclose{}.
> \tag{17}$$
>
> For $\varepsilon= 1$ it is about $284.4$, and it is smaller for a smaller $\varepsilon$.

> **NOTE:**
>
> **Example 5 (Privacy for a survey with one hundred questions)**  
>
> A survey has $100$ questions and $10{,}000$ people. We compare the error for one question, which is the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) divided by $100$, for full replies and for private messages with $\varepsilon= 1$.
>
> Show code
>
> ``` downlit
> n_people <- 10000
> n_questions <- 100
> privacy <- 1
> error_per_question <- c(
>   full_replies = 1 / (4 * n_people),
>   private_bound =
>     min(9 * n_questions / (2048 * n_people * privacy^2), 1 / 256),
>   randomized_response = n_questions / n_people * (1 / privacy^2 + 1 / 4)
> )
> signif(sqrt(error_per_question), 2)
> ```
>
>     #>        full_replies       private_bound randomized_response 
>     #>              0.0050              0.0066              0.1100
>
> The chunk prints [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root), so the numbers have the scale of a [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion). Full replies have an error of about $0.005$ for each proportion. [Randomized response](differential-privacy.llms.md#def-randomized-response) has an error of about $0.11$, and in the [worst case](minimax-lower-bounds.llms.md#def-worst-case-mse), every private method in this [message study](#def-message-study) has an error of at least about $0.0066$.

> **NOTE:**
>
> **Example 6 (Private reports about a rare side effect)** A drug may have a side effect that [occurs](https://morrison-lab.github.io/pds/probability-basics.html#def-occurs) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\theta$, or it may never have this side effect. We want a [test](testing-two-distributions.llms.md#def-two-distribution-test) with [total error](testing-two-distributions.llms.md#def-total-testing-error) at most $\tfrac{1}{2}$.
>
> *Without privacy*, the test decides that the drug has the side effect if at least one person reports it. The test is wrong only if the drug has the side effect and nobody reports it, so its total error is ${\mathopen{}\left(1 - \theta\right)\mathclose{}}^{n}$. This error is at most $\tfrac{1}{2}$ for
>
> $$n\ge \frac{{\ln\mathopen{}\left(2\right)\mathclose{}}}{-{\ln\mathopen{}\left(1 - \theta\right)\mathclose{}}} \approx \frac{0.69}{\theta}.
> \tag{18}$$
>
> *With private reports*, [the lower bound for a test](differential-privacy.llms.md#cor-local-privacy-sample-size) has the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [total variation distance](https://morrison-lab.github.io/pds/entropy.html#def-tv-distance), which is $\theta$ here:
>
> $$n\ge \frac{1}{{\mathopen{}\left(\text{e}^{\varepsilon} - 1\right)\mathclose{}}^{2} \, \theta^2}.
> \tag{19}$$
>
> For $\theta= 0.001$ and $\varepsilon= 1$, $693$ people are enough without privacy, and at least $338{,}697$ people are necessary with it. [Figure 2](#fig-rare-event-private) shows that the gap grows as the side effect becomes rarer.
>
> Show code
>
> ``` downlit
> side_effect <- 10^seq(-4, -1, length.out = 100)
> without_privacy <- log(2) / -log(1 - side_effect)
> with_privacy <- 1 / ((exp(1) - 1)^2 * side_effect^2)
> old_par <- par(mar = c(4, 6, 2.5, 1), las = 1)
> matplot(
>   x = side_effect,
>   y = cbind(without_privacy, with_privacy),
>   type = "l",
>   log = "xy",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   xaxt = "n",
>   yaxt = "n",
>   ylim = c(1, 1e8),
>   xlab = "Probability of the side effect",
>   ylab = ""
> )
> axis(side = 1, at = 10^(-4:-1), labels = c("0.0001", "0.001", "0.01", "0.1"))
> axis(
>   side = 2,
>   at = 10^c(0, 2, 4, 6, 8),
>   labels = c("1", "100", "10,000", "1,000,000", "100,000,000")
> )
> title(ylab = "Number of people", line = 5)
> legend(
>   x = "top",
>   inset = c(0, -0.15),
>   xpd = TRUE,
>   horiz = TRUE,
>   bty = "n",
>   lwd = 2,
>   lty = c(1, 2),
>   col = c("#0072B2", "#D55E00"),
>   legend = c("enough without privacy", "necessary with privacy")
> )
> par(old_par)
> ```
>
> [![](constrained-lower-bounds_files/figure-html/rare-event-private-1.svg)](constrained-lower-bounds_files/figure-html/rare-event-private-1.svg "Figure 2: The number of people for a test with total error at most one half. The private reports have the privacy parameter 1.")
>
> Figure 2: The number of people for a [test](testing-two-distributions.llms.md#def-two-distribution-test) with [total error](testing-two-distributions.llms.md#def-total-testing-error) at most one half. The private reports have the privacy parameter 1.

# 4 Exercises and sources

> **NOTE:**
>
> **Exercise 1 (Twice as many questions)** A survey with $k$ questions uses a split questionnaire with $b$ questions for each person. The investigators want to double the number of questions. They want the same [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) for each question, and each person still replies to $b$ questions.
>
> By what factor must the number of people grow?

> **NOTE:**
>
> *Solution 1*. Let $n$ be the number of people. By [Corollary 1](#cor-short-messages), the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) for each question is
>
> $$\frac{1}{k} \cdot\frac{k^2}{4 nb} = \frac{k}{4 nb}.
> \tag{20}$$
>
> So the number of people must double too.

> **NOTE:**
>
> **Exercise 2 (Better messages for more questions)** A survey has $n$ people and $k$ questions. Each person sends a message with $b$ [bits](entropy.llms.md#def-bit), and the investigators may choose what the message says. They want to add more and more questions without more people.
>
> Can they keep the [mean squared error](https://morrison-lab.github.io/sds/estimation.html#def-mse) for each question below $1 / 256$ for every number of questions?

> **NOTE:**
>
> *Solution 2*. No, the error for each question reaches $1 / 256$ when there are enough questions. We divide [Equation 13](#eq-short-messages) by $k$. The error for each question is at least the smaller of $k/ (316 nb)$ and $1 / 256$. The first number grows with $k$, and it reaches $1 / 256$ at $k= 316 nb/ 256$. For more questions than that, the [worst-case mean squared error](minimax-lower-bounds.llms.md#def-worst-case-mse) for each question is at least $1 / 256$. Other messages can change the constant $316$, but they cannot stop this growth.

> **NOTE:**
>
> **Exercise 3 (Stronger privacy)** In the setting of [Corollary 2](#cor-private-messages), a team of investigators changes the privacy parameter from $1$ to $0.1$.
>
> By what factor does the number of people grow if they keep the first number in the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) [Equation 14](#eq-private-messages) the same?

> **NOTE:**
>
> *Solution 3*. The first number in the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) depends on $n\varepsilon^2$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $\varepsilon$ falls by the factor $100$, so the number of people must grow by the factor $100$.

> **NOTE:**
>
> **Exercise 4 (Randomized response with stronger privacy)** A survey uses [randomized response](differential-privacy.llms.md#def-randomized-response) with one question for each person. The investigators change the privacy parameter from $1$ to $0.1$, as in [Exercise 3](#exr-private-factor).
>
> By what factor does the number of people grow if they keep the error in [Equation 15](#eq-private-messages-estimator) the same?

> **NOTE:**
>
> *Solution 4*. For the [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), the number of people is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $1 / \varepsilon^2 + 1/4$:
>
> $$\frac{1 / 0.1^2 + 1/4}{1 / 1^2 + 1/4} = \frac{100.25}{1.25} = 80.2.
> \tag{21}$$
>
> The factor is smaller than the $100$ of [Exercise 3](#exr-private-factor), because the sampling error of the true replies does not depend on the privacy.

> **NOTE:**
>
> *Remark 2* (Sources, and messages that depend on earlier messages). Section 10.4 of Duchi ([2026](#ref-duchi2026information)) proves such [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for more general studies, where people send several messages and can see the earlier messages of other people. [Corollary 1](#cor-short-messages) corresponds to result 10.4.6 there, and [Corollary 2](#cor-private-messages) corresponds to result 10.4.11. The book’s [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for private messages is stronger for a large privacy parameter, because it decreases like $1 / \varepsilon$ there. The proofs there use a strong [data](https://morrison-lab.github.io/sds/model-validation.html#def-data-set) processing [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) for the whole conversation. The proofs here need [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) messages, which makes them shorter and gives explicit constants.
>
> Section 10.2 of that book has more lower bounds for one parameter with private reports, and Duchi et al. ([2018](#ref-duchi2018minimax)) study private reports for many other problems.

# Further reading

> **NOTE:**
>
> - Duchi ([2026, secs. 10.2–10.4](#ref-duchi2026information)): [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) for studies that must keep each record private or send only short messages. A free copy is on [the author’s website](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf).
> - Duchi et al. ([2018](#ref-duchi2018minimax)): how privacy for each record raises the least error of an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate), in many examples.

# References

Duchi, John. 2026. *Information Theory, Learning, and Statistics*. <https://web.stanford.edu/~jduchi/projects/Duchi27.pdf>.

Duchi, John C., Michael I. Jordan, and Martin J. Wainwright. 2018. “Minimax Optimal Procedures for Locally Private Estimation.” *Journal of the American Statistical Association* 113 (521): 182–201. <https://doi.org/10.1080/01621459.2017.1389735>.

Back to top
