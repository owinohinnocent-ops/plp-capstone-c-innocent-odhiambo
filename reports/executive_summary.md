# Executive Summary

## Analysis of Food Price Trends and Market Differences in Kenya (2006–2026)

### 1. Background

Food prices influence food security and the ability of households and institutions to plan for food needs. Monitoring price changes across commodities and markets can help identify areas that may require closer attention.

This project analyses historical food price data for Kenya published by the World Food Programme (WFP) through the Humanitarian Data Exchange (HDX).

### 2. Business Problem

Food prices can vary across commodities, markets and price types. Without analysing these differences, decision-makers may find it difficult to identify price patterns and prioritise food price monitoring.

The project investigates how food prices have changed across the markets represented in the dataset and how prices differ between selected commodities and markets.

### 3. Data and Methodology

The analysis used two related datasets:

- Food price observations: 29,544 records.
- Market reference records: 280 markets.

The food price dataset covers 227 markets, 51 commodities and 8 food categories. The recorded observation dates range from January 2006 to November 2026.

Python, pandas, NumPy, SQLite, SQL, Matplotlib, Seaborn and SciPy were used for data cleaning, exploratory analysis, statistical investigation and visualisation.

### 4. Key Findings

**Dataset coverage:** The analysis included 29,544 food price observations from 227 markets covering 51 commodities.

**Commodity price differences:** For the selected commodities measured in kilograms, average retail prices were higher than average wholesale prices.

**Market differences:** Eldoret town recorded the highest average Beans price among the five leading markets with at least 20 observations, at USD 0.78/kg. Kisumu followed at USD 0.73/kg.

**Statistical findings:** A Mann–Whitney U test comparing Beans retail and wholesale prices per kilogram found a statistically significant difference (p-value approximately 2.40 × 10⁻²¹⁰). The median retail price was USD 1.15/kg, compared with USD 0.68/kg wholesale.

### 5. Recommendations

i. **Strengthen market monitoring:** Monitor commodity prices regularly across markets to identify unusual price changes.
ii. **Prioritise further investigation:** Examine markets with relatively high recorded prices
