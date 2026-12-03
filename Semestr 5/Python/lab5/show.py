import numpy as np
import matplotlib.pyplot as plt

s = np.loadtxt('samples.txt')

plt.plot(s,'-p')
plt.grid(True)
plt.show()