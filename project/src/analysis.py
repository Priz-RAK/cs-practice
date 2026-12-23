import numpy as np

from load_data import ROOT, load_data


def totals_by(rows, column):
    totals = {}
    for row in rows:
        key = row[column]
        totals[key] = totals.get(key, 0) + row["emissions_t_co2e"]
    return totals


def power_rows(rows):
    return [r for r in rows if r["sector_group"] == "power"
            and r["activity_unit"] == "MWh" and r["activity"] is not None]


def mean_intensity(rows):
    ratios = []
    for row in power_rows(rows):
        if row["activity"] > 0:
            ratios.append(row["emissions_t_co2e"] / row["activity"])
    return sum(ratios) / len(ratios)


def ranking(rows, column, title):
    totals = totals_by(rows, column)
    keys = sorted(totals, key=totals.get, reverse=True)
    lines = [f"\n{title} (млн т CO₂-экв.). Лидер — {keys[0]}."]
    for key in keys:
        group = [r for r in rows if r[column] == key]
        years = totals_by(group, "year")
        lines.append(f"{key}: {totals[key] / 1e6:.2f} за период, "
                     f"{years[min(years)] / 1e6:.2f} → {years[max(years)] / 1e6:.2f} за первый и последний год")
    return lines


def summarize(rows):
    years = totals_by(rows, "year")
    total = sum(years.values())
    countries = totals_by(rows, "country_code")
    change = (years[max(years)] / years[min(years)] - 1) * 100
    lines = [
        f"Строк: {len(rows)}",
        f"Объектов: {len({r['asset_id'] for r in rows})}",
        f"Выбросы за период: {total / 1e6:.2f} млн т CO₂-экв.",
        f"Среднее за год на объект: {total / len(rows):.2f} т CO₂-экв.",
        "\nГодовые выбросы (млн т CO₂-экв.)",
    ]
    for year in sorted(years):
        lines.append(f"{year}: {years[year] / 1e6:.2f}")
    lines.append(f"Изменение за период: {change:+.2f}%")
    lines += ranking(rows, "country_code", "Страны")
    lines += ranking(rows, "sector_group", "Отрасли")
    lines.append(f"\nИндонезия / Вьетнам по сумме выбросов: {countries['IDN'] / countries['VNM']:.2f}")
    lines.append(f"Среднее удельных выбросов электростанций при положительной выработке: "
                 f"{mean_intensity(rows):.4f} т CO₂-экв./МВт·ч")
    return lines


def numpy_stats(rows):
    values = np.array([r["emissions_t_co2e"] for r in rows])
    above_average = values[values > values.mean()]
    table = np.array([[r["activity"], r["emissions_t_co2e"]] for r in power_rows(rows)])
    return [
        "\nNumPy",
        f"Форма массива выбросов: {values.shape}",
        f"Среднее: {values.mean():.2f} т CO₂-экв.",
        f"Максимум: {values.max():.2f} т CO₂-экв.",
        f"Строк выше среднего: {len(above_average)}",
        f"Таблица электростанций (МВт·ч, т CO₂-экв.): {table.shape}",
        f"Первые три строки и два столбца:\n{table[:3, :2]}",
    ]


if __name__ == "__main__":
    data = load_data()
    answers = "\n".join(summarize(data) + numpy_stats(data))
    print(answers)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/answers.txt").write_text(answers + "\n", encoding="utf-8")
