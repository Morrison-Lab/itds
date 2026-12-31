sticky <- matrix(c(0.9, 0.1, 0.1, 0.9), nrow = 2)
reading <- matrix(c(0.9, 0.1, 0.1, 0.9), nrow = 2)
n_max <- 10

# Row r of `forward` belongs to one possible list of readings so far.
# Its two entries are the probabilities of that list together with
# each value of the latest toss.
forward <- matrix(c(0.5, 0.5), nrow = 1)
joint_bits <- numeric(n_max)
for (n in seq_len(n_max)) {
  if (n > 1) {
    forward <- forward %*% sticky
  }
  read_zero <- sweep(forward, 2, reading[, 1], `*`)
  read_one <- sweep(forward, 2, reading[, 2], `*`)
  forward <- rbind(read_zero, read_one)
  list_probs <- rowSums(forward)
  joint_bits[n] <- -sum(list_probs * log2(list_probs))
}
next_bits <- diff(c(0, joint_bits))
mean_bits <- joint_bits / seq_len(n_max)
