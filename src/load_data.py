import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def load_data():
    rows = []
    with open(ROOT / "data/source.csv", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            row["year"] = int(row["year"])
            row["emissions_t_co2e"] = float(row["emissions_t_co2e"])
            if row["activity"]:
                row["activity"] = float(row["activity"])
            else:
                row["activity"] = None
            rows.append(row)
    return rows


if __name__ == "__main__":
    data = load_data()
    print("Строк:", len(data))
    print("Объектов:", len({row["asset_id"] for row in data}))
    print("Годы:", sorted({row["year"] for row in data}))
    print("Первый объект:", data[0]["name"])
