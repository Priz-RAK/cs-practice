# Выбросы промышленных объектов АСЕАН в 2021–2025 годах

Автор проекта — Кабанов Даниил Ильич КН-2

Какие страны и отрасли дают наибольший объём выбросов среди объектов выборки и как изменились их выбросы с 2021 по 2025 год?

## Данные

Использован набор [ASEAN Power Plant, Mine & Factory Emissions](https://www.kaggle.com/datasets/danielaijdkx/asean-power-plant-mine-factory-emissions).
В [source.csv](data/source.csv) одна строка описывает один объект за один год. Таблицы `asset_emissions.csv` и `assets.csv` объединены по `asset_id`. Автор набора — danielaijdkx, лицензия [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Запуск

Проект проверен на Python 3.12. Откройте терминал в папке `project` и выполните команды ниже.

```sh
python -m pip install numpy==2.2.6 matplotlib==3.10.3
python -X utf8 src/analysis.py
python -X utf8 src/charts.py
```

Чтение файла можно проверить отдельно командой `python -X utf8 src/load_data.py`. Ожидается 18 210 строк, 3 642 объекта и пять лет наблюдений.

## Результаты

[Расчёты и вывод NumPy](results/answers.txt) · [Пять выводов](report.md) · [Дашборд DataLens](https://datalens.ru/hz63gqo8ug2qz-promyshlennye-vybrosy-asean-za-20212025-gody) · [Снимок дашборда](dashboard/dashboard.png)

| Динамика по годам | Суммы по отраслям |
|---|---|
| ![Динамика](charts/by_year.png) | ![Отрасли](charts/by_sector.png) |
| ![Распределение](charts/histogram.png) | ![Электростанции](charts/scatter.png) |
