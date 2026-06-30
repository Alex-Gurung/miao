import os

os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(__file__), ".mplconfig"))

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from plot_style import (
    BASELINE,
    INK,
    MUTE,
    PROXYCOT,
    PROXYCOT_DARK,
    PROXYCOT_LIGHT,
    apply_plot_style,
    save_figure,
    style_axes,
    style_legend,
)

# SciTrek exact match on full contexts for Qwen3-4B-Instruct.
labels = ["Zero-Shot", "SFT", "SFT+CoT", "RLVR", "ProxyCoT\nZS", "ProxyCoT\nRL"]
values = [30.8, 19.5, 31.6, 32.9, 38.8, 46.5]

bar_colors = [BASELINE, BASELINE, BASELINE, BASELINE, PROXYCOT_LIGHT, PROXYCOT]
edge_colors = ["#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF", "#D98B67", PROXYCOT_DARK]
label_colors = [MUTE, MUTE, MUTE, MUTE, PROXYCOT_DARK, PROXYCOT_DARK]
label_weights = ["normal", "normal", "normal", "normal", "normal", "bold"]

apply_plot_style(font_size=16)

fig, ax = plt.subplots(figsize=(10.4, 4.8), dpi=300)
x = range(len(values))
bars = ax.bar(
    x,
    values,
    width=0.58,
    color=bar_colors,
    edgecolor=edge_colors,
    linewidth=0.7,
    zorder=3,
)

ax.set_ylim(0, 60)
ax.set_ylabel("SciTrek Exact Match (%)", color=INK)
style_axes(ax, y_major=20, y_minor=10, minor_linestyle="-")
ax.margins(x=0.04)

for rect, value, color, weight in zip(bars, values, label_colors, label_weights):
    ax.text(
        rect.get_x() + rect.get_width() / 2,
        value + 0.9,
        f"{value:.1f}",
        ha="center",
        va="bottom",
        color=color,
        fontweight=weight,
        fontsize=14,
    )

ax.set_xticks(list(x))
ax.set_xticklabels(labels)
for tick, color, weight in zip(ax.get_xticklabels(), label_colors, label_weights):
    tick.set_color(INK if color == MUTE else color)
    tick.set_fontweight(weight)

handles = [
    Patch(facecolor=BASELINE, edgecolor="#FFFFFF", label="Baselines"),
    Patch(facecolor=PROXYCOT_LIGHT, edgecolor="#D98B67", label="ProxyCoT-ZS"),
    Patch(facecolor=PROXYCOT, edgecolor=PROXYCOT_DARK, label="ProxyCoT-RL"),
]
legend = ax.legend(
    handles=handles,
    loc="upper left",
    bbox_to_anchor=(0.01, 0.99),
    ncol=3,
    frameon=True,
    fancybox=False,
    borderaxespad=0,
    handlelength=1.4,
    columnspacing=1.35,
)
style_legend(legend)

plt.tight_layout(pad=0.8)
save_figure(fig, "proxycot_scitrek")
