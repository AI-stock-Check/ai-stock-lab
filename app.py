
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import requests
import matplotlib.pyplot as plt
import concurrent.futures

from datetime import datetime, timezone
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import accuracy_score
from lightgbm import LGBMClassifier
from io import StringIO
from zoneinfo import ZoneInfo


# ==============================
# APP CONFIGURATION
# ==============================

st.set_page_config(
    page_title="Beunta Market AI",
    page_icon="📈",
    layout="wide"
)


# ==============================
# DARK NAVY PREMIUM THEME
# ==============================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: #07111F;
    color: #F1F5F9;
}

/* MAIN CONTENT */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #0B1728;
    border-right: 1px solid #1E3550;
}

/* HEADINGS */
h1, h2, h3, h4, h5, h6 {
    color: #F1F5F9 !important;
}

/* NORMAL TEXT */
p, label, span, div {
    color: inherit;
}

/* SELECTBOX AND INPUT */
.stSelectbox > div > div,
.stTextInput > div > div {
    background: #122238;
    border: 1px solid #29435F;
    border-radius: 8px;
}

/* DROPDOWN */
[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #122238;
}

/* BUTTON */
.stButton > button {
    background: #123B5D;
    color: #FFFFFF;
    border: 1px solid #38BDF8;
    border-radius: 9px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #075985;
    color: #FFFFFF;
    border-color: #7DD3FC;
}

/* PRIMARY BUTTON */
.stButton > button[kind="primary"] {
    background: #0284C7;
    color: #FFFFFF;
    border: 1px solid #38BDF8;
}

/* DIVIDER */
hr {
    border-color: #1E3550 !important;
}

/* METRICS */
[data-testid="stMetric"] {
    background: #122238;
    border: 1px solid #1E3550;
    padding: 15px;
    border-radius: 10px;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    border: 1px solid #1E3550;
    border-radius: 10px;
}

/* CAPTION */
.stCaption {
    color: #94A3B8 !important;
}

/* FOOTER */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# STOCK DATABASE
# ==============================

@st.cache_data(ttl=86400)
def load_us_stocks():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(
            StringIO(response.text),
            sep="|"
        )

    
        df = df[
            (df["ETF"].astype(str).str.strip() == "N") &
            (df["Test Issue"].astype(str).str.strip() == "N") &
            (df["Listing Exchange"].astype(str).str.strip().isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])

        return sorted(
            df["Symbol"].astype(str).unique().tolist()
        )

    except Exception as e:
        st.error(f"Gagal mengambil database saham US: {e}")
        return []


@st.cache_data(ttl=86400)
def load_indonesia_stocks():

    url = (
        "https://raw.githubusercontent.com/"
        "wildangunawan/Dataset-Saham-IDX/master/"
        "List%20Emiten/all.csv"
    )

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text))

        possible_columns = [
            "kode", "symbol", "ticker",
            "code", "kode saham", "kode_emiten"
        ]

        columns = {
            str(col).strip().lower(): col
            for col in df.columns
        }

        ticker_column = next(
            (
                columns[col]
                for col in possible_columns
                if col in columns
            ),
            df.columns[0]
        )

        tickers = (
            df[ticker_column]
            .dropna()
            .astype(str)
            .str.strip()
            .str.upper()
        )

        tickers = tickers[
            tickers.str.match(r"^[A-Z0-9]+$")
        ]

        return sorted(
            set((tickers + ".JK").tolist())
        )

    except Exception as e:
        st.error(f"Gagal mengambil database saham Indonesia: {e}")
        return []


@st.cache_data(ttl=86400)
def load_us_etfs():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text), sep="|")

        df = df[
            (df["ETF"].astype(str).str.strip() == "Y") &
            (df["Test Issue"].astype(str).str.strip() == "N")
        ]

        df = df.dropna(subset=["Symbol"])

        tickers = (
            df["Symbol"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        tickers = tickers[
            tickers.str.match(r"^[A-Z0-9.-]+$")
        ]

        return sorted(tickers.unique().tolist())

    except Exception as e:
        st.error(f"Gagal mengambil database US ETF: {e}")
        return []


@st.cache_data(ttl=86400)
def load_us_etfs():

    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text), sep="|")

        df = df[
            (df["ETF"].astype(str).str.strip() == "Y") &
            (df["Test Issue"].astype(str).str.strip() == "N")
        ]

        df = df.dropna(subset=["Symbol"])

        tickers = (
            df["Symbol"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        tickers = tickers[
            tickers.str.match(r"^[A-Z0-9.-]+$")
        ]

        return sorted(tickers.unique().tolist())

    except Exception as e:
        st.error(f"Gagal mengambil database US ETF: {e}")
        return []


# ==============================
# PRICE HISTORY
# ==============================

@st.cache_data(ttl=900)
def load_price_history(ticker):

    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            period="1y",
            interval="1d",
            auto_adjust=True
        )

        if history.empty:
            return None

        history = history.dropna(subset=["Close"])

        if history.empty:
            return None

        return history

    except Exception:
        return None


# ==============================
# BEUNTA MARKET AI HEADER
# ==============================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.beunta-header {
    text-align: center;
    padding: 30px 10px 25px;
    font-family: 'Inter', sans-serif;
}

