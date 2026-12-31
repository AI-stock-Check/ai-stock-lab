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

if st.button("⬅ Kembali ke Analysis"):
    st.switch_page("pages/2_Analysis.py")
