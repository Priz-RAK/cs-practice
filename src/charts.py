import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analysis import totals_by, power_rows
from load_data import ROOT, load_data


TEAL = "#00796C"
BLUE = "#25486B"


def chart(title, x, y):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.set_title(title, loc="left", fontsize=16, color=BLUE, weight="bold", pad=18)
    ax.set_xlabel(x, labelpad=10)
    ax.set_ylabel(y, labelpad=10)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#DFE7ED")
    return fig, ax


def save(fig, name):
    (ROOT / "charts").mkdir(exist_ok=True)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def by_year(rows):
    totals = totals_by(rows, "year")
    years = sorted(totals)
    values = [totals[y] / 1e6 for y in years]
    fig, ax = chart("Годовые выбросы объектов АСЕАН", "Год", "Млн т CO₂-экв.")
    ax.plot(years, values, color=TEAL, marker="o", linewidth=3, markersize=8)
    ax.set_xticks(years)
    ax.margins(y=0.16, x=0.08)
    for year, value in zip(years, values):
        ax.annotate(f"{value:.1f}", (year, value), xytext=(0, 12),
                    textcoords="offset points", ha="center", color=BLUE)
    save(fig, "by_year.png")


def by_sector(rows):
    names = {"power": "Электроэнергия", "manufacturing": "Обрабатывающая\nпромышленность",
             "mining": "Добыча руд\nи угля", "fossil_fuel_operations": "Нефть и газ",
             "waste": "Отходы"}
    totals = totals_by(rows, "sector_group")
    sectors = sorted(totals, key=totals.get, reverse=True)
    fig, ax = chart("Выбросы по отраслям за 2021–2025 годы", "Отрасль", "Млн т CO₂-экв.")
    bars = ax.bar([names[s] for s in sectors], [totals[s] / 1e6 for s in sectors],
                  color=[TEAL] + [BLUE] * (len(sectors) - 1), width=0.65)
    ax.bar_label(bars, fmt="%.1f", padding=5)
    ax.set_ylim(0, max(totals.values()) / 1e6 * 1.15)
    save(fig, "by_sector.png")


if __name__ == "__main__":
    data = load_data()
    by_year(data)
    by_sector(data)

