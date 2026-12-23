# Источник данных

[ASEAN Power Plant, Mine & Factory Emissions](https://www.kaggle.com/datasets/danielaijdkx/asean-power-plant-mine-factory-emissions), автор на Kaggle — danielaijdkx. Лицензия [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Дата загрузки — 14 декабря 2026 года.

В source.csv сохранены все столбцы asset_emissions.csv. По ключу asset_id из assets.csv добавлены name, country_code, sector_group, subsector и asset_type. Одна строка соответствует одному объекту за один год. Для каждого из 3 642 объектов есть пять записей за 2021–2025 годы. Значения emissions_t_co2e сохранены без округления.

Выбросы измеряются в тоннах CO₂-эквивалента за год с горизонтом оценки 100 лет. Суммы по странам охватывают только объекты выборки. В 40 строках с закрытыми подробностями выбросы известны, а поля активности и мощности пусты. Для сравнения выработки и выбросов электростанций отберите строки с activity_unit = MWh. У других производств единицы отличаются.
