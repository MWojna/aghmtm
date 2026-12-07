import matplotlib.pyplot as plt
import numpy as np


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


n = 200
fs = 100
n2 = 800
fs2 = 400
k = fs / n

parametry = [[2, 0, 1, 0], 
             [3 * 2, 0, 1 / 3, 0], 
             [5 * 2, 0, 1 / 5, 0]]

t, x = signal_generator(n, fs, parametry)
t2, x2 = signal_generator(n2, fs2, [[10, 90, 1, 0]])

czestotliwosci = np.arange(n) * k
dot_products = []

for f_b in czestotliwosci:
  t_b, b = signal_generator(n, fs, [[f_b, 90, 1, 0]])
  dot_products.append(np.dot(x, b))

fig, ax_spec = plt.subplots(figsize=(10, 5))


def update(val):
  t_b, b_sin = signal_generator(n, fs, [[f_b, 10, 1, 0]])
  t_b2, b_sin2 = signal_generator(n2, fs2, [[f_b, 2, 1, 0]])

  ax_spec.clear()
  ax_spec.stem(czestotliwosci, dot_products)
  ax_spec.grid(True, alpha=0.3)

  fig.canvas.draw_idle()


update(0)
plt.show()