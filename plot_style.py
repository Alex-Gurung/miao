import os

os.environ.setdefault("MPLCONFIGDIR", os.path.join(os.path.dirname(__file__), ".mplconfig"))

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

BASELINE = "#B8BCC2"
BASELINE_DARK = "#6B7280"
GRID_MAJOR = "#E5E7EB"
GRID_MINOR = "#ECEFF3"
INK = "#1F2933"
MUTE = "#5F6673"
SPINE = "#D1D5DB"

# Use coral/red for ProxyCoT methods, not for generic proxy-context inputs.
PROXYCOT = "#E76F51"
PROXYCOT_DARK = "#C4513A"
PROXYCOT_LIGHT = "#F4A582"
PROXY_CONTEXT = "#E8896A"
PROXY_CONTEXT_DARK = "#C7654B"


def apply_plot_style(font_size=13):
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": font_size,
        "axes.labelsize": font_size + 2,
        "xtick.labelsize": font_size,
        "ytick.labelsize": font_size,
        "legend.fontsize": font_size,
        "axes.edgecolor": SPINE,
        "axes.linewidth": 0.9,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def style_axes(
    ax,
    y_major=20,
    y_minor=None,
    grid=True,
    label_minor=True,
    minor_linestyle=(0, (3, 4)),
):
    label_size = plt.rcParams["ytick.labelsize"]
    ax.tick_params(axis="both", which="major", length=0, colors=MUTE)
    ax.tick_params(axis="y", which="major", labelsize=label_size)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(y_major))
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%g"))

    if grid:
        ax.grid(axis="y", which="major", color=GRID_MAJOR, linewidth=0.8, zorder=0)

    if y_minor is not None:
        ax.yaxis.set_minor_locator(mticker.MultipleLocator(y_minor))
        ax.tick_params(
            axis="y",
            which="minor",
            length=0,
            colors=MUTE,
            labelleft=label_minor,
            labelsize=label_size,
        )
        if label_minor:
            ax.yaxis.set_minor_formatter(mticker.FormatStrFormatter("%g"))
        if grid:
            ax.grid(
                axis="y",
                which="minor",
                color=GRID_MINOR,
                linewidth=0.7,
                linestyle=minor_linestyle,
                zorder=0,
            )

    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(SPINE)
    ax.spines[["left", "bottom"]].set_linewidth(0.9)


def style_legend(legend):
    frame = legend.get_frame()
    frame.set_facecolor("white")
    frame.set_edgecolor(SPINE)
    frame.set_linewidth(0.9)
    frame.set_alpha(1)
    for text in legend.get_texts():
        text.set_color(INK)


def save_figure(fig, stem):
    fig.savefig(f"{stem}.png", bbox_inches="tight", dpi=300, facecolor="white")
    fig.savefig(f"{stem}.svg", bbox_inches="tight", facecolor="white")
    fig.savefig(f"{stem}.pdf", bbox_inches="tight", facecolor="white")
