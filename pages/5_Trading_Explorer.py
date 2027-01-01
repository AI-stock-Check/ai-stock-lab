
import streamlit as st

st.set_page_config(
    page_title="Trading Explorer - Beunta Market AI",
    page_icon="⚡",
    layout="wide"
)


# ==============================
# TRADING EXPLORER HEADER
# ==============================

st.markdown("""
<div style="text-align:center; padding:20px 10px 25px;">
    <div style="font-size:36px; font-weight:800;">
        ⚡ Trading Explorer
    </div>
    <div style="font-size:14px; opacity:0.7; margin-top:6px;">
        AI-Powered Trading Analysis & Market Monitoring
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ==============================
# MARKET SELECTION
# ==============================

st.subheader("🌎 Select Trading Market")

market = st.selectbox(
    "Pilih Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia Stocks"
    ],
    key="trading_market"
)


# ==============================
# TICKER DATABASE
# ==============================

if market == "US Stocks":
    available_tickers = st.session_state.get(
        "us_stocks_database", []
    )

elif market == "US ETFs":
    available_tickers = st.session_state.get(
        "us_etfs_database", []
    )

else:
    available_tickers = st.session_state.get(
        "indo_stocks_database", []
    )
st.caption(f"Total ticker tersedia: {len(available_tickers):,}")

# ==============================
# TICKER SELECTION
# ==============================

st.caption(
    f"Market: {market}"
)

ticker = st.selectbox(
    "Cari atau pilih ticker",
    options=[""] + available_tickers,
    index=0,
    placeholder="Contoh NVDA, VOO, BBCA.JK",
    key="trading_ticker"
)


# ==============================
# NEXT STEP
# ==============================

if ticker:

    st.success(f"Ticker dipilih: {ticker}")

    st.session_state["trading_selected_ticker"] = ticker
    st.session_state["trading_selected_market"] = market


st.divider()

st.info(
    "Trading Scanner, Trading Signal, dan Risk Management "
    "akan dikembangkan pada tahap berikutnya."
)
