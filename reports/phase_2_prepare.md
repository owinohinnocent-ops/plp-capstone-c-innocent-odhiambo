# PHASE 2: PREPARE – DATA DOCUMENTATION AND ETHICS

## 1. Data Sources

This project uses publicly available food-price data published by the World Food Programme (WFP) and distributed through the Humanitarian Data Exchange (HDX).

The project uses two related datasets:

| Dataset | File name | Purpose |
|---|---|---|
| Kenya Food Prices | `wfp_food_prices_ken.csv` | Contains historical food-price observations across Kenyan markets. |
| Kenya Markets Reference | `wfp_markets_ken.csv` | Provides market identification and geographical information for linking and describing markets. |

**Original data source:**  
https://data.humdata.org/dataset/wfp-food-prices-for-kenya

**Publisher:** World Food Programme (WFP).

**Data platform:** Humanitarian Data Exchange (HDX).

## 2. Data Licence and Attribution

The WFP Kenya Food Prices dataset is listed under the Creative Commons Attribution for Intergovernmental Organisations licence (CC BY 3.0 IGO).

The data will be used in accordance with the applicable attribution requirements. The original publisher, World Food Programme, and the Humanitarian Data Exchange will be acknowledged in the project documentation and analytical outputs.

**Suggested attribution:**

Source: World Food Programme (WFP), Food Prices for Kenya, accessed through the Humanitarian Data Exchange (HDX). Licence: CC BY 3.0 IGO.

The licence information will be checked against the original HDX resource when the final data files are downloaded.

## 3. Description and Grain of Each Table

### 3.1 Food Prices Table

**File:** `wfp_food_prices_ken.csv`

**Description:** This dataset contains historical observations of food prices across markets in Kenya.

**Grain:** One row represents a recorded price observation for a particular food commodity, in a particular market, on a particular date, for a specified price type and unit of measurement.

The initial inspection of the selected file identified:

- 29,544 observations.
- 16 columns.
- 227 markets.
- 51 commodities.
- 8 food categories.
- 27 administrative areas.

The dataset covers observations from 2006 to 2026.

### 3.2 Markets Reference Table

**File:** `wfp_markets_ken.csv`

**Description:** This is a reference dataset containing market names, market identifiers and geographical information.

**Intended grain:** One row represents one market identified by its `market_id`.

The table is intended to provide additional geographical descriptions and support the relationship between market records and food-price observations.

The uniqueness of `market_id` and the completeness of the reference file will be checked before joining it to the food-price table.

## 4. Fields Used in the Analysis

### 4.1 Food Prices Table

The following fields will be considered for the analysis:

| Field | Description | Analytical use |
|---|---|---|
| `date` | Date of price observation | Time-series analysis |
| `market_id` | Unique market identifier | Joining and market identification |
| `market` | Market name | Market comparisons |
| `admin1` | First administrative area | Geographical analysis |
| `admin2` | Second administrative area | Geographical analysis |
| `latitude` | Market latitude | Geographical visualisation |
| `longitude` | Market longitude | Geographical visualisation |
| `category` | Food category | Category comparisons |
| `commodity_id` | Commodity identifier | Commodity identification |
| `commodity` | Food commodity name | Commodity comparisons |
| `unit` | Unit of measurement | Comparable price analysis |
| `priceflag` | Price observation flag | Data quality assessment |
| `pricetype` | Retail or wholesale price | Price-type comparisons |
| `currency` | Currency of observation | Currency identification |
| `price` | Recorded price | Main price analysis |
| `usdprice` | Price expressed in US dollars | Supporting price comparisons |

The final selection of analytical fields will be confirmed during data cleaning and exploratory analysis.

### 4.2 Markets Reference Table

The following fields will be considered:

| Field | Description | Analytical use |
|---|---|---|
| `market_id` | Market identifier | Joining tables |
| `market` | Market name | Market identification |
| `countryiso3` | Three-letter country code | Country identification |
| `admin1` | First administrative area | Geographical description |
| `admin2` | Second administrative area | Geographical description |
| `latitude` | Market latitude | Mapping |
| `longitude` | Market longitude | Mapping |

