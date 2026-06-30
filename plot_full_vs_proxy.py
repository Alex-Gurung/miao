import os

os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(__file__), ".mplconfig"))

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from plot_style import (
    BASELINE,
    INK,
    MUTE,
    PROXY_CONTEXT,
    PROXY_CONTEXT_DARK,
    apply_plot_style,
    save_figure,
    style_axes,
    style_legend,
)

# Figure 1-style SciTrek comparison: full long contexts vs short proxy contexts.
models = ["Qwen3-4B", "Qwen3-235B", "Gemma3-4B", "Gemma3-27B", "o4-mini"]
full_context = np.array([30.8, 45.2, 5.2, 8.8, 50.0])
proxy_context = np.array([67.2, 72.7, 34.2, 60.8, 91.2])

apply_plot_style(font_size=16)

fig, ax = plt.subplots(figsize=(10.4, 4.8), dpi=300)
x = np.arange(len(models)) * 1.18
w = 0.32

ax.bar(
    x - w / 2,
    full_context,
    w,
    color=BASELINE,
    edgecolor="#FFFFFF",
    linewidth=0.6,
    zorder=3,
)
proxy_bars = ax.bar(
    x + w / 2,
    proxy_context,
    w,
    color=PROXY_CONTEXT,
    edgecolor=PROXY_CONTEXT_DARK,
    linewidth=0.7,
    zorder=3,
)

ax.set_ylim(0, 100)
ax.set_ylabel("SciTrek Exact Match (%)", color=INK)
style_axes(ax, y_major=20, y_minor=10, label_minor=False)
ax.margins(x=0.04)

for rect, proxy_value, full_value in zip(proxy_bars, proxy_context, full_context):
    ax.text(
        rect.get_x() + rect.get_width() / 2,
        proxy_value + 1.8,
        f"+{proxy_value - full_value:.0f}",
        ha="center",
        va="bottom",
        color=MUTE,
        fontsize=14,
    )

ax.set_xticks(x)
ax.set_xticklabels(models, color=INK)

handles = [
    Patch(facecolor=BASELINE, edgecolor="#FFFFFF", label="Full context (128K tokens)"),
    Patch(facecolor=PROXY_CONTEXT, edgecolor=PROXY_CONTEXT_DARK, label="Proxy context (<1k tokens)"),
]
legend = ax.legend(
    handles=handles,
    loc="upper left",
    bbox_to_anchor=(0.01, 0.99),
    ncol=2,
    frameon=True,
    fancybox=False,
    borderaxespad=0,
    handlelength=1.3,
    columnspacing=1.1,
)
style_legend(legend)

plt.tight_layout(pad=0.8)
save_figure(fig, "proxy_full_scitrek")
