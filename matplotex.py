import matplotlib.pyplot as plt
import numpy as np

# Generate 1000 points from standard normal
data = np.random.randn(1000)
print(data)

plt.hist(data, bins=30, density=True, alpha=0.6, color='skyblue')
plt.title('Standard Normal Distribution')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()
