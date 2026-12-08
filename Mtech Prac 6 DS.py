import numpy as np
import matplotlib.pyplot as plt

# 1. Create random number generator
rng = np.random.default_rng(42)

# 2. Generate exponential population
population = rng.exponential(scale=10, size=10000)

# 3. Set sampling parameters
sample_size = 30
number_of_samples = 500

# 4. Calculate sample means
sample_means = []

for i in range(number_of_samples):
    sample = rng.choice(
        population,
        size=sample_size,
        replace=False
    )
    sample_means.append(sample.mean())

# 5. Convert list to NumPy array
sample_means = np.array(sample_means)

# 6. Display results
print("Population Mean:", population.mean())
print("Mean of Sample Means:", sample_means.mean())
print("Population Standard Deviation:", population.std())
print("SD of Sample Means:", sample_means.std())

theoretical_se = population.std() / np.sqrt(sample_size)
print("Theoretical Standard Error:", theoretical_se)

# 7. Plot original population distribution
plt.figure(figsize=(8, 5))
plt.hist(population, bins=60, density=True, edgecolor="black")
plt.title("Original Exponential Population")
plt.xlabel("Value")
plt.ylabel("Density")
plt.show()

# 8. Plot distribution of sample means
plt.figure(figsize=(8, 5))
plt.hist(sample_means, bins=40, density=True, edgecolor="black")
plt.title("Distribution of Sample Means (n=30)")
plt.xlabel("Sample Mean")
plt.ylabel("Density")
plt.show()