## 5. Relationship Between the Tables

The two datasets are intended to be related using the `market_id` field.

The food-price table contains repeated observations for markets across different dates and commodities. The markets reference table provides information about the corresponding markets.

The relationship will be validated by checking whether the market identifiers in the food-price table match those in the reference table.

Any unmatched identifiers, duplicate market identifiers or missing geographical values will be documented before the tables are joined.

## 6. Ethics and Privacy Statement

This project uses publicly available, aggregated market-level food-price information from the World Food Programme through the Humanitarian Data Exchange.

The data will be handled responsibly, with consideration of privacy, confidentiality and appropriate use of publicly available information.

### 6.1 Personal and Sensitive Information

The fields identified in the food-price dataset relate to food commodities, prices, dates and market locations.

Examples include:

- Market names and market identifiers.
- Commodity names and commodity identifiers.
- Administrative areas.
- Market coordinates.
- Recorded food prices.

These fields describe market activities and geographical locations. They are not direct personal identifiers of individual consumers or traders.

No names of individual consumers, national identification numbers, telephone numbers, personal addresses or individual health records have been identified in the described datasets.

### 6.2 Removal or Pseudonymisation

No direct personal or sensitive personal fields have been identified in the datasets inspected so far.

Therefore, no personal fields have been removed or pseudonymised at this preparation stage.

The original `market_id` and `commodity_id` fields will be retained because they are necessary for accurate identification, analysis and joining of records. These are operational dataset identifiers, not personal identification numbers.

If additional personal or sensitive information is identified during further inspection, it will be excluded from published analytical outputs unless its use is demonstrably lawful and necessary.

### 6.3 Protection of Individuals in Published Outputs

The project will publish findings at commodity, market and administrative-area levels rather than at the level of individual consumers or traders.

The analysis will:

- Avoid publishing individual-level personal information.
- Avoid linking the datasets to private consumer or trader records.
- Present price patterns using aggregated summaries and visualisations.
- Use market-level information only for the intended analytical purposes.
- Avoid making claims about individual household purchasing power without household income and expenditure data.

The datasets describe market-level observations rather than individual people. Consequently, the intended analytical outputs are not designed to identify individual consumers or traders.

Market names and locations may identify public market places, but this does not identify the individuals who buy or sell goods there.

### 6.4 Responsible Use of Findings

The analysis will be interpreted carefully to avoid misleading conclusions.

Food prices alone do not establish whether a household can afford food. Household income, expenditure and other socioeconomic information would be needed to assess affordability.

The findings will therefore be presented as evidence of recorded food-price trends and differences across the markets represented in the dataset.

## 7. Geographical Coverage and Limitations

The selected food-price dataset contains 27 administrative areas and does not represent all 47 current Kenyan counties.

The administrative labels include historical province names, while some second-level administrative labels correspond to counties.

Therefore, the analysis will describe only the markets and administrative areas represented in the dataset. It will not claim complete geographical coverage of all Kenyan counties.

Missing geographical information and differences in administrative naming will be documented and handled during data cleaning.

## 8. Data Preparation Plan

The following activities will be undertaken before analysis:

1. Preserve the original downloaded datasets in the `data/raw/` folder.
2. Inspect the structure, column names and data types.
3. Check missing values and duplicate records.
4. Validate dates, prices, market identifiers and commodity identifiers.
5. Check consistency in commodity names, categories, units and price types.
6. Inspect geographical information and unmatched market identifiers.
7. Document all cleaning decisions and transformations.
8. Save the cleaned datasets in the `data/processed/` folder.

The original datasets will be preserved to maintain data provenance and allow the cleaning process to be reproduced.

## 9. Expected Outcome of the Prepare Phase

At the end of this phase, the project will have documented its data sources, licensing, table structures, analytical fields, relationships, geographical limitations and ethics and privacy considerations.

The datasets will then be ready for systematic quality assessment and cleaning in the next phase.
