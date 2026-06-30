import os

os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(__file__), ".mplconfig"))

import numpy as np
import matplotlib.pyplot as plt

from plot_style import (
    BASELINE,
    INK,
    MUTE,
    PROXYCOT,
    PROXYCOT_DARK,
    apply_plot_style,
    save_figure,
    style_axes,
)

# Loong answer quality, scored 1-100 by GPT-5 mini.
groups = [
    "Qwen3-4B\nFinancial",
    "Qwen3-4B\nAcademic",
    "Gemma3-4B\nFinancial",
    "Gemma3-4B\nAcademic",
]
zero_shot = np.array([37.8, 24.9, 25.9, 3.6])
proxycot_rl = np.array([40.8, 42.5, 32.1, 24.3])

apply_plot_style(font_size=16)

fig, ax = plt.subplots(figsize=(10.4, 4.8), dpi=300)
x = np.arange(len(groups)) * 1.18
w = 0.32

ax.bar(
    x - w / 2,
    zero_shot,
    w,
    color=BASELINE,
    edgecolor="#FFFFFF",
    linewidth=0.6,
    zorder=3,
)
proxy_bars = ax.bar(
    x + w / 2,
    proxycot_rl,
    w,
    color=PROXYCOT,
    edgecolor=PROXYCOT_DARK,
    linewidth=0.7,
    zorder=3,
)

ax.set_ylim(0, 100)
ax.set_ylabel("Answer Quality", color=INK)
style_axes(ax, y_major=20, y_minor=10)
ax.margins(x=0.05)

for rect, value, base in zip(proxy_bars, proxycot_rl, zero_shot):
    ax.text(
        rect.get_x() + rect.get_width() / 2,
        value + 1.8,
        f"+{value - base:.1f}",
        ha="center",
        va="bottom",
        color=MUTE,
        fontsize=14,
    )

ax.set_xticks(x)
ax.set_xticklabels(groups, color=INK)

plt.tight_layout(pad=0.8)
save_figure(fig, "proxycot_loong")
