import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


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
n2 = 400
fs2 = 400
#f = 2

parametry = [
    [2, 0, 1, 0],
    [3 * 2, 0, 1/3, 0],
    [5 * 2, 0, 1/5, 0]
]

t, x = signal_generator(n, fs, parametry)
t2, x2 = signal_generator(n2, fs2, parametry)

fig, ax = plt.subplots(4, 1, figsize=(10, 7.5))
fig.suptitle("Orthogonality of Sine and Cosine")
plt.subplots_adjust(bottom=0.2, hspace=0.65)


def update(val):
    f_b = int(s_freq.val)
    phi = s_phase.val

    _, b_sin = signal_generator(n, fs, [[f_b, phi, 1, 0]])
    _, b_sin2 = signal_generator(n2, fs2, [[10, phi, 1, 0]])

    # prawa strona - sinus
    ax[0].clear()
    #ax[0].plot(t2, b_sin2, 'g', alpha=0.5)
    ax[0].plot(t, b_sin, 'go', markersize=3)
    ax[0].axhline(0, color='gray', linewidth=0.5)
    ax[0].set_ylim(-1.3, 1.3)
    ax[0].grid(True, alpha=0.3)

    ax[1].clear()
    ax[1].plot(t2, x2, 'g', alpha=0.5)
    ax[1].plot(t, x, 'go', markersize=3)
    ax[1].axhline(0, color='gray', linewidth=0.5)
    ax[1].set_ylim(-1.3, 1.3)
    ax[1].grid(True, alpha=0.3)

    ax[2].clear()
    #ax[2].plot(t2, x2 * b_sin2, 'gray')
    ax[2].plot(t, x * b_sin, 'o', color='brown', markersize=3)
    #ax[2].fill_between(t2, x2 * b_sin2, 0, color='gray', alpha=0.2)
    ax[2].axhline(0, color='gray', linewidth=0.5)
    ax[2].set_ylim(-1.3, 1.3)
    ax[2].grid(True, alpha=0.3)

    dot_sin = np.dot(x, b_sin)
    ax[3].clear()
    ax[3].axvline(0, color='gray', linewidth=0.5)
    ax[3].plot([0, dot_sin], [0, 0], color='brown', linewidth=3)
    ax[3].plot(dot_sin, 0, 'o', color='brown', markersize=5)
    ax[3].set_xlim(-20, 20)
    ax[3].set_yticks([])
    ax[3].set_title(f"Dot Product: {dot_sin:.2f}")

ax_phase = plt.axes([0.3, 0.09, 0.4, 0.03])
s_phase = Slider(ax_phase, "Phase Shift", 0, 360, valinit=0, valstep=1)

ax_freq = plt.axes([0.3, 0.04, 0.4, 0.03])
s_freq = Slider(ax_freq, "Frequency [Hz]", 2, 10, valinit=3, valstep=[2, 4, 6, 8, 10])

s_phase.on_changed(update)
s_freq.on_changed(update)

update(0)
plt.show()