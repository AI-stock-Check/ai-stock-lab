
import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(
    page_title="Dividend Screener | Beunta Market AI",
    page_icon="💰",
    layout="wide"
)


# ==============================
# YAHOO FINANCE SCREENER
# ==============================

@st.cache_data(ttl=3600)
def get_dividend_candidates(market):

    if market == "US Stocks":
        region = "us"

    elif market == "US ETFs":
        region = "us"

    else:
        region = "id"

    query = yf.EquityQuery(
        "and",
        [
            yf.EquityQuery("eq", ["region", region]),
            yf.EquityQuery("gt", ["forward_dividend_yield", 0])
        ]
    )

    response = yf.screen(
        query,
        size=250,
        sortField="forward_dividend_yield",
        sortAsc=False
    )

    quotes = response.get("quotes", [])

    if market == "US ETFs":
        quotes = [
            stock for stock in quotes
            if stock.get("quoteType") == "ETF"
        ]

    elif market == "US Stocks":
        quotes = [
            stock for stock in quotes
            if stock.get("quoteType") == "EQUITY"
        ]

    return quotes

# ==============================
# STOCK DETAILS
# ==============================

@st.cache_data(ttl=3600)
def get_stock_details(ticker):

    try:
        info = yf.Ticker(ticker).info or {}

        price = (
            info.get("currentPrice")
            or info.get("regularMarketPrice")
        )

        dividend_rate = (
            info.get("dividendRate")
            or info.get("trailingAnnualDividendRate")
        )

        dividend_yield = info.get("dividendYield")

        if dividend_yield is not None:
            dividend_yield = float(dividend_yield)

            if dividend_yield <= 1:
                dividend_yield *= 100

        if dividend_rate is None and price and dividend_yield:
            dividend_rate = price * dividend_yield / 100

        if dividend_rate is None or dividend_rate <= 0:
            return None

        payout_ratio = info.get("payoutRatio")

        if payout_ratio is not None:
            payout_ratio = float(payout_ratio) * 100

        ex_date = info.get("exDividendDate")

        if ex_date:
            ex_date = pd.to_datetime(
                ex_date,
                unit="s"
            ).date()
        else:
            ex_date = "N/A"

        return {
            "Price": price,
            "Dividend Yield (%)": dividend_yield,
            "Annual Dividend": dividend_rate,
            "Payout Ratio (%)": payout_ratio,
            "5Y Avg Dividend Yield": info.get(
                "fiveYearAvgDividendYield"
            ),
            "Ex-Dividend Date": ex_date,
            "Currency": info.get("currency", "")
        }

    except Exception:
        return None


# ==============================
# USER INTERFACE
# ==============================

st.title("💰 Dividend Screener")
st.caption("US Stocks, US ETFs & Indonesia Dividend Analysis")
st.divider()

market = st.radio(
    "Select Market",
    ["US Stocks", "US ETFs", "Indonesia Stocks"],
    horizontal=True
)

st.info(
    "Yahoo Finance akan mencari kandidat pembagi dividen "
    "secara otomatis dan mengurutkan berdasarkan Dividend Yield."
)


# ==============================
# ANALYSIS
# ==============================

if st.button(
    "🔍 Analyze Dividend Stocks",
    type="primary",
    use_container_width=True
):

    progress = st.progress(0)
    status = st.empty()

    try:
        candidates = get_dividend_candidates(market)

        if not candidates:
            st.warning(
                "Yahoo Finance tidak menemukan kandidat dividen."
            )
            st.stop()

        results = []
        total = len(candidates)

        for i, stock in enumerate(candidates):

            ticker = stock.get("symbol")

            if not ticker:
                continue

            status.write(
                f"Analyzing {ticker} ({i + 1}/{total})"
            )

            details = get_stock_details(ticker)

            if details is not None:
                dividend_yield = details.get(
                    "Dividend Yield (%)"
                )

                if dividend_yield is None:
                    dividend_yield = stock.get(
                        "forwardDividendYield"
                    )

                    if dividend_yield is not None:
                        dividend_yield = float(dividend_yield)

                        if dividend_yield <= 1:
                            dividend_yield *= 100

                        details["Dividend Yield (%)"] = dividend_yield

                if dividend_yield and dividend_yield > 0:
                    results.append({
                        "Ticker": ticker,
                        "Company": (
                            stock.get("longName")
                            or stock.get("shortName")
                            or ticker
                        ),
                        **details
                    })

            progress.progress((i + 1) / total)

        status.success("Dividend screening completed.")

        if results:

            df = pd.DataFrame(results)

            df = df.sort_values(
                "Dividend Yield (%)",
                ascending=False
            ).head(50)

            df = df.reset_index(drop=True)
            df.insert(0, "Rank", range(1, len(df) + 1))

            st.subheader("🏆 Top 50 Dividend Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "Dividend Instruments Found",
                len(df)
            )

            col2.metric(
                "Highest Dividend Yield",
                f"{df['Dividend Yield (%)'].max():.2f}%"
            )

            st.dataframe(
                df.style.format({
                    "Price": "{:,.2f}",
                    "Dividend Yield (%)": "{:.2f}%",
                    "Annual Dividend": "{:,.2f}",
                    "Payout Ratio (%)": "{:.2f}%"
                }, na_rep="N/A"),
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "⬇️ Download CSV",
                df.to_csv(index=False).encode("utf-8"),
                file_name="beunta_dividend_screener.csv",
                mime="text/csv"
            )

        else:
            st.warning(
                "Tidak ditemukan instrumen dengan data dividen valid."
            )

    except Exception as e:
        st.error(
            f"Gagal mengambil data Yahoo Finance: {e}"
        )

        st.caption(
            "Periksa versi yfinance dan dukungan screener Yahoo Finance."
        )


st.divider()

st.caption(
    "Data source: Yahoo Finance. Dividend yield bukan jaminan "
    "pembayaran dividen di masa depan. Dividen spesial dapat "
    "memengaruhi angka yield."
)
