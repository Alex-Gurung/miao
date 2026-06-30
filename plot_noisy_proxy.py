import os

os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(__file__), ".mplconfig"))

import matplotlib.pyplot as plt

from plot_style import (
    INK,
    MUTE,
    PROXYCOT,
    PROXYCOT_DARK,
    apply_plot_style,
    save_figure,
    style_axes,
)

# Table 10, SciTrek: ProxyCoT-RL trained with injected proxy-context noise.
labels = ["1:0 (Clean)", "1:1", "1:2", "1:5 (Noisy)"]
exact_match = [91.5, 91.3, 89.9, 85.3]

apply_plot_style(font_size=16)

fig, ax = plt.subplots(figsize=(10.4, 4.8), dpi=300)
x = range(len(labels))
ax.plot(
    x,
    exact_match,
    color=PROXYCOT,
    marker="o",
    markersize=8,
    markerfacecolor=PROXYCOT,
    markeredgecolor=PROXYCOT_DARK,
    markeredgewidth=0.8,
    linewidth=2.2,
    zorder=3,
)

ax.set_ylim(50, 100)
ax.set_xlim(-0.3, len(labels) - 0.7)
ax.set_ylabel("SciTrek Exact Match (%)", color=INK)
ax.set_xlabel("Oracle : Noise", color=INK, labelpad=14)
style_axes(ax, y_major=20, y_minor=10)

ax.set_xticks(list(x))
ax.set_xticklabels(labels, color=INK)
for tick in ax.get_yticklabels():
    tick.set_color(MUTE)

plt.tight_layout(pad=0.8)
save_figure(fig, "proxycot_noisy_proxy")
