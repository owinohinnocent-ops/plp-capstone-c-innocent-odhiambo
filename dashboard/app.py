
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Kenya Food Price Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("Food Price Trends and Market Differences in Kenya")
st.write("An analysis of food prices recorded in Kenya between 2006 and 2026.")

@st.cache_data
def load_data():
    return pd.read_csv("data/processed/cleaned_food_prices.csv")

df = load_data()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["year"] = df["date"].dt.year

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Observations", f"{len(df):,}")
col2.metric("Markets", df["mkt_name"].nunique())
col3.metric("Commodities", df["commodity"].nunique())
col4.metric("Food Categories", df["category"].nunique())

st.divider()

st.subheader("Explore Food Prices")

commodities = sorted(df["commodity"].dropna().unique())
selected_commodity = st.selectbox("Select a commodity", commodities)

price_type = st.selectbox(
    "Select price type",
    sorted(df["pricetype"].dropna().unique())
)

filtered = df[
    (df["commodity"] == selected_commodity) &
    (df["pricetype"] == price_type)
].copy()

st.write(f"Showing price observations for **{selected_commodity}** ({price_type}).")

if not filtered.empty:
    monthly = (
        filtered.groupby("date")["price"].median()
        .reset_index()
        .sort_values("date")
    )

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly["date"], monthly["price"])
    ax.set_title(f"{selected_commodity} Price Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Reported price (original units)")
    ax.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    st.pyplot(fig)
    plt.close(fig)
else:
    st.info("No observations are available for this selection.")

st.divider()

st.subheader("Average Prices by Market")

if not filtered.empty:
    market_prices = (
        filtered.groupby("mkt_name")["price"]
        .median()
        .sort_values(ascending=False)
        .head(15)
    )

    st.bar_chart(market_prices)

st.caption(
    "Source: World Food Programme (WFP) Kenya Food Prices dataset. "
    "Prices are nominal reported values and may use different units. "
    "Market coverage varies over time. Comparisons should be made "
    "within the same commodity, price type and unit."
)
