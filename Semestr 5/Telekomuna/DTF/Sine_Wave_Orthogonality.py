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


n = 16
fs = 16
n2 = 200
fs2 = 200
f_a = 1

t, a_cos = signal_generator(n, fs, [[f_a, 90, 1, 0]])
t2, a_cos2 = signal_generator(n2, fs2, [[f_a, 90, 1, 0]])

_, a_sin = signal_generator(n, fs, [[f_a, 0, 1, 0]])
_, a_sin2 = signal_generator(n2, fs2, [[f_a, 0, 1, 0]])

fig, ax = plt.subplots(4, 2, figsize=(10, 7))
fig.suptitle("Orthogonality of Sine and Cosine")
plt.subplots_adjust(bottom=0.22, hspace=0.5)


def update(val):
    f_b = int(s_freq.val)
    phi = s_phase.val

    _, b_cos = signal_generator(n, fs, [[f_b, 90 + phi, 1, 0]])
    _, b_cos2 = signal_generator(n2, fs2, [[f_b, 90 + phi, 1, 0]])

    _, b_sin = signal_generator(n, fs, [[f_b, phi, 1, 0]])
    _, b_sin2 = signal_generator(n2, fs2, [[f_b, phi, 1, 0]])

    # lewa strona - cosinus
    ax[0, 0].clear()
    ax[0, 0].plot(t2, b_cos2, 'r', alpha=0.5)
    ax[0, 0].plot(t, b_cos, 'ro', markersize=3)
    ax[0, 0].axhline(0, color='gray', linewidth=0.5)
    ax[0, 0].set_ylim(-1.2, 1.2)
    ax[0, 0].grid(True, alpha=0.3)

    ax[1, 0].clear()
    ax[1, 0].plot(t2, a_cos2, 'r', alpha=0.5)
    ax[1, 0].plot(t, a_cos, 'ro', markersize=3)
    ax[1, 0].axhline(0, color='gray', linewidth=0.5)
    ax[1, 0].set_ylim(-1.2, 1.2)
    ax[1, 0].grid(True, alpha=0.3)

    ax[2, 0].clear()
    ax[2, 0].plot(t2, a_cos2 * b_cos2, 'gray')
    ax[2, 0].plot(t, a_cos * b_cos, 'o', color='brown', markersize=3)
    ax[2, 0].fill_between(t2, a_cos2 * b_cos2, 0, color='gray', alpha=0.2)
    ax[2, 0].axhline(0, color='gray', linewidth=0.5)
    ax[2, 0].set_ylim(-1.2, 1.2)
    ax[2, 0].grid(True, alpha=0.3)

    dot_cos = np.dot(a_cos, b_cos)
    ax[3, 0].clear()
    ax[3, 0].axvline(0, color='gray', linewidth=0.5)
    ax[3, 0].plot([0, dot_cos], [0, 0], color='brown', linewidth=3)
    ax[3, 0].plot(dot_cos, 0, 'o', color='brown', markersize=5)
    ax[3, 0].set_xlim(-20, 20)
    ax[3, 0].set_yticks([])
    ax[3, 0].set_title(f"Dot Product: {dot_cos:.2f}")

    # prawa strona - sinus
    ax[0, 1].clear()
    ax[0, 1].plot(t2, b_sin2, 'g', alpha=0.5)
    ax[0, 1].plot(t, b_sin, 'go', markersize=3)
    ax[0, 1].axhline(0, color='gray', linewidth=0.5)
    ax[0, 1].set_ylim(-1.2, 1.2)
    ax[0, 1].grid(True, alpha=0.3)

    ax[1, 1].clear()
    ax[1, 1].plot(t2, a_sin2, 'g', alpha=0.5)
    ax[1, 1].plot(t, a_sin, 'go', markersize=3)
    ax[1, 1].axhline(0, color='gray', linewidth=0.5)
    ax[1, 1].set_ylim(-1.2, 1.2)
    ax[1, 1].grid(True, alpha=0.3)

    ax[2, 1].clear()
    ax[2, 1].plot(t2, a_sin2 * b_sin2, 'gray')
    ax[2, 1].plot(t, a_sin * b_sin, 'o', color='brown', markersize=3)
    ax[2, 1].fill_between(t2, a_sin2 * b_sin2, 0, color='gray', alpha=0.2)
    ax[2, 1].axhline(0, color='gray', linewidth=0.5)
    ax[2, 1].set_ylim(-1.2, 1.2)
    ax[2, 1].grid(True, alpha=0.3)

    dot_sin = np.dot(a_sin, b_sin)
    ax[3, 1].clear()
    ax[3, 1].axvline(0, color='gray', linewidth=0.5)
    ax[3, 1].plot([0, dot_sin], [0, 0], color='brown', linewidth=3)
    ax[3, 1].plot(dot_sin, 0, 'o', color='brown', markersize=5)
    ax[3, 1].set_xlim(-20, 20)
    ax[3, 1].set_yticks([])
    ax[3, 1].set_title(f"Dot Product: {dot_sin:.2f}")

    fig.canvas.draw_idle()


ax_phase = plt.axes([0.3, 0.1, 0.4, 0.03])
s_phase = Slider(ax_phase, "Phase Shift", 0, 360, valinit=0, valstep=1)

ax_freq = plt.axes([0.3, 0.04, 0.4, 0.03])
s_freq = Slider(ax_freq, "Frequency [Hz]", 1, 6, valinit=3, valstep=[1, 2, 3, 4, 5, 6])

s_phase.on_changed(update)
s_freq.on_changed(update)

update(0)
plt.show()