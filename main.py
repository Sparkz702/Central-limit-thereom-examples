import numpy as np
import matplotlib.pyplot as plt

# population: uniform distribution
population = np.random.uniform(0, 1, 100000)

sample_means = []
for _ in range(1000):
    sample = np.random.choice(population, size=50)  # sample size = 50
    sample_means.append(np.mean(sample))

plt.hist(sample_means, bins=30, density=True, alpha=0.7)
plt.title("CLT from Uniform Distribution")
plt.show()