.beunta-title {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
    line-height: 1.3;
    margin-bottom: 12px;
}

.beunta-subtitle {
    font-size: 19px;
    font-weight: 600;
    margin-bottom: 8px;
}

.beunta-description {
    font-size: 14px;
    font-weight: 400;
    opacity: 0.7;
}

.eyes {
    display: inline-block;
    animation: blink 4s infinite;
}

.chart-line {
    display: inline-block;
    animation: marketMove 2s ease-in-out infinite alternate;
}

@keyframes blink {
    0%, 45%, 48%, 100% { transform: scaleY(1); }
    46%, 47% { transform: scaleY(0.08); }
}

@keyframes marketMove {
    from { transform: translateY(5px); }
    to { transform: translateY(-5px); }
}

@media (max-width: 768px) {
    .beunta-title { font-size: 30px; }
    .beunta-subtitle { font-size: 16px; }
    .beunta-description { font-size: 12px; }
}
</style>

<div class="beunta-header">
    <div class="beunta-title">
        <span class="chart-line">📈</span>
        Beunta Market AI
        <span class="eyes">👀</span>
    </div>
    <div class="beunta-subtitle">
        Intelligent Investment Analysis
    </div>
    <div class="beunta-description">
        AI-Powered Stock & ETF Investment Analysis
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ==============================
# LOAD STOCK DATABASE
# ==============================

us_stocks = load_us_stocks()
us_etfs = load_us_etfs()
indo_stocks = load_indonesia_stocks()


# ==============================
# SHARE DATABASE WITH TRADING EXPLORER
# ==============================
st.session_state["us_stocks_database"] = us_stocks
st.session_state["us_etfs_database"] = us_etfs
st.session_state["indo_stocks_database"] = indo_stocks


# ==============================
# DATABASE INFORMATION
# ==============================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"**Total saham US:** {len(us_stocks):,}")

with col2:
    st.markdown(
        f"<div style='text-align:center;'><b>Total saham Indonesia:</b> {len(indo_stocks):,}</div>",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"<div style='text-align:right;'><b>Total US ETF:</b> {len(us_etfs):,}</div>",
        unsafe_allow_html=True
    )


st.divider()


# ==============================
# STOCK EXPLORER HEADER
# ==============================

st.markdown("""
<div style="text-align:center; padding:10px 0 20px 0;">
    <div style="font-size:32px; font-weight:800;">
        📊 Stock Explorer
    </div>
    <div style="font-size:14px; opacity:0.7; margin-top:6px;">
        Explore, Analyze & Discover Investment Opportunities
    </div>
</div>
""", unsafe_allow_html=True)


# ==============================
# MARKET SELECTION
# ==============================

market = st.selectbox(
    "Pilih Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia - IHSG All Market"
    ]
)


# ==============================
# SELECT DATABASE
# ==============================

if market == "US Stocks":

    available_tickers = us_stocks

elif market == "US ETFs":

    available_tickers = us_etfs

else:

    available_tickers = indo_stocks


st.caption(
    f"Total instrumen tersedia: {len(available_tickers):,}"
)


# ==============================
# ASSET INPUT
# ==============================

ticker_input = st.selectbox(
    "Cari atau pilih kode saham / ETF",
    options=[""] + available_tickers,
    index=0,
    placeholder="Ketik ticker, contoh NVDA, VOO, BBCA.JK"
)

ticker_input = ticker_input.upper().strip()


# ==============================
# ANALYSIS BUTTON
# ==============================

analyze_button = st.button(
    "🔍 Analyze Investment",
    type="primary",
    use_container_width=True,
    disabled=not ticker_input
)


st.divider()


# ==============================
# RUN ANALYSIS
# ==============================

if analyze_button:

    if ticker_input not in available_tickers:

        st.error(
            "Ticker tidak ditemukan dalam database market ini."
        )

    else:

        st.session_state["selected_ticker"] = ticker_input
        st.session_state["selected_market"] = market

        st.switch_page("pages/2_Analysis.py")


# ==============================
# DIVIDEND SCREENER
# ==============================

st.divider()

st.subheader("💰 Dividend Investment")

if st.button(
    "💰 Open Dividend Screener",
    use_container_width=True
):

    st.switch_page("pages/4_Dividend_Screener.py")


# ==============================
# TRADING EXPLORER
# ==============================

st.divider()

st.subheader("⚡ Trading Explorer")

if st.button(
    "⚡ Open Trading Explorer",
    use_container_width=True
):
    st.switch_page("pages/5_Trading_Explorer.py")


# ==============================
# FOOTER
# ==============================

st.caption(
    f"Market: {market} | "
    f"Updated: {datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M %Z')}"
)
