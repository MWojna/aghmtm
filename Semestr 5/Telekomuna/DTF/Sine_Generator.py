import numpy as np
import matplotlib.pyplot as plt


def signal_generator(n, fs, tabela):
    t = np.arange(n) / fs
    sygnal = 0

    for row in tabela:
        f = row[0]
        faza = row[1] * np.pi / 180
        amp = row[2]
        offset = row[3]

        sygnal += amp * np.sin(2 * np.pi * f * t + faza) + offset

    return t, sygnal


# [freq, phase_shift, amplitude, offset]
parametry = [
    [2, 0, 1, 0],
    [3 * 2, 0, 1/3, 0],
    [5 * 2, 0, 1/5, 0]
]

t, y = signal_generator(2000, 2000, parametry)

plt.plot(t, y)
plt.grid(True)
plt.show()