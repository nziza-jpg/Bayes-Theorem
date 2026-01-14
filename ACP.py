from scipy.stats import binom

probability = binom.pmf(2, 10, 0.5) + binom.pmf(3, 10, 0.5) + binom.pmf(4, 10, 0.5)
print(probability)
# Output the probability