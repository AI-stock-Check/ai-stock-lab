import streamlit as st
import yfinance as yf

st.set_page_config(
    page_title="Supercuan Detailed Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Supercuan AI Detailed Analysis")

if "selected_ticker" not in st.session_state:
    st.warning("Belum ada ticker yang dipilih.")
    if st.button("Kembali ke Analysis"):
        st.switch_page("pages/2_Analysis.py")
    st.stop()

ticker = st.session_state["selected_ticker"]
market = st.session_state["selected_market"]

st.subheader(f"Detailed Analysis: {ticker}")
st.caption(f"Market: {market}")

try:
    stock = yf.Ticker(ticker)
    info = stock.info
except Exception:
    info = {}

st.divider()
st.subheader("Investment Data")

col1, col2 = st.columns(2)

with col1:
    st.write("**Ticker:**", ticker)
    st.write("**Market:**", market)

with col2:
    st.write("**Company / ETF:**", info.get("longName", ticker))
    st.write(
        "**Current Price:**",
        info.get("currentPrice", info.get("regularMarketPrice", "N/A"))
    )

st.divider()
st.header("1. Fundamental Analysis")

fundamental_metrics = {
    "Market Cap": info.get("marketCap"),
    "Revenue Growth": info.get("revenueGrowth"),
    "Profit Margin": info.get("profitMargins"),
    "Return on Equity": info.get("returnOnEquity"),
    "Debt to Equity": info.get("debtToEquity"),
    "Earnings Growth": info.get("earningsGrowth"),
    "Current Ratio": info.get("currentRatio"),
    "Dividend Yield": info.get("dividendYield")
}

fundamental_rows = []

for name, value in fundamental_metrics.items():
    if value is None:
        display = "N/A"
    elif name in ["Revenue Growth", "Profit Margin", "Return on Equity",
                  "Earnings Growth", "Dividend Yield"]:
        display = f"{value * 100:.2f}%"
    else:
        display = f"{value:,.2f}"

    fundamental_rows.append({
        "Metric": name,
        "Value": display
    })

st.dataframe(
    fundamental_rows,
    use_container_width=True,
    hide_index=True
)

st.header("2. Valuation Analysis")

valuation_metrics = {
    "Trailing P/E": info.get("trailingPE"),
    "Forward P/E": info.get("forwardPE"),
    "Price to Book": info.get("priceToBook"),
    "Price to Sales": info.get("priceToSalesTrailing12Months"),
    "EV / EBITDA": info.get("enterpriseToEbitda"),
    "PEG Ratio": info.get("trailingPegRatio")
}

valuation_rows = []

for name, value in valuation_metrics.items():
    valuation_rows.append({
        "Metric": name,
        "Value": f"{value:,.2f}" if value is not None else "N/A"
    })

st.dataframe(
    valuation_rows,
    use_container_width=True,
    hide_index=True
)

st.divider()

if st.button("⬅ Kembali ke Analysis"):
    st.switch_page("pages/2_Analysis.py")
