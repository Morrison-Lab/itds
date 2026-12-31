# Information Theory for Data Science

Code

Published

Last modified: 2026-12-31 00:11:40 (PST)

## Welcome

Information theory quantifies uncertainty and information: how many [bits](entropy.llms.md#def-bit) a message needs, how much one [random variable](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) tells us about another, and how fast data can cross a noisy channel. Data science uses its quantities directly: [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) is the quantity that [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression) and neural networks minimize, [Kullback–Leibler divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) links the fit of a model to the data it describes, and [mutual information](mutual-information.llms.md#def-mutual-information) drives the [information gain](mutual-information.llms.md#def-information-gain) of decision trees.

These notes gather the information theory that data science courses use. They are new.

A planned topic still to come is [channel codes](channel-capacity.llms.md#def-channel-code) that approach [capacity](channel-capacity.llms.md#def-channel-capacity).

[Entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) and [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) are defined in [*Probability for Data Science*](https://morrison-lab.github.io/pds/entropy.html#sec-entropy); pages here link to those definitions rather than repeating them. Computational complexity has its own library, [*Algorithmic Computability and Complexity*](https://morrison-lab.github.io/acc/). [Kolmogorov complexity](https://morrison-lab.github.io/acc/kolmogorov-complexity.html), which relates the shortest description of a single string to [Shannon entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy), is covered there.

## Pages

### Measuring information

- [Surprisal and conditional entropy](entropy.llms.md): [surprisal](https://morrison-lab.github.io/pds/entropy.html#def-surprisal) and its units, and [joint](entropy.llms.md#def-joint-entropy) and [conditional entropy](entropy.llms.md#def-conditional-entropy)
- [Mutual information and questions](mutual-information.llms.md): [mutual information](mutual-information.llms.md#def-mutual-information), the [information gain](mutual-information.llms.md#def-information-gain) of decision trees, and how much a question can tell us
- [Chain rules and stationary sequences](chain-rules.llms.md): the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality), and text read forward and backward
- [Entropy rate](entropy-rate.llms.md): the [entropy rate](entropy-rate.llms.md#def-entropy-rate) of a [stationary sequence](chain-rules.llms.md#def-stationary-sequence), and its [formula for a Markov chain](entropy-rate.llms.md#thm-entropy-rate-markov)
- [Min-entropy](min-entropy.llms.md): the [min-entropy](min-entropy.llms.md#def-min-entropy), which measures how hard a [value](https://morrison-lab.github.io/pds/random-variables.html#def-realization) is to guess in one try

### Coding

- [Source coding](source-coding.llms.md): the source coding [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem), and [cross-entropy](https://morrison-lab.github.io/pds/entropy.html#def-cross-entropy) as the cost of coding with a code built for the wrong source
- [Typical sets and the asymptotic equipartition property](typical-sets.llms.md): why a long [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) is almost always in a small [typical set](typical-sets.llms.md#def-typical-set), and why the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is the shortest length per value for a [fixed-length code](typical-sets.llms.md#def-fixed-length-code) that rarely fails
- [Huffman codes](huffman-codes.llms.md): [prefix codes](huffman-codes.llms.md#def-prefix-code), the [Huffman code](huffman-codes.llms.md#def-huffman-code) and its optimality, and its length within one [bit](entropy.llms.md#def-bit) of the entropy
- [Stream codes](stream-codes.llms.md): the [arithmetic code](stream-codes.llms.md#def-arithmetic-code) and the [Lempel–Ziv code](stream-codes.llms.md#def-lempel-ziv-code)
- [Minimum description length](minimum-description-length.llms.md): how to choose a model by counting the [bits](entropy.llms.md#def-bit) that describe the model and the bits that describe the data under it
- [Choosing between models by their divergence](model-selection-divergence.llms.md): why a fitted model looks better on its own sample than on new data, and how AIC corrects this to compare models by their Kullback–Leibler divergence
- [Channel capacity](channel-capacity.llms.md): [discrete memoryless channels](channel-capacity.llms.md#def-channel), the [capacity](channel-capacity.llms.md#def-channel-capacity) of the [binary symmetric channel](channel-capacity.llms.md#def-binary-symmetric-channel) and the [binary erasure channel](channel-capacity.llms.md#def-binary-erasure-channel), and the noisy-channel coding theorem
- [Random codes](random-codes.llms.md): a proof that some code sends at any [rate](channel-capacity.llms.md#def-code-rate) below [capacity](channel-capacity.llms.md#def-channel-capacity) with as few errors as we like
- [Gaussian channels](gaussian-channel.llms.md): how many [bits](entropy.llms.md#def-bit) get through [Gaussian](https://morrison-lab.github.io/pds/random-variables.html#def-normal) noise, and how much more power each extra bit needs
- [Lossy compression](lossy-compression.llms.md): how few [bits](entropy.llms.md#def-bit) a copy needs when some mistakes are allowed
- [Error-correcting codes](error-correcting-codes.llms.md): [Hamming distance](error-correcting-codes.llms.md#def-hamming-distance), the Hamming and [Reed–Solomon codes](error-correcting-codes.llms.md#def-reed-solomon-code), and how [locally decodable codes](error-correcting-codes.llms.md#def-locally-decodable) lead to hardness amplification and the PCP theorem
- [Perfect secrecy](perfect-secrecy.llms.md): how much a ciphertext can reveal about a message, and how much key a cipher needs to reveal nothing
- [Reed–Solomon codes and list decoding](reed-solomon-codes.llms.md): how a decoder can return a short list of messages when too many symbols are corrupted to single one out
- [Low-density parity-check codes](ldpc-codes.llms.md): codes whose checks each involve only a few positions, and a decoder that flips one position at a time

### Statistics

- [KL divergence and maximum likelihood](kl-divergence.llms.md): why the model that a [maximum likelihood estimate](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) picks is the one that wastes the fewest [bits](entropy.llms.md#def-bit)
- [Variational inference](variational-inference.llms.md): how to replace a [posterior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) that is too hard to compute with a simpler stand-in
- [Testing between two distributions](testing-two-distributions.llms.md): the least [total error of a test](testing-two-distributions.llms.md#def-total-testing-error), Pinsker’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality), and the number of [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) that a [test](testing-two-distributions.llms.md#def-two-distribution-test) needs
- [f-divergences](f-divergences.llms.md): one definition that covers the total variation distance, the Kullback–Leibler divergence, the chi-squared divergence, and the squared Hellinger distance, and why processing data cannot increase any of them
- [Inequalities between divergences](divergence-inequalities.llms.md): which of the total variation, Hellinger, Kullback–Leibler, and chi-squared divergences give bounds on the others, and how many observations a test needs in terms of the Hellinger distance
- [Fano’s inequality](fano-inequality.llms.md): how often a [guess](fano-inequality.llms.md#def-guess) among many possibilities must be wrong, and how the [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) needed grow with their number
- [Minimax lower bounds](minimax-lower-bounds.llms.md): an error that every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator) must have for some value of the parameter, by the methods of Le Cam, Fano, and Assouad
- [Assouad’s method](assouad-method.llms.md): lower bounds for many unknown numbers at once, with groups of different sizes, logistic regression, and an unknown curve
- [Strong data processing inequalities](strong-data-processing.llms.md): how much a noisy channel shrinks distances and divergences, and how many more observations noisy data need
- [Fisher information and the Van Trees inequality](van-trees-inequality.llms.md): a [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on the average error of every [estimator](https://morrison-lab.github.io/sds/estimation.html#def-estimator), from the [expected information](https://morrison-lab.github.io/sds/intro-MLEs.html#def-einf) in the data
- [Designing informative experiments](experimental-design.llms.md): how to choose an experiment by the information that it is expected to give, and how this choice leads to D-optimal designs for measurements with Gaussian noise
- [Maximum entropy and exponential families](maximum-entropy.llms.md): the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) with the largest [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) for a given [mean](https://morrison-lab.github.io/pds/expectation.html#def-expectation), and its link to [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle)
- [PAC-Bayes bounds and adaptive data analysis](pac-bayes-bounds.llms.md): how far a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) can be from its target when we choose it after seeing the data
- [Lower bounds from f-divergences](divergence-lower-bounds.llms.md): how the mean of any function of the data gives a lower bound on an f-divergence, and how the chi-squared divergence limits the variance of an unbiased estimator
- [Concentration inequalities](concentration-inequalities.llms.md): how likely a [sample mean](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-sample-mean) is to be far from the mean that it estimates
- [Martingales and bounded differences](bounded-differences.llms.md): how likely a function of a sample, such as the entropy of the sample fractions, is to be far from its mean
- [Uniform laws and M-estimation](uniform-laws.llms.md): how far a whole set of sample means can be from their true values at once, and what this says about an estimator that minimizes an average loss
- [Differential privacy](differential-privacy.llms.md): how to publish a result without revealing much about one person, and how many more [observations](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) this needs
- [Lower bounds for private and short messages](constrained-lower-bounds.llms.md): how much accuracy a study loses when each person sends only a few bits or a private report
- [Proper scoring rules and calibration](proper-scoring-rules.llms.md): how to score a [forecast](proper-scoring-rules.llms.md#def-probability-forecast) that is a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), and what the score shows about the forecaster’s information
- [Loss functions and generalized entropy](loss-functions-and-entropy.llms.md): how each [loss function](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) has an [entropy](loss-functions-and-entropy.llms.md#def-loss-entropy) of its own, and how every [proper scoring rule](proper-scoring-rules.llms.md#def-proper-scoring-rule) comes from a convex function
- [Surrogate losses for classification](surrogate-losses.llms.md): why minimizing a convex [margin loss](surrogate-losses.llms.md#def-margin-loss), such as the logistic loss, also brings the classification error close to its smallest possible value, and how [Pinsker’s inequality](testing-two-distributions.llms.md#thm-pinsker) bounds the difference
- [Online learning with the logarithmic loss](online-learning.llms.md): how a [mixture](online-learning.llms.md#def-mixture-forecaster) of forecasters does almost as well as the best of them on every sequence, why the least worst [regret](online-learning.llms.md#def-regret) is the logarithm of the [Shtarkov sum](online-learning.llms.md#def-shtarkov-sum), and why the least average [redundancy](online-learning.llms.md#def-redundancy) is a [mutual information](mutual-information.llms.md#def-mutual-information)
- [Exponential weights, and learning from a sample](exponential-weights.llms.md): how [exponential weights](exponential-weights.llms.md#def-exponential-weights) do almost as well as the best expert for every bounded loss, and why the average of [sequential forecasts](online-learning.llms.md#def-sequential-forecaster) learns a distribution from a sample
- [Feature selection](feature-selection.llms.md): choosing [features](https://morrison-lab.github.io/sds/model-validation.html#def-feature) by their [mutual information](mutual-information.llms.md#def-mutual-information) with an outcome, and why its [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) is too high

## University courses on these topics

Stanford’s information theory courses cover many of the topics above, and they publish their course pages:

- [EE 276, *Information Theory*](https://web.stanford.edu/class/ee276/) (Tsachy Weissman) covers [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) and [mutual information](mutual-information.llms.md#def-mutual-information), the asymptotic equipartition property, [prefix codes](huffman-codes.llms.md#def-prefix-code) and [Huffman codes](huffman-codes.llms.md#def-huffman-code), [channel capacity](channel-capacity.llms.md#def-channel-capacity) and the [channel coding theorem](channel-capacity.llms.md#thm-channel-coding), and lossy compression. Its [reading page](https://web.stanford.edu/class/ee276/reading.html) lists books and the founding papers of the field.

- [EE 274, *Data Compression, Theory and Applications*](https://stanforddatacompressionclass.github.io/Fall22/) covers entropy coding and how tools such as gzip and bzip2 work, then lossy coding of pictures and video.

- [Stats 311/EE 377, *Information Theory and Statistics*](https://web.stanford.edu/class/ee377/) (John Duchi) applies these tools to statistics and machine learning. It covers:

  - [KL divergence](https://morrison-lab.github.io/pds/entropy.html#def-kl-divergence) and other [divergences](https://morrison-lab.github.io/pds/entropy.html#def-divergence)
  - the [data processing inequality](chain-rules.llms.md#thm-data-processing-inequality)
  - concentration inequalities and PAC-Bayes [bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound)
  - differential privacy
  - [lower bounds](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) on [estimation error](https://morrison-lab.github.io/sds/estimation.html#def-estimation-error), by the methods of Le Cam, Fano and Assouad
  - proper [loss functions](https://morrison-lab.github.io/pds/loss-risk.html#def-loss-function) and calibration

  Its textbook, Duchi’s *Information Theory, Learning, and Statistics*, is a draft that Cambridge University Press lets him keep [free online](https://web.stanford.edu/~jduchi/projects/Duchi27.pdf) before publication, as the course’s [book page](https://web.stanford.edu/class/ee377/book.html) explains. An earlier version, Duchi’s *Lecture Notes on Statistics and Information Theory* (2023), is still [online at the course’s site](https://web.stanford.edu/class/stats311/lecture-notes.pdf).

The courses’ own notes, slides and textbook draft carry no license, so these notes link to them and do not reuse their text.

## Related courses at Western Washington University

Two courses in the catalog of Western Washington University cover neighboring topics:

- [M/CS 478, *Fundamentals of Cryptography* (Fall 2024 syllabus)](https://faculty.sarkara.wwu.edu/478%28Fall2024%29syll.pdf) (4 credits) is an introduction to mathematical cryptography. It covers classical cryptosystems, the RSA and ElGamal cryptosystems, Diffie-Hellman key exchange, digital signature schemes, and an introduction to complexity theory.
- [EECE 565, *Signal Estimation and Detection*](https://morrison-lab.github.io/swc/course/EECE-565.html) (4 credits) covers [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) [unbiased estimators](https://morrison-lab.github.io/sds/estimation.html#def-unbiased) and the Cramér-Rao [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound), [maximum likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-mle) and Bayesian estimation, Kalman filtering, and hypothesis testing with generalized [likelihood ratio tests](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lrt-stat).

## Further reading

- Dave’s [review of MacKay’s *Information Theory, Inference, and Learning Algorithms*](https://dfd.github.io/mackay-itila/) (2024) describes how the book connects compression, noisy-channel coding and neural networks.
- David MacKay’s [*Information Theory, Pattern Recognition, and Neural Networks* lecture playlist](https://www.youtube.com/playlist?list=PLruBu5BI5n4aFpG32iMbdWoRVAA-Vcso6) (University of Cambridge, YouTube) has sixteen lectures covering the core of his book ([MacKay 2003](#ref-mackay2003information)).

## Using these notes in another site

Course sites link to these pages by URL; they do not include this repository as a git submodule. A host site that keeps a copy of this repository at its root, named `ids`, can still include fragments with paths that start with `ids/`. This site includes its own fragments the same way, through a `ids` symlink that points at the repository root.

Quarto resolves `@id` cross-references only within one rendered page, so a host site that links to a result here uses an explicit link to the page and anchor.

Back to top

## References

MacKay, David J. C. 2003. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.
