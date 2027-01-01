
import streamlit as st

st.set_page_config(
    page_title="Stock Learning Center - Beunta Market AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 1.5rem;
}

.learning-header {
    text-align: center;
    padding: 15px 5px 25px;
}

.learning-title {
    font-size: 36px;
    font-weight: 800;
}

.learning-subtitle {
    font-size: 15px;
    opacity: 0.7;
}

.lesson-card {
    padding: 15px;
    border-radius: 12px;
    border: 1px solid rgba(128,128,128,0.25);
    margin-bottom: 12px;
}
</style>

<div class="learning-header">
    <div class="learning-title">📚 Stock Learning Center</div>
    <div class="learning-subtitle">
        Learn Stock Market Theory, Investment Strategies & Financial Analysis
    </div>
</div>
""", unsafe_allow_html=True)

if st.button("⬅ Back to Home", use_container_width=False):
    st.switch_page("app.py")

st.divider()

st.subheader("🎓 Stock Market Learning Academy")

st.write(
    "A structured learning center covering stock market fundamentals, "
    "financial analysis, technical analysis, valuation, ETFs and investment strategies."
)

# ==============================
# LEARNING MODULES
# ==============================

with st.expander("📘 MODULE 1 — Stock Market Fundamentals", expanded=True):

    st.markdown("""
    ### 1. What Is a Stock?
    Saham adalah bukti kepemilikan sebagian dari suatu perusahaan.

    ### 2. How Does the Stock Market Work?
    - Stock exchanges
    - IPO (Initial Public Offering)
    - Bid and Ask
    - Market Orders and Limit Orders
    - Market Capitalization

    ### 3. Types of Stocks
    - Growth Stocks
    - Value Stocks
    - Dividend Stocks
    - Blue Chip Stocks
    - Small Cap, Mid Cap and Large Cap

    ### 4. Bull Market vs Bear Market
    - Bull Market: kondisi pasar dengan tren kenaikan.
    - Bear Market: kondisi pasar dengan tren penurunan.
    - Correction: penurunan pasar sekitar 10% atau lebih.
    """)

with st.expander("📊 MODULE 2 — Fundamental Analysis"):

    st.markdown("""
    ### Financial Statements
    - Income Statement
    - Balance Sheet
    - Cash Flow Statement

    ### Important Financial Metrics

    | Metric | Meaning |
    |---|---|
    | Revenue | Total pendapatan perusahaan |
    | Net Income | Laba bersih |
    | EPS | Earnings Per Share |
    | P/E Ratio | Harga saham dibanding laba per saham |
    | P/B Ratio | Harga saham dibanding nilai buku |
    | ROE | Return on Equity |
    | ROA | Return on Assets |
    | Debt-to-Equity | Perbandingan utang dan ekuitas |
    | Free Cash Flow | Arus kas bebas |

    ### What to Analyze?
    - Revenue growth
    - Earnings growth
    - Profit margins
    - Debt levels
    - Cash flow
    - Competitive advantages
    """)

with st.expander("📈 MODULE 3 — Technical Analysis"):

    st.markdown("""
    ### Chart Basics
    - Candlestick Charts
    - Line Charts
    - Volume Charts

    ### Trend Analysis
    - Uptrend
    - Downtrend
    - Sideways Market

    ### Technical Indicators
    - Moving Average (SMA / EMA)
    - RSI
    - MACD
    - Bollinger Bands
    - VWAP
    - ATR

    ### Price Action
    - Support and Resistance
    - Breakout and Breakdown
    - Pullback
    - Reversal
    - Higher Highs and Higher Lows
    """)

with st.expander("💰 MODULE 4 — Stock Valuation"):

    st.markdown("""
    ### Valuation Methods
    - Price-to-Earnings (P/E)
    - Forward P/E
    - Price-to-Book (P/B)
    - PEG Ratio
    - Dividend Discount Model
    - Discounted Cash Flow (DCF)

    ### Important Concepts
    - Intrinsic Value
    - Fair Value
    - Margin of Safety
    - Undervalued vs Overvalued
    - Growth Expectations
    """)

with st.expander("🌎 MODULE 5 — ETFs & Index Investing"):

    st.markdown("""
    ### What Is an ETF?
    Exchange Traded Fund adalah produk investasi yang diperdagangkan
    di bursa dan biasanya berisi kumpulan aset.

    ### ETF Categories
    - Broad Market ETFs
    - S&P 500 ETFs
    - Nasdaq-100 ETFs
    - Dividend ETFs
    - Bond ETFs
    - Sector ETFs
    - International ETFs
    - Commodity ETFs

    ### Important ETF Metrics
    - Expense Ratio
    - Assets Under Management (AUM)
    - Tracking Error
    - Holdings
    - Dividend Yield
    - Total Return
    """)

with st.expander("💵 MODULE 6 — Dividend Investing"):

    st.markdown("""
    ### Dividend Fundamentals
    - Dividend Per Share
    - Dividend Yield
    - Payout Ratio
    - Dividend Growth
    - Ex-Dividend Date
    - Payment Date

    ### Dividend Strategies
    - Dividend Growth Investing
    - High Dividend Yield Investing
    - Dividend Reinvestment (DRIP)
    - Compounding Returns
    """)

with st.expander("🛡️ MODULE 7 — Risk Management"):

    st.markdown("""
    ### Risk Concepts
    - Volatility
    - Maximum Drawdown
    - Market Risk
    - Liquidity Risk
    - Concentration Risk
    - Currency Risk

    ### Portfolio Management
    - Diversification
    - Asset Allocation
    - Position Sizing
    - Rebalancing
    - Emergency Cash
    """)

with st.expander("🧠 MODULE 8 — Investor Psychology"):

    st.markdown("""
    ### Behavioral Finance
    - Fear and Greed
    - FOMO
    - Panic Selling
    - Confirmation Bias
    - Loss Aversion
    - Herd Mentality

    ### Investor Discipline
    - Long-Term Thinking
    - Investment Plan
    - Avoiding Emotional Decisions
    - Understanding Market Cycles
    """)

with st.expander("🚀 MODULE 9 — Investment Strategies"):

    st.markdown("""
    ### Investment Approaches
    - Buy and Hold
    - Dollar Cost Averaging (DCA)
    - Value Investing
    - Growth Investing
    - Dividend Growth Strategy
    - Index Investing
    - Momentum Investing

    ### Market Cycles
    - Expansion
    - Peak
    - Contraction
    - Recovery
    """)

with st.expander("📖 MODULE 10 — Financial Glossary"):

    st.markdown("""
    | Term | Definition |
    |---|---|
    | ATH | All-Time High |
    | ATL | All-Time Low |
    | EPS | Earnings Per Share |
    | PE | Price-to-Earnings |
    | PBV | Price-to-Book Value |
    | DCF | Discounted Cash Flow |
    | CAGR | Compound Annual Growth Rate |
    | ROE | Return on Equity |
    | IPO | Initial Public Offering |
    | ETF | Exchange Traded Fund |
    | NAV | Net Asset Value |
    | AUM | Assets Under Management |
    | DCA | Dollar Cost Averaging |
    | DRIP | Dividend Reinvestment Plan |
    """)

st.divider()

st.caption(
    "Beunta Market AI | Stock Learning Center | "
    "Educational content only, not investment advice."
)
