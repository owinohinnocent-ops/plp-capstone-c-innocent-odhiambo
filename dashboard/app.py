
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Kenya Food Price Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("Food Price Trends and Market Differences in Kenya")
st.write(
    "An analysis of food prices recorded in Kenya between 2006 and 2026."
)


@st.cache_data
def load_data():
    return pd.read_csv("data/processed/cleaned_food_prices.csv")


df = load_data()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df.dropna(subset=["date", "price"])

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Observations", f"{len(df):,}")
col2.metric("Markets", df["market"].nunique())
col3.metric("Commodities", df["commodity"].nunique())
col4.metric("Food Categories", df["category"].nunique())

st.divider()

st.subheader("Explore Food Prices")

col1, col2, col3 = st.columns(3)

with col1:
    commodities = sorted(df["commodity"].dropna().unique())
    selected_commodity = st.selectbox(
        "Select a commodity", commodities
    )

with col2:
    price_types = sorted(df["pricetype"].dropna().unique())
    selected_price_type = st.selectbox(
        "Select price type", price_types
    )

with col3:
    available_units = sorted(
        df.loc[
            (df["commodity"] == selected_commodity) &
            (df["pricetype"] == selected_price_type),
            "unit"
        ].dropna().unique()
    )

    selected_unit = st.selectbox("Select unit", available_units)

filtered = df[
    (df["commodity"] == selected_commodity) &
    (df["pricetype"] == selected_price_type) &
    (df["unit"] == selected_unit)
].copy()

st.write(
    f"Showing {selected_commodity} "
    f"({selected_price_type}, {selected_unit})."
)

if not filtered.empty:

    monthly = (
        filtered.set_index("date")
        .resample("MS")["price"]
        .median()
        .dropna()
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        monthly["date"],
        monthly["price"],
        linewidth=1.8
    )

    ax.set_title(
        f"Monthly Median Price of {selected_commodity}"
    )
    ax.set_xlabel("Year")
    ax.set_ylabel(f"Median reported price ({selected_unit})")
    ax.grid(True, alpha=0.3)

    plt.xticks(rotation=45)
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

else:
    st.info("No observations are available for this selection.")

st.divider()

st.subheader("Median Prices by Market")

if not filtered.empty:

    market_prices = (
        filtered.groupby("market")["price"]
        .median()
        .sort_values(ascending=False)
        .head(15)
    )

    st.bar_chart(market_prices)

st.caption(
    "Source: World Food Programme (WFP) Kenya Food Prices dataset. "
    "Prices are nominal reported values and are not adjusted for inflation. "
    "Market coverage varies over time. Comparisons should be made "
    "within the same commodity, price type and unit."
)
