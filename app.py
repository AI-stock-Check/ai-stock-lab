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


# ==============================
# STOCK DATABASE
# ==============================

@st.cache_data(ttl=86400)
def load_us_stocks():
    url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqtraded.txt"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        df = pd.read_csv(StringIO(response.text), sep="|")

        df = df[
            (df["ETF"] == "N") &
            (df["Test Issue"] == "N") &
            (df["Listing Exchange"].isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])
        df = df[~df["Symbol"].str.contains(r"[\$^]", na=False)]

        return sorted(df["Symbol"].astype(str).unique().tolist())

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
            (columns[col] for col in possible_columns if col in columns),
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

        return sorted(set(tickers + ".JK"))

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
            (df["ETF"] == "Y") &
            (df["Test Issue"] == "N") &
            (df["Listing Exchange"].isin(["Q", "N", "A"]))
        ]

        df = df.dropna(subset=["Symbol"])
        df = df[~df["Symbol"].str.contains(r"[\$^]", na=False)]

        return sorted(df["Symbol"].astype(str).unique().tolist())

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
# APP CONFIGURATION
# ==============================

st.set_page_config(
    page_title="Supercuan AI Stock Analyst",
    page_icon="📈",
    layout="wide"
)

# ==============================
# HEADER
# ==============================

st.title("📈 Supercuan AI Stock Analyst")

st.caption(
    "AI-Powered Stock & ETF Investment Analysis"
)

st.divider()

# ==============================
# LOAD STOCK DATABASE
# ==============================

us_stocks = load_us_stocks()
us_etfs = load_us_etfs()
indo_stocks = load_indonesia_stocks()

st.caption(f"Total saham US: {len(us_stocks):,}")
st.caption(f"Total saham Indonesia: {len(indo_stocks):,}")
st.caption(f"Total US ETF: {len(us_etfs):,}")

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

# Pilih database sesuai market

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



if analyze_button:
    if ticker_input not in available_tickers:
        st.error("Ticker tidak ditemukan dalam database market ini.")

    else:
        st.session_state["selected_ticker"] = ticker_input
        st.session_state["selected_market"] = market

        st.switch_page("pages/2_Analysis.py")


        if history is None:
            st.error("Data harga tidak tersedia. Coba lagi nanti.")

        else:
            latest_price = history["Close"].iloc[-1]

            if len(history) >= 2:
                previous_price = history["Close"].iloc[-2]
                daily_change = (
                    (latest_price - previous_price)
                    / previous_price
                ) * 100
            else:
                daily_change = 0

            latest_volume = history["Volume"].iloc[-1]

            st.success(f"Data {ticker_input} berhasil diambil!")

            col1, col2, col3 = st.columns(3)

            currency = "Rp" if market == "Indonesia - IHSG All Market" else "$"

            col1.metric(
                "Harga Terakhir",
                f"{currency}{latest_price:,.2f}"
            )

            col2.metric(
                "Perubahan Harian",
                f"{daily_change:.2f}%"
            )

            col3.metric(
                "Volume",
                f"{latest_volume:,.0f}"
            )

            st.caption(
                f"Data harga terakhir: {history.index[-1].strftime('%Y-%m-%d')}"
            )

            st.line_chart(history["Close"])


st.caption(
    f"Market: {market} | "
    f"Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}"
)

