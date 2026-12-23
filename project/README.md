# Выбросы промышленных объектов АСЕАН в 2021–2025 годах

Автор проекта — Priz-RAK.

Какие страны и отрасли дают наибольший объём выбросов среди объектов выборки и как изменились их выбросы с 2021 по 2025 год?

## Данные

Использован набор [ASEAN Power Plant, Mine & Factory Emissions](https://www.kaggle.com/datasets/danielaijdkx/asean-power-plant-mine-factory-emissions).
В [source.csv](data/source.csv) одна строка описывает один объект за один год. Подробности объединения двух исходных таблиц приведены в [описании данных](data/SOURCE.md).

## Запуск

Проект проверен на Python 3.12. Откройте терминал в папке `project` и выполните команды ниже.

```sh
python -m pip install -r requirements.txt
python -X utf8 src/analysis.py
python -X utf8 src/charts.py
```

В Windows после установки зависимостей оба скрипта можно запустить через `run.cmd`. Чтение файла можно проверить отдельно командой `python -X utf8 src/load_data.py`. Ожидается 18 210 строк, 3 642 объекта и пять лет наблюдений.

## Результаты

[Расчёты и вывод NumPy](results/answers.txt) · [Пять выводов](report.md) · [Дашборд DataLens](https://datalens.ru/hz63gqo8ug2qz-promyshlennye-vybrosy-asean-za-20212025-gody) · [Снимок дашборда](dashboard/dashboard.png) · [Вычисляемые поля](dashboard/README.md)

| Динамика по годам | Суммы по отраслям |
|---|---|
| ![Динамика](charts/by_year.png) | ![Отрасли](charts/by_sector.png) |
| ![Распределение](charts/histogram.png) | ![Электростанции](charts/scatter.png) |
