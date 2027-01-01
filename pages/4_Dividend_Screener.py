
import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(
    page_title="Dividend Screener | Beunta Market AI",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Dividend Screener")
st.caption("US & Indonesia Dividend Stock Analysis")
st.divider()

market = st.radio(
    "Select Market",
    ["US Stocks", "Indonesia Stocks"],
    horizontal=True
)

if market == "US Stocks":
    default_tickers = "KO,JNJ,PG,PEP,O,ABBV,MO,VZ"
    suffix = ""
else:
    default_tickers = "BBRI.JK,BMRI.JK,BBCA.JK,TLKM.JK,ADRO.JK,AADI.JK"
    suffix = ".JK"

ticker_input = st.text_input(
    "Stock Tickers (separate with commas)",
    value=default_tickers
)

if st.button("🔍 Analyze Dividend Stocks", type="primary"):
    tickers = [
        ticker.strip().upper()
        for ticker in ticker_input.split(",")
        if ticker.strip()
    ]

    results = []

    progress = st.progress(0)
    status = st.empty()

    for i, ticker in enumerate(tickers):
        status.write(f"Analyzing {ticker}...")

        try:
            stock = yf.Ticker(ticker)
            info = stock.info or {}
            dividends = stock.dividends

            price = info.get("currentPrice") or info.get("regularMarketPrice")
            dividend_rate = info.get("dividendRate")
            dividend_yield = info.get("dividendYield")

            annual_dividend = dividend_rate

            if annual_dividend is None and dividends is not None and not dividends.empty:
                cutoff = dividends.index.max() - pd.Timedelta(days=365)
                annual_dividend = dividends[dividends.index > cutoff].sum()

            if dividend_yield is None and price and annual_dividend:
                dividend_yield = annual_dividend / price

            payout_ratio = info.get("payoutRatio")
            dividend_growth = info.get("fiveYearAvgDividendYield")
            ex_date = info.get("exDividendDate")

            if ex_date:
                ex_date = pd.to_datetime(ex_date, unit="s").date()
            else:
                ex_date = "N/A"

            if dividend_yield is not None:
                dividend_yield *= 100

            if payout_ratio is not None:
                payout_ratio *= 100

            if annual_dividend is None:
                annual_dividend = 0

            results.append({
                "Ticker": ticker,
                "Company": info.get("longName") or info.get("shortName") or ticker,
                "Price": price,
                "Dividend Yield (%)": dividend_yield,
                "Annual Dividend": annual_dividend,
                "Payout Ratio (%)": payout_ratio,
                "5Y Avg Dividend Yield": dividend_growth,
                "Ex-Dividend Date": ex_date,
                "Currency": info.get("currency", "")
            })

        except Exception as e:
            results.append({
                "Ticker": ticker,
                "Company": "Data unavailable",
                "Price": None,
                "Dividend Yield (%)": None,
                "Annual Dividend": None,
                "Payout Ratio (%)": None,
                "5Y Avg Dividend Yield": None,
                "Ex-Dividend Date": "N/A",
                "Currency": ""
            })

        progress.progress((i + 1) / len(tickers))

    status.success("Analysis completed.")

    df = pd.DataFrame(results)

    st.subheader("📊 Dividend Stock Results")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download CSV",
        df.to_csv(index=False).encode("utf-8"),
        file_name="beunta_dividend_screener.csv",
        mime="text/csv"
    )

    st.caption(
        "Note: Dividend data is sourced from Yahoo Finance. "
        "Dividend yield and historical payments are not guarantees "
        "of future income. Special dividends may affect reported yields."
    )
