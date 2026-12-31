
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
# ASSET INPUT
# ==============================

ticker_input = st.text_input(
    "Masukkan kode saham atau ETF",
    placeholder="Contoh: NVDA, VOO, QQQM, BBCA.JK"
).upper().strip()

# ==============================
# ANALYSIS BUTTON
# ==============================

analyze_button = st.button(
    "🔍 Analyze Investment",
    type="primary",
    use_container_width=True
)

st.divider()

st.caption(
    f"Market: {market} | "
    f"Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}"
)

