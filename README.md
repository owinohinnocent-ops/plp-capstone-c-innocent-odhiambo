# Analysis of Food Price Trends and Market Differences in Kenya (2006–2026)

## 1. Project Overview

This project analyses food price trends and market differences in Kenya using data from the World Food Programme (WFP). It examines how reported food prices have changed over time and how prices vary across commodities, markets and food categories.

The project uses Python, SQL, statistical analysis and data visualisation to identify patterns in the dataset and communicate findings that may support food market monitoring and decision-making.

## 2. Business Problem

Food prices can vary across markets and over time. Understanding these changes is important for monitoring food markets and identifying periods when prices may place pressure on consumers.

This project investigates historical food price patterns in Kenya, with particular attention to differences between markets, commodities and seasonal periods.

## 3. Project Objectives

- Examine historical food price trends from 2006 to 2026.
- Compare prices across selected markets and commodities.
- Explore seasonal patterns in food prices.
- Identify differences in reported prices across market locations.
- Present findings and recommendations using statistical analysis and visualisations.

## 4. Dataset

The project uses the World Food Programme Kenya Food Prices dataset obtained through the Humanitarian Data Exchange (HDX).

**Dataset source:** https://data.humdata.org/dataset/wfp-food-prices-for-kenya

The food price dataset contains 29,544 observations covering:
- 227 markets
- 51 commodities
- 8 food categories
- 27 administrative areas
- Retail and wholesale price observations

The dataset covers January 2006 to November 2026.

The project also uses a related market reference dataset containing 280 market records.

## 5. Key Findings

1. The dataset contains substantial differences in reporting coverage across markets and administrative areas.
2. Wholesale bean prices varied significantly across five selected markets when comparisons were restricted to the same reporting months.
3. Wholesale maize prices showed a seasonal pattern, with higher seasonal index values around June and lower values in December.
4. Median wholesale maize prices increased between 2006 and 2019 in the selected markets.
5. Median retail prices for several selected commodities were lower in 2025 than in 2023 among markets with observations in both years.
6. Retail and wholesale observations were not sufficiently matched across markets and periods to support a reliable direct comparison.
7. The findings describe reported market prices and do not directly measure household affordability.

## 6. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- SQLite
- SQL
- Jupyter Notebook
- Streamlit
- Microsoft Excel

## 7. Repository Structure

```text
plp-capstone-track_c-innocent-odhiambo/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── src/
│   └── cleaning.py
│
├── sql/
│   └── queries.sql
│
├── reports/
│   ├── phase_1_ask.md
│   ├── phase_2_prepare.md
│   ├── executive_summary.md
│   └── stakeholder_summary.xlsx
│
├── visuals/
│
├── dashboard/
│   ├── app.py
│   └── requirements.txt
│
├── requirements.txt
└── README.md
```

## 8. Live Dashboard

The interactive dashboard allows users to explore food price trends by selecting a commodity, price type and measurement unit.

**Dashboard link:**  
https://plp-capstone-trackc-innocent-odhiambo-fzl8fekrue5gwjam9fxxx2.streamlit.app/

## 9. How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/plp-capstone-track_c-innocent-odhiambo.git
```

2. Navigate into the project folder:

```bash
cd plp-capstone-track_c-innocent-odhiambo
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Open Jupyter Notebook:

```bash
jupyter notebook
```

5. Run the notebooks in the following order:

- `01_cleaning.ipynb`
- `02_eda.ipynb`
- `03_analysis.ipynb`

The raw and processed datasets are stored in the respective folders under `data/`.

## 10. Limitations

- Reporting coverage varies across markets and years.
- Not all 47 Kenyan counties are represented.
- Some observations have missing location information, which was retained rather than assumed.
- Prices are nominal and have not been adjusted for inflation.
- Different commodities and measurement units should not be compared directly.
- The dataset does not contain household income or expenditure information; therefore, it cannot directly establish household affordability.
- Retail and wholesale prices do not have sufficient matched observations for a reliable general comparison.

## 11. Ethics and Data Responsibility

The project uses publicly available food price data from the World Food Programme. Missing location values were not invented, and unusual price observations were retained and documented rather than automatically removed.

The analysis is presented with consideration of data coverage, measurement differences and the limitations of the source.

## 12. Author

**Author:** Innocent Odhiambo  
**Programme:** Power Learn Project (PLP) – Track C  
**Project:** Data Analysis Capstone
