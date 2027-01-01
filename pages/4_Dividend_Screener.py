
import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(
    page_title="Dividend Screener | Beunta Market AI",
    page_icon="💰",
    layout="wide"
)

# ==========================================
# CONFIGURATION
# ==========================================

PAGE_SIZE = 250
MAX_CANDIDATES = 250


# ==========================================
# GET DIVIDEND CANDIDATES FROM YAHOO
# ==========================================

@st.cache_data(ttl=3600)
def get_dividend_candidates(market):

    if market == "US Stocks":
        query = yf.EquityQuery(
            "and",
            [
                yf.EquityQuery("eq", ["region", "us"]),
                yf.EquityQuery(
                    "is-in",
                    ["exchange", "NMS", "NYQ", "ASE"]
                ),
                yf.EquityQuery("gt", ["dividendyield", 0])
            ]
        )

        response = yf.screen(
            query,
            size=MAX_CANDIDATES,
            sortField="dividendyield",
            sortAsc=False
        )

    elif market == "Indonesia Stocks":
        query = yf.EquityQuery(
            "and",
            [
                yf.EquityQuery("eq", ["region", "id"]),
                yf.EquityQuery("eq", ["exchange", "JKT"]),
                yf.EquityQuery("gt", ["dividendyield", 0])
            ]
        )

        response = yf.screen(
            query,
            size=MAX_CANDIDATES,
            sortField="dividendyield",
            sortAsc=False
        )

    else:
        query = yf.ETFQuery(
            "and",
            [
                yf.ETFQuery("eq", ["region", "us"])
            ]
        )

        response = yf.screen(
            query,
            size=MAX_CANDIDATES,
            sortField="fundnetassets",
            sortAsc=False
        )

    return response.get("quotes", [])


# ==========================================
# GET ACTUAL DIVIDEND DATA
# ==========================================

@st.cache_data(ttl=3600)
def get_stock_details(ticker):

    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            period="1y",
            auto_adjust=False,
            actions=True
        )

        if history.empty:
            return None

        price = float(history["Close"].dropna().iloc[-1])

        if price <= 0:
            return None

        # ACTUAL DIVIDENDS IN THE LAST 12 MONTHS

        if "Dividends" in history.columns:
            ttm_dividend = float(
                history["Dividends"].fillna(0).sum()
            )
        else:
            ttm_dividend = 0

        if ttm_dividend <= 0:
            return None

        ttm_yield = (ttm_dividend / price) * 100

        # FORWARD DIVIDEND ESTIMATE

        info = stock.info or {}

        forward_dividend = (
            info.get("dividendRate")
            or info.get("forwardDividendPerShare")
        )

        if forward_dividend is not None:
            forward_dividend = float(forward_dividend)

            if forward_dividend <= 0:
                forward_dividend = None

        forward_yield = None

        if forward_dividend is not None:
            forward_yield = (
                forward_dividend / price
            ) * 100

        # EX-DIVIDEND DATE

        ex_date = info.get("exDividendDate")

        if ex_date:
            ex_date = pd.to_datetime(
                ex_date,
                unit="s"
            ).date()
        else:
            ex_date = None

        # PAYOUT RATIO

        payout_ratio = info.get("payoutRatio")

        if payout_ratio is not None:
            payout_ratio = float(payout_ratio) * 100

        # DATA QUALITY WARNING

        warning = ""

        if ttm_yield > 20:
            warning = "Review: High TTM Yield"

        if (
            forward_yield is not None
            and forward_yield > 20
        ):
            warning = "Review: High Forward Yield"

        return {
            "Price": price,
            "TTM Dividend": ttm_dividend,
            "TTM Yield (%)": ttm_yield,
            "Forward Dividend": forward_dividend,
            "Forward Yield (%)": forward_yield,
            "Payout Ratio (%)": payout_ratio,
            "Ex-Dividend Date": ex_date,
            "Currency": info.get("currency", ""),
            "Data Warning": warning
        }

    except Exception:
        return None


# ==========================================
# USER INTERFACE
# ==========================================

st.title("💰 Dividend Screener")

st.caption(
    "TTM Dividend Yield & Forward 12-Month Dividend Analysis"
)

st.divider()

market = st.radio(
    "Select Market",
    [
        "US Stocks",
        "US ETFs",
        "Indonesia Stocks"
    ],
    horizontal=True
)

st.info(
    "Analisis maksimal 50 instrumen. "
    "TTM menggunakan riwayat dividen aktual 12 bulan terakhir. "
    "Forward menggunakan estimasi dividen tahunan Yahoo Finance."
)


# ==========================================
# RUN ANALYSIS
# ==========================================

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
                "Yahoo Finance tidak menemukan kandidat."
            )
            st.stop()

        results = []

        total = len(candidates)

        for i, stock_data in enumerate(candidates):

            ticker = stock_data.get("symbol")

            if not ticker:
                continue

            # Normalize Indonesian ticker

            if market == "Indonesia Stocks":
                if not ticker.endswith(".JK"):
                    ticker += ".JK"

            # Exclude preferred shares

            if market == "US Stocks":
                if "-P" in ticker.upper():
                    continue

            status.write(
                f"Analyzing {ticker} ({i + 1}/{total})"
            )

            details = get_stock_details(ticker)

            if details is not None:

                results.append({
                    "Ticker": ticker,
                    "Company": (
                        stock_data.get("longName")
                        or stock_data.get("shortName")
                        or ticker
                    ),
                    **details
                })

            progress.progress((i + 1) / total)

        status.success("Analysis completed.")

        if results:

            df = pd.DataFrame(results)

            # SORT BY ACTUAL TTM YIELD

            df = df.sort_values(
                "TTM Yield (%)",
                ascending=False
            ).head(50)

            df = df.reset_index(drop=True)

            df.insert(
                0,
                "Rank",
                range(1, len(df) + 1)
            )

            st.subheader("🏆 Top 50 Dividend Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Instruments Found",
                len(df)
            )

            col2.metric(
                "Highest TTM Yield",
                f"{df['TTM Yield (%)'].max():.2f}%"
            )

            forward_values = df[
                "Forward Yield (%)"
            ].dropna()

            if not forward_values.empty:
                col3.metric(
                    "Highest Forward Yield",
                    f"{forward_values.max():.2f}%"
                )
            else:
                col3.metric(
                    "Forward Yield",
                    "N/A"
                )

            st.caption(
                "TTM Yield = dividen aktual 12 bulan / harga terakhir. "
                "Forward Yield = estimasi dividen tahunan / harga terakhir."
            )

            st.dataframe(
                df.style.format(
                    {
                        "Price": "{:,.2f}",
                        "TTM Dividend": "{:,.4f}",
                        "TTM Yield (%)": "{:.2f}%",
                        "Forward Dividend": "{:,.4f}",
                        "Forward Yield (%)": "{:.2f}%",
                        "Payout Ratio (%)": "{:.2f}%"
                    },
                    na_rep="N/A"
                ),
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
                "Tidak ditemukan data dividen TTM yang valid."
            )

    except Exception as e:

        st.error(
            f"Gagal mengambil data Yahoo Finance: {e}"
        )

        st.caption(
            "Periksa dukungan screener dan versi yfinance."
        )


# ==========================================
# DISCLAIMER
# ==========================================

st.divider()

st.caption(
    "Data source: Yahoo Finance. "
    "Forward Dividend merupakan estimasi, bukan jaminan pembayaran. "
    "TTM Yield dapat meningkat secara tidak normal akibat "
    "dividen spesial atau penurunan harga saham."
)
