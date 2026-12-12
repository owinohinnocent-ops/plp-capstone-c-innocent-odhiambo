# Executive Summary
## Analysis of Food Price Trends and Market Differences in Kenya (2006–2026)

### 1. Background and purpose

Food prices influence food-security planning, agricultural monitoring and market interventions. Understanding how prices change over time and differ between markets can help decision-makers identify patterns that require further investigation.

This project analyses the World Food Programme (WFP) Kenya Food Prices dataset published through the Humanitarian Data Exchange (HDX). The analysis examines price trends, differences between markets, seasonal patterns and recent retail price movements.

The main objective is to understand how food prices have changed across the Kenyan markets represented in the dataset and identify commodities and markets that may require greater attention in food-security planning.

### 2. Dataset overview

The cleaned dataset contains 29,544 price observations covering January 2006 to November 2026. It includes 227 markets, 51 commodities and eight food categories.

The analysis also uses a market reference dataset containing 280 market records. All 227 markets appearing in the price dataset match the market reference file.

The dataset does not represent all of Kenya. It covers 27 administrative areas, and three areas—Turkana, Nairobi and Garissa—account for 53.7% of the observations. Market reporting also varies considerably across years.

### 3. Key findings

**Finding 1: Uneven market coverage**

The dataset has uneven geographical and temporal coverage. The number of reporting markets changed considerably, from 14 in 2020 to 190 in 2024, before falling to 66 in 2025. Results therefore describe the markets represented in the dataset rather than the whole country.

**Finding 2: Retail and wholesale prices cannot be reliably compared**

Retail and wholesale observations largely come from different markets and different years. For Beans per kilogram, the wholesale series covers five markets during 2006–2021, while the retail series covers 176 markets during 2023–2026. There is insufficient overlap to estimate a reliable retail premium.

**Finding 3: Wholesale maize and bean prices increased between 2006 and 2019**

Across five main trading centres, the median nominal wholesale maize price increased from KES 15.4 per kg in 2006 to KES 34.0 in 2019, an increase of approximately 120.8%. The median wholesale bean price increased from KES 38.3 to KES 63.3 per kg, approximately 65.3%.

These changes are nominal and include general inflation.

**Finding 4: Wholesale bean prices differ between the five markets**

A matched-month comparison of Nairobi, Mombasa, Kisumu, Nakuru and Eldoret found systematic differences in wholesale bean prices. The Friedman test produced a chi-square statistic of 142.1, with p < 0.001 and Kendall's W of 0.47.

Eldoret had the highest median price and Nakuru the lowest within the comparison period. These results apply only to the five markets and years analysed.

**Finding 5: Wholesale maize prices show seasonal variation**

The maize seasonal index generally increased from April and reached its highest median level in June, approximately 9.5% above the market-year average. December recorded the lowest median index, approximately 5.6% below average.

The Kruskal-Wallis test found a statistically significant difference across calendar months (H = 112.5, p < 0.001). The effect size was approximately 0.13.

**Finding 6: Recent retail prices were lower in 2025 than in 2023**

For six selected staple commodities, the median retail price was lower in 2025 than in 2023 among markets reporting in both years. The nominal decreases ranged from approximately 9.5% to 18.9%.

The comparison uses the same markets in both years, but it is limited to two years and is not adjusted for inflation.

**Finding 7: Market prices do not measure household affordability**

The dataset contains market prices but does not include household income, expenditure, wages or food-insecurity measurements. It cannot independently establish whether households can afford food.

### 4. Recommendations

1. Improve the consistency of price collection by monitoring the same markets, units and price types every month.
2. Expand and stabilise market coverage, especially in areas with limited observations.
3. Increase maize price monitoring between April and August and review the historical seasonal pattern using more recent data.
4. Track a consistent basket of staple foods priced per kilogram in Kenyan shillings as a routine market-monitoring indicator.
5. Combine market-price information with household income, expenditure and food-security data when assessing affordability.
6. Use matched months and comparable periods when comparing prices between markets.

### 5. Limitations

The findings are subject to several limitations. Market coverage is uneven, administrative labels include former districts and provinces, and some records have missing location information.

Prices are nominal and are not adjusted for inflation. Retail and wholesale observations cannot be reliably compared because their coverage differs across markets and years. The historical wholesale series also becomes limited after 2019.

Statistical tests identify patterns in the observed data but do not establish causes. The dataset cannot measure household food affordability.

### 6. Conclusion

The analysis shows that food prices vary over time, across markets and by season. Historical wholesale maize and bean prices increased between 2006 and 2019, bean prices differed systematically across five major markets, and maize prices showed seasonal variation. Recent matched-market retail comparisons showed lower nominal prices for the six selected staples in 2025 than in 2023.

For effective food-security planning, consistent market monitoring, wider geographical coverage and the integration of household-level information are important. The findings should be interpreted within the coverage and methodological limitations of the dataset.

**Data source:** World Food Programme Kenya Food Prices, Humanitarian Data Exchange.

**Project repository:** `plp-capstone-track_c-innocent-odhiambo`
