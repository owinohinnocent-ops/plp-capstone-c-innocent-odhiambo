
# Processed Data

This folder will contain the cleaned and analysis-ready datasets generated during the data preparation phase.

The processed datasets will be created from the original files stored in `data/raw/`.

Planned processed files:

- `cleaned_food_prices.csv` – cleaned food price observations.
- `cleaned_markets.csv` – validated market information.

The original raw datasets will remain unchanged.

Data cleaning and validation will be documented in `notebooks/01_cleaning.ipynb` and implemented using reusable functions in `src/cleaning.py`.
