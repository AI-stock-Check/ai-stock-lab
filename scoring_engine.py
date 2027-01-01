import numpy as np
import pandas as pd
import yfinance as yf
print("SCORING ENGINE VERSION: FIXED ATH EXPLANATION")

# =========================================================
# 1. SCORING WEIGHTS
# =========================================================

STOCK_WEIGHTS = {
    "Fundamental": 25,
    "Technical": 25,
    "Valuation": 20,
    "Analyst Sentiment": 10,
    "Risk Assessment": 20
}

# ETF WEIGHTS — ORIGINAL, UNCHANGED
ETF_WEIGHTS = {
    "ETF Quality": 20,
    "ETF Valuation": 20,
    "ETF Performance": 20,
    "Personal Market Strategy": 40
}


# =========================================================
# 2. GENERAL HELPERS
# =========================================================

def safe_float(value):
    try:
        if value is None:
            return None

        result = float(value)

        if not np.isfinite(result):
            return None

        return result

    except (TypeError, ValueError):
        return None


def average_score(scores):

    valid_scores = [
        safe_float(score)
        for score in scores
        if safe_float(score) is not None
    ]

    if not valid_scores:
        return None

    return float(np.mean(valid_scores))


def get_close_series(history):

    if history is None or len(history) == 0:
        return None

    try:
        close = history["Close"]

        if isinstance(close, pd.DataFrame):
            close = close.iloc[:, 0]

        close = pd.to_numeric(
            close,
            errors="coerce"
        ).dropna()

        if len(close) == 0:
            return None

        return close

    except (KeyError, TypeError, IndexError):
        return None


# =========================================================
# 3. FINAL SCORE AND RECOMMENDATION
# =========================================================

def score_result(scores, weights):

    available = {}

    for name, score in scores.items():

        value = safe_float(score)

        if value is not None:
            available[name] = value

    if not available:
        return None, "HOLD", "Low"

    available_weight = sum(
        weights.get(name, 0)
        for name in available
    )

    if available_weight <= 0:
        return None, "HOLD", "Low"

    overall = sum(
        available[name] * weights.get(name, 0)
        for name in available
    ) / available_weight

    if overall >= 85:
        recommendation = "STRONG BUY"

    elif overall >= 70:
        recommendation = "BUY"

    elif overall >= 45:
        recommendation = "HOLD"

    elif overall >= 30:
        recommendation = "SELL"

    else:
        recommendation = "STRONG SELL"

    if available_weight >= 85:
        confidence = "High"

    elif available_weight >= 60:
        confidence = "Medium"

    else:
        confidence = "Low"

    return round(overall, 2), recommendation, confidence


# =========================================================
# 4. STOCK FUNDAMENTAL SCORE
# =========================================================

def fundamental_score(info):

    scores = []

    # Return on Equity
    roe = safe_float(info.get("returnOnEquity"))

    if roe is not None:

        if roe >= 0.20:
            scores.append(100)

        elif roe >= 0.15:
            scores.append(80)

        elif roe >= 0.10:
            scores.append(60)

        elif roe >= 0.05:
            scores.append(40)

        else:
            scores.append(20)

    # Profit Margin
    margin = safe_float(info.get("profitMargins"))

    if margin is not None:

        if margin >= 0.20:
            scores.append(100)

        elif margin >= 0.10:
            scores.append(80)

        elif margin >= 0.05:
            scores.append(60)

        elif margin >= 0:
            scores.append(40)

        else:
            scores.append(20)

    # Revenue Growth
    revenue_growth = safe_float(
        info.get("revenueGrowth")
    )

    if revenue_growth is not None:

        if revenue_growth >= 0.20:
            scores.append(100)

        elif revenue_growth >= 0.10:
            scores.append(80)

        elif revenue_growth >= 0.05:
            scores.append(60)

        elif revenue_growth >= 0:
            scores.append(40)

        else:
            scores.append(20)

    # Earnings Growth
    earnings_growth = safe_float(
        info.get("earningsGrowth")
    )

    if earnings_growth is not None:

        if earnings_growth >= 0.20:
            scores.append(100)

        elif earnings_growth >= 0.10:
            scores.append(80)

        elif earnings_growth >= 0.05:
            scores.append(60)

        elif earnings_growth >= 0:
            scores.append(40)

        else:
            scores.append(20)

    # Debt to Equity
    debt = safe_float(
        info.get("debtToEquity")
    )

    if debt is not None:

        if debt <= 30:
            scores.append(100)

        elif debt <= 60:
            scores.append(80)

        elif debt <= 100:
            scores.append(60)

        elif debt <= 150:
            scores.append(40)

        else:
            scores.append(20)

    # Current Ratio
    current_ratio = safe_float(
        info.get("currentRatio")
    )

    if current_ratio is not None:

        if current_ratio >= 2:
            scores.append(100)

        elif current_ratio >= 1.5:
            scores.append(80)

        elif current_ratio >= 1:
            scores.append(60)

        elif current_ratio >= 0.75:
            scores.append(40)

        else:
            scores.append(20)

    return average_score(scores)


# =========================================================
# 5. STOCK VALUATION SCORE
# =========================================================

def valuation_score(info):

    scores = []

    # P/E Ratio
    pe = safe_float(
        info.get("forwardPE") or info.get("trailingPE")
    )

    if pe is not None and pe > 0:

        if pe <= 15:
            scores.append(100)

        elif pe <= 20:
            scores.append(80)

        elif pe <= 25:
            scores.append(60)

        elif pe <= 30:
            scores.append(40)

        else:
            scores.append(20)

    # Price to Book
    pb = safe_float(
        info.get("priceToBook")
    )

    if pb is not None and pb > 0:

        if pb <= 1:
            scores.append(100)

        elif pb <= 2:
            scores.append(80)

        elif pb <= 3:
            scores.append(60)

        elif pb <= 5:
            scores.append(40)

        else:
            scores.append(20)

    # Price to Sales
    ps = safe_float(
        info.get("priceToSalesTrailing12Months")
    )

    if ps is not None and ps > 0:

        if ps <= 2:
            scores.append(100)

        elif ps <= 4:
            scores.append(80)

        elif ps <= 6:
            scores.append(60)

        elif ps <= 10:
            scores.append(40)

        else:
            scores.append(20)

    return average_score(scores)


# =========================================================
# 6. STOCK TECHNICAL SCORE
# =========================================================

def technical_score(history):

    close = get_close_series(history)

    if close is None or len(close) < 50:
        return None

    current_price = safe_float(
        close.iloc[-1]
    )

    ma20 = safe_float(
        close.rolling(20).mean().iloc[-1]
    )

    ma50 = safe_float(
        close.rolling(50).mean().iloc[-1]
    )

    if current_price is None or ma20 is None or ma50 is None:
        return None

    scores = []

    # Price vs MA20
    if current_price > ma20:
        scores.append(100)
    else:
        scores.append(30)

    # Price vs MA50
    if current_price > ma50:
        scores.append(100)
    else:
        scores.append(30)

    # MA20 vs MA50
    if ma20 > ma50:
        scores.append(100)
    else:
        scores.append(40)

    # RSI
    delta = close.diff()

    gain = delta.clip(lower=0).rolling(14).mean()

    loss = -delta.clip(upper=0).rolling(14).mean()

    avg_gain = gain.iloc[-1]
    avg_loss = loss.iloc[-1]

    if pd.notna(avg_gain) and pd.notna(avg_loss):

        if avg_loss == 0:
            rsi = 50 if avg_gain == 0 else 100

        else:
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))

        if rsi < 30:
            scores.append(50)

        elif rsi <= 50:
            scores.append(85)

        elif rsi <= 65:
            scores.append(100)

        elif rsi <= 70:
            scores.append(75)

        else:
            scores.append(30)

    return average_score(scores)


# =========================================================
# 7. ANALYST SENTIMENT SCORE
# =========================================================

def analyst_score(info):

    recommendation_mean = safe_float(
        info.get("recommendationMean")
    )

    if recommendation_mean is not None:

        if recommendation_mean <= 1.5:
            return 100

        elif recommendation_mean <= 2.0:
            return 80

        elif recommendation_mean <= 3.0:
            return 60

        elif recommendation_mean <= 4.0:
            return 40

        else:
            return 20

    recommendation = str(
        info.get("recommendationKey", "")
    ).lower().replace(" ", "_")

    labels = {
        "strong_buy": 100,
        "buy": 80,
        "hold": 60,
        "underperform": 40,
        "sell": 20,
        "strong_sell": 0
    }

    return labels.get(recommendation)


# =========================================================
# 8. STOCK RISK ASSESSMENT SCORE
# Higher score = lower measured risk
# =========================================================

def risk_assessment_score(info, history):

    close = get_close_series(history)

    if close is None or len(close) < 30:
        return None

    scores = []

    current_price = safe_float(
        close.iloc[-1]
    )

    if current_price is None or current_price <= 0:
        return None

    # -----------------------------------------------------
    # 1. YTD RETURN RISK
    # -----------------------------------------------------

    try:

        current_year = close.index[-1].year

        ytd_data = close[
            close.index.year == current_year
        ]

        previous_year_data = close[
            close.index.year < current_year
        ]

        if not ytd_data.empty:

            if not previous_year_data.empty:

                reference_price = safe_float(
                    previous_year_data.iloc[-1]
                )

            else:

                reference_price = safe_float(
                    ytd_data.iloc[0]
                )

            if reference_price is not None and reference_price > 0:

                ytd_return = (
                    (current_price / reference_price) - 1
                ) * 100

                if ytd_return <= -30:
                    scores.append(20)

                elif ytd_return <= -15:
                    scores.append(40)

                elif ytd_return < 0:
                    scores.append(60)

                elif ytd_return <= 20:
                    scores.append(100)

                elif ytd_return <= 40:
                    scores.append(80)

                elif ytd_return <= 70:
                    scores.append(60)

                elif ytd_return <= 100:
                    scores.append(40)

                else:
                    scores.append(20)

    except (AttributeError, TypeError, IndexError):
        pass

    # -----------------------------------------------------
    # 2. DRAWDOWN FROM ALL-TIME HIGH
    # -----------------------------------------------------

    ath = safe_float(
        info.get("allTimeHigh")
    )

    observed_high = safe_float(
        close.max()
    )

    possible_highs = [
        value for value in [ath, observed_high]
        if value is not None and value > 0
    ]

    if possible_highs:

        highest_price = max(possible_highs)

        drawdown = (
            (current_price / highest_price) - 1
        ) * 100

        if drawdown >= -10:
            scores.append(85)

        elif drawdown >= -20:
            scores.append(80)

        elif drawdown >= -35:
            scores.append(60)

        elif drawdown >= -50:
            scores.append(40)

        else:
            scores.append(20)

    # -----------------------------------------------------
    # 3. RSI RISK
    # -----------------------------------------------------

    delta = close.diff()

    gain = delta.clip(lower=0).rolling(14).mean()

    loss = -delta.clip(upper=0).rolling(14).mean()

    avg_gain = gain.iloc[-1]
    avg_loss = loss.iloc[-1]

    if pd.notna(avg_gain) and pd.notna(avg_loss):

        if avg_loss == 0:
            rsi = 50 if avg_gain == 0 else 100

        else:
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))

        if rsi < 25:
            scores.append(25)

        elif rsi < 30:
            scores.append(40)

        elif rsi <= 65:
            scores.append(100)

        elif rsi <= 70:
            scores.append(75)

        elif rsi <= 80:
            scores.append(40)

        else:
            scores.append(20)

    # -----------------------------------------------------
    # 4. HISTORICAL VOLATILITY
    # -----------------------------------------------------

    daily_returns = close.pct_change().dropna()

    if len(daily_returns) >= 20:

        volatility = (
            daily_returns.tail(60).std()
            * np.sqrt(252)
            * 100
        )

        volatility = safe_float(volatility)

        if volatility is not None:

            if volatility <= 20:
                scores.append(100)

            elif volatility <= 30:
                scores.append(85)

            elif volatility <= 45:
                scores.append(65)

            elif volatility <= 60:
                scores.append(45)

            else:
                scores.append(25)

    return average_score(scores)


# =========================================================
# 9. ETF QUALITY SCORE — ORIGINAL, UNCHANGED
# =========================================================

def etf_quality_score(etf_data):

    scores = []

    # Expense Ratio
    expense = safe_float(
        etf_data.get("expenseRatio")
    )

    if expense is not None and expense >= 0:

        if expense <= 0.05:
            scores.append(100)

        elif expense <= 0.20:
            scores.append(80)

        elif expense <= 0.50:
            scores.append(60)

        elif expense <= 1.00:
            scores.append(40)

        else:
            scores.append(20)

    # Assets Under Management
    aum = safe_float(
        etf_data.get("totalAssets")
    )

    if aum is not None and aum >= 0:

        if aum >= 10_000_000_000:
            scores.append(100)

        elif aum >= 1_000_000_000:
            scores.append(80)

        elif aum >= 100_000_000:
            scores.append(60)

        elif aum >= 10_000_000:
            scores.append(40)

        else:
            scores.append(20)

    return average_score(scores)


# =========================================================
# 10. ETF VALUATION SCORE — ORIGINAL, UNCHANGED
# =========================================================

def etf_valuation_score(info):
    return valuation_score(info)



# =========================================================
# 12. ETF PERSONAL MARKET STRATEGY
# =========================================================

PERSONAL_STRATEGY_WEIGHTS = {
    "ATH Discount": 30,
    "Moving Average Trend": 20,
    "RSI / Market Momentum": 15,
    "YTD Performance": 15,
    "VIX / Market Fear": 20
}


# ---------------------------------------------------------
# 1. GET CURRENT VIX VALUE
# ---------------------------------------------------------

def get_vix_value():

    try:
        vix_history = yf.Ticker("^VIX").history(
            period="5d",
            interval="1d"
        )

        if vix_history is None or vix_history.empty:
            return None

        close = get_close_series(vix_history)

        if close is None or close.empty:
            return None

        return safe_float(close.iloc[-1])

    except Exception:
        return None


# ---------------------------------------------------------
# 2. PERSONAL MARKET STRATEGY ANALYSIS
# ---------------------------------------------------------

def personal_strategy_analysis(
    info,
    history,
    vix_value=None
):

    rows = []
    factor_scores = {}

    close = get_close_series(history)

    if not isinstance(info, dict):
        info = {}

    # -----------------------------------------------------
    # FACTOR 1: ATH DISCOUNT — 30%
    # Higher discount = higher opportunity score
    # -----------------------------------------------------

    ath_score = None
    ath_actual = "N/A"
    ath_explanation = "Data ATH tidak tersedia."

    if close is not None and len(close) > 0:

        current_price = safe_float(close.iloc[-1])
        reported_ath = safe_float(info.get("allTimeHigh"))
        observed_ath = safe_float(close.max())

        possible_ath = [
            value for value in [reported_ath, observed_ath]
            if value is not None and value > 0
        ]

        if current_price is not None and current_price > 0 and possible_ath:

            ath = max(possible_ath)

            drawdown = (
                (current_price / ath) - 1
            ) * 100

            if drawdown >= -5:
                ath_score = 20
            elif drawdown >= -10:
                ath_score = 40
            elif drawdown >= -15:
                ath_score = 60
            elif drawdown >= -25:
                ath_score = 75
            elif drawdown >= -35:
                ath_score = 90
            else:
                ath_score = 100

            ath_actual = f"{drawdown:.2f}%"

            ath_explanation = (
                f"Harga berada {abs(drawdown):.2f}% "
                "di bawah All-Time High. "
                "Diskon lebih besar mendapat skor peluang lebih tinggi."
            )

    factor_scores["ATH Discount"] = ath_score

    rows.append(detail_row(
        "ATH Discount (30%)",
        ath_actual,
        ath_score,
        ath_explanation
    ))

    # -----------------------------------------------------
    # FACTOR 2: MOVING AVERAGE TREND — 20%
    # -----------------------------------------------------

    ma_score = None
    ma_actual = "N/A"
    ma_explanation = "Data moving average tidak mencukupi."

    if close is not None and len(close) >= 50:

        current = safe_float(close.iloc[-1])

        ma20 = safe_float(
            close.rolling(20).mean().iloc[-1]
        )

        ma50 = safe_float(
            close.rolling(50).mean().iloc[-1]
        )

        if all(value is not None for value in [current, ma20, ma50]):

            if current > ma20 and ma20 > ma50:
                ma_score = 100
                ma_explanation = "Tren bullish kuat: harga di atas MA20 dan MA20 di atas MA50."

            elif current > ma20 and ma20 <= ma50:
                ma_score = 70
                ma_explanation = "Harga di atas MA20, tetapi MA20 belum di atas MA50."

            elif current <= ma20 and current > ma50:
                ma_score = 50
                ma_explanation = "Harga melemah terhadap MA20, tetapi masih di atas MA50."

            else:
                ma_score = 25
                ma_explanation = "Tren bearish: harga berada di bawah MA20 dan MA50."

            ma_actual = (
                f"Price: {current:.2f} | "
                f"MA20: {ma20:.2f} | "
                f"MA50: {ma50:.2f}"
            )

    factor_scores["Moving Average Trend"] = ma_score

    rows.append(detail_row(
        "Moving Average Trend (20%)",
        ma_actual,
        ma_score,
        ma_explanation
    ))

    # -----------------------------------------------------
    # FACTOR 3: RSI / MARKET MOMENTUM — 15%
    # Lower RSI = potentially better entry opportunity
    # -----------------------------------------------------

    rsi_score = None
    rsi_actual = "N/A"
    rsi_explanation = "Data RSI tidak tersedia."

    if close is not None and len(close) >= 15:

        delta = close.diff()

        gain = delta.clip(lower=0).rolling(14).mean()
        loss = -delta.clip(upper=0).rolling(14).mean()

        avg_gain = gain.iloc[-1]
        avg_loss = loss.iloc[-1]

        if pd.notna(avg_gain) and pd.notna(avg_loss):

            if avg_loss == 0:
                rsi = 50 if avg_gain == 0 else 100
            else:
                rs = avg_gain / avg_loss
                rsi = 100 - (100 / (1 + rs))

            if rsi < 30:
                rsi_score = 100
                rsi_explanation = "Oversold: potensi peluang beli, tetapi risiko penurunan lanjutan tetap ada."

            elif rsi < 40:
                rsi_score = 85
                rsi_explanation = "Momentum lemah dan mendekati area oversold."

            elif rsi < 50:
                rsi_score = 70
                rsi_explanation = "Momentum relatif lemah."

            elif rsi < 60:
                rsi_score = 55
                rsi_explanation = "Momentum relatif netral."

            elif rsi < 70:
                rsi_score = 40
                rsi_explanation = "Momentum cukup kuat, tetapi ruang entry lebih terbatas."

            else:
                rsi_score = 20
                rsi_explanation = "Overbought: risiko membeli pada harga terlalu tinggi."

            rsi_actual = f"{rsi:.2f}"

    factor_scores["RSI / Market Momentum"] = rsi_score

    rows.append(detail_row(
        "RSI / Market Momentum (15%)",
        rsi_actual,
        rsi_score,
        rsi_explanation
    ))

    # -----------------------------------------------------
    # FACTOR 4: YTD PERFORMANCE — 15%
    # Negative YTD performance = higher correction opportunity
    # -----------------------------------------------------

    ytd_score = None
    ytd_actual = "N/A"
    ytd_explanation = "Data YTD tidak tersedia."

    if close is not None and len(close) > 0:

        try:

            current_year = close.index[-1].year

            ytd_data = close[
                close.index.year == current_year
            ]

            previous_year_data = close[
                close.index.year < current_year
            ]

            if not ytd_data.empty:

                if not previous_year_data.empty:
                    reference_price = safe_float(
                        previous_year_data.iloc[-1]
                    )
                else:
                    reference_price = safe_float(
                        ytd_data.iloc[0]
                    )

                current_price = safe_float(close.iloc[-1])

                if (
                    reference_price is not None
                    and reference_price > 0
                    and current_price is not None
                ):

                    ytd_return = (
                        (current_price / reference_price) - 1
                    ) * 100

                    if ytd_return <= -20:
                        ytd_score = 100
                    elif ytd_return <= -10:
                        ytd_score = 85
                    elif ytd_return < 0:
                        ytd_score = 70
                    elif ytd_return <= 10:
                        ytd_score = 55
                    elif ytd_return <= 20:
                        ytd_score = 40
                    else:
                        ytd_score = 25

                    ytd_actual = f"{ytd_return:.2f}%"

                    ytd_explanation = (
                        "Kinerja YTD negatif mendapat skor peluang lebih tinggi. "
                        "Kenaikan YTD besar mendapat skor lebih rendah."
                    )

        except (AttributeError, TypeError, IndexError):
            pass

    factor_scores["YTD Performance"] = ytd_score

    rows.append(detail_row(
        "YTD Performance (15%)",
        ytd_actual,
        ytd_score,
        ytd_explanation
    ))

    # -----------------------------------------------------
    # FACTOR 5: VIX / MARKET FEAR — 20%
    # Higher VIX = higher contrarian opportunity score
    # -----------------------------------------------------

    vix_score = None
    vix_actual = "N/A"
    vix_explanation = "Data VIX tidak tersedia."

    vix_value = safe_float(vix_value)

    if vix_value is not None and vix_value >= 0:

        if vix_value < 12:
            vix_score = 20
            vix_label = "Very Low Volatility"

        elif vix_value < 15:
            vix_score = 35
            vix_label = "Low Volatility"

        elif vix_value < 20:
            vix_score = 50
            vix_label = "Normal Market"

        elif vix_value < 25:
            vix_score = 70
            vix_label = "Elevated Fear"

        elif vix_value < 30:
            vix_score = 85
            vix_label = "High Fear"

        else:
            vix_score = 100
            vix_label = "Extreme Fear"

        vix_actual = f"{vix_value:.2f}"

        vix_explanation = (
            f"{vix_label}. VIX tinggi dapat membuka peluang entry "
            "kontrarian, tetapi juga menunjukkan risiko volatilitas "
            "pasar yang lebih tinggi."
        )

    factor_scores["VIX / Market Fear"] = vix_score

    rows.append(detail_row(
        "VIX / Market Fear (20%)",
        vix_actual,
        vix_score,
        vix_explanation
    ))

    # -----------------------------------------------------
    # FINAL WEIGHTED PERSONAL STRATEGY SCORE
    # -----------------------------------------------------

    weighted_total = 0
    available_weight = 0

    for factor, weight in PERSONAL_STRATEGY_WEIGHTS.items():

        score = safe_float(factor_scores.get(factor))

        if score is not None:

            weighted_total += score * weight
            available_weight += weight

    if available_weight == 0:
        final_score = None

    else:
        final_score = round(
            weighted_total / available_weight,
            2
        )

    return final_score, rows


# ---------------------------------------------------------
# 3. ETF PERSONAL MARKET STRATEGY SCORE
# ---------------------------------------------------------

def etf_market_strategy_score(
    info,
    history,
    vix_value=None
):

    score, _ = personal_strategy_analysis(
        info,
        history,
        vix_value
    )

    return score



# =========================================================
# 12.5. SCORING DETAILS
# Penjelasan faktor tanpa mengubah rumus scoring utama
# =========================================================

def detail_row(factor, actual_value, score, explanation=""):

    return {
        "Factor": factor,
        "Actual Value": actual_value,
        "Score": score,
        "Explanation": explanation
    }


def display_value(value, suffix=""):

    value = safe_float(value)

    if value is None:
        return "N/A"

    return f"{value:.2f}{suffix}"


def detail_average(rows):

    valid_scores = [
        row["Score"]
        for row in rows
        if safe_float(row.get("Score")) is not None
    ]

    return average_score(valid_scores)


# =========================================================
# FUNDAMENTAL DETAILS
# =========================================================

def fundamental_details(info):

    rows = []

    factors = [
        ("ROE", "returnOnEquity", "%"),
        ("Profit Margin", "profitMargins", "%"),
        ("Revenue Growth", "revenueGrowth", "%"),
        ("Earnings Growth", "earningsGrowth", "%"),
        ("Debt to Equity", "debtToEquity", ""),
        ("Current Ratio", "currentRatio", "")
    ]

    for name, key, suffix in factors:

        value = safe_float(info.get(key))
        score = None

        if value is not None:

            if name == "ROE":

                value *= 100

                if value >= 20:
                    score = 100
                elif value >= 15:
                    score = 80
                elif value >= 10:
                    score = 60
                elif value >= 5:
                    score = 40
                else:
                    score = 20

            elif name == "Profit Margin":

                value *= 100

                if value >= 20:
                    score = 100
                elif value >= 10:
                    score = 80
                elif value >= 5:
                    score = 60
                elif value >= 0:
                    score = 40
                else:
                    score = 20

            elif name in ["Revenue Growth", "Earnings Growth"]:

                value *= 100

                if value >= 20:
                    score = 100
                elif value >= 10:
                    score = 80
                elif value >= 5:
                    score = 60
                elif value >= 0:
                    score = 40
                else:
                    score = 20

            elif name == "Debt to Equity":

                if value <= 30:
                    score = 100
                elif value <= 60:
                    score = 80
                elif value <= 100:
                    score = 60
                elif value <= 150:
                    score = 40
                else:
                    score = 20

            elif name == "Current Ratio":

                if value >= 2:
                    score = 100
                elif value >= 1.5:
                    score = 80
                elif value >= 1:
                    score = 60
                elif value >= 0.75:
                    score = 40
                else:
                    score = 20

        rows.append(
            detail_row(
                name,
                display_value(
                    value,
                    "%" if suffix == "%" else ""
                ),
                score
            )
        )

    return rows


# =========================================================
# VALUATION DETAILS
# =========================================================

def valuation_details(info):

    rows = []

    pe = safe_float(
        info.get("forwardPE") or info.get("trailingPE")
    )

    if pe is not None and pe > 0:

        if pe <= 15:
            score = 100
        elif pe <= 20:
            score = 80
        elif pe <= 25:
            score = 60
        elif pe <= 30:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row("P/E Ratio", display_value(pe), score))

    pb = safe_float(info.get("priceToBook"))

    if pb is not None and pb > 0:

        if pb <= 1:
            score = 100
        elif pb <= 2:
            score = 80
        elif pb <= 3:
            score = 60
        elif pb <= 5:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row("Price to Book", display_value(pb), score))

    ps = safe_float(
        info.get("priceToSalesTrailing12Months")
    )

    if ps is not None and ps > 0:

        if ps <= 2:
            score = 100
        elif ps <= 4:
            score = 80
        elif ps <= 6:
            score = 60
        elif ps <= 10:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row("Price to Sales", display_value(ps), score))

    return rows


# =========================================================
# TECHNICAL DETAILS
# =========================================================

def technical_details(history):

    rows = []
    close = get_close_series(history)

    if close is None or len(close) < 50:
        return rows

    current = safe_float(close.iloc[-1])
    ma20 = safe_float(close.rolling(20).mean().iloc[-1])
    ma50 = safe_float(close.rolling(50).mean().iloc[-1])

    if current is not None and ma20 is not None:

        score = 100 if current > ma20 else 30

        rows.append(detail_row(
            "Price vs MA20",
            display_value(current),
            score,
            "Harga di atas MA20 lebih positif."
        ))

    if current is not None and ma50 is not None:

        score = 100 if current > ma50 else 30

        rows.append(detail_row(
            "Price vs MA50",
            display_value(current),
            score,
            "Harga di atas MA50 lebih positif."
        ))

    if ma20 is not None and ma50 is not None:

        score = 100 if ma20 > ma50 else 40

        rows.append(detail_row(
            "MA20 vs MA50",
            f"MA20: {ma20:.2f} | MA50: {ma50:.2f}",
            score,
            "MA20 di atas MA50 menunjukkan tren lebih positif."
        ))

    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()

    avg_gain = gain.iloc[-1]
    avg_loss = loss.iloc[-1]

    if pd.notna(avg_gain) and pd.notna(avg_loss):

        if avg_loss == 0:
            rsi = 50 if avg_gain == 0 else 100
        else:
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))

        if rsi < 30:
            score = 50
        elif rsi <= 50:
            score = 85
        elif rsi <= 65:
            score = 100
        elif rsi <= 70:
            score = 75
        else:
            score = 30

        rows.append(detail_row(
            "RSI (14)",
            display_value(rsi),
            score
        ))

    return rows


# =========================================================
# ANALYST SENTIMENT DETAILS
# =========================================================

def analyst_details(info):

    recommendation_mean = safe_float(
        info.get("recommendationMean")
    )

    if recommendation_mean is not None:

        if recommendation_mean <= 1.5:
            score = 100
        elif recommendation_mean <= 2.0:
            score = 80
        elif recommendation_mean <= 3.0:
            score = 60
        elif recommendation_mean <= 4.0:
            score = 40
        else:
            score = 20

        return [
            detail_row(
                "Analyst Recommendation Mean",
                display_value(recommendation_mean),
                score,
                "1 = Strong Buy, 5 = Strong Sell."
            )
        ]

    recommendation = str(
        info.get("recommendationKey", "")
    ).lower().replace(" ", "_")

    labels = {
        "strong_buy": 100,
        "buy": 80,
        "hold": 60,
        "underperform": 40,
        "sell": 20,
        "strong_sell": 0
    }

    score = labels.get(recommendation)

    return [
        detail_row(
            "Analyst Recommendation",
            recommendation or "N/A",
            score
        )
    ]


# =========================================================
# RISK ASSESSMENT DETAILS
# =========================================================

def risk_assessment_details(info, history):

    rows = []
    close = get_close_series(history)

    if close is None or len(close) < 30:
        return rows

    current_price = safe_float(close.iloc[-1])

    if current_price is None or current_price <= 0:
        return rows

    # 1. YTD RETURN

    try:

        current_year = close.index[-1].year

        ytd_data = close[
            close.index.year == current_year
        ]

        previous_year_data = close[
            close.index.year < current_year
        ]

        if not ytd_data.empty:

            if not previous_year_data.empty:
                reference_price = safe_float(
                    previous_year_data.iloc[-1]
                )
            else:
                reference_price = safe_float(
                    ytd_data.iloc[0]
                )

            if reference_price is not None and reference_price > 0:

                ytd_return = (
                    (current_price / reference_price) - 1
                ) * 100

                if ytd_return <= -30:
                    score = 20
                elif ytd_return <= -15:
                    score = 40
                elif ytd_return < 0:
                    score = 60
                elif ytd_return <= 20:
                    score = 100
                elif ytd_return <= 40:
                    score = 80
                elif ytd_return <= 70:
                    score = 60
                elif ytd_return <= 100:
                    score = 40
                else:
                    score = 20

                rows.append(detail_row(
                    "YTD Return",
                    display_value(ytd_return, "%"),
                    score
                ))

    except (AttributeError, TypeError, IndexError):
        pass

        # 2. ATH DRAWDOWN

    ath = safe_float(info.get("allTimeHigh"))
    observed_high = safe_float(close.max())

    possible_highs = [
        value for value in [ath, observed_high]
        if value is not None and value > 0
    ]

    if possible_highs:

        highest_price = max(possible_highs)

        drawdown = (
            (current_price / highest_price) - 1
        ) * 100

        if drawdown >= -10:
            score = 85
        elif drawdown >= -20:
            score = 80
        elif drawdown >= -35:
            score = 60
        elif drawdown >= -50:
            score = 40
        else:
            score = 20

        rows.append(detail_row(
            "ATH Drawdown",
            display_value(drawdown, "%"),
            score,
            f"Drawdown dari ATH sebesar {abs(drawdown):.2f}%."
        ))

    # 3. RSI

    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()

    avg_gain = gain.iloc[-1]
    avg_loss = loss.iloc[-1]

    if pd.notna(avg_gain) and pd.notna(avg_loss):

        if avg_loss == 0:
            rsi = 50 if avg_gain == 0 else 100
        else:
            rs = avg_gain / avg_loss
            rsi = 100 - (100 / (1 + rs))

        if rsi < 25:
            score = 25
        elif rsi < 30:
            score = 40
        elif rsi <= 65:
            score = 100
        elif rsi <= 70:
            score = 75
        elif rsi <= 80:
            score = 40
        else:
            score = 20

        rows.append(detail_row(
            "RSI (14)",
            display_value(rsi),
            score
        ))

    # 4. ANNUALIZED VOLATILITY

    daily_returns = close.pct_change().dropna()

    if len(daily_returns) >= 20:

        volatility = (
            daily_returns.tail(60).std()
            * np.sqrt(252)
            * 100
        )

        volatility = safe_float(volatility)

        if volatility is not None:

            if volatility <= 20:
                score = 100
            elif volatility <= 30:
                score = 85
            elif volatility <= 45:
                score = 65
            elif volatility <= 60:
                score = 45
            else:
                score = 25

            rows.append(detail_row(
                "Annualized Volatility (60D)",
                display_value(volatility, "%"),
                score
            ))

    return rows


# =========================================================
# ETF QUALITY DETAILS
# =========================================================

def etf_quality_details(etf_data):

    rows = []

    expense = safe_float(etf_data.get("expenseRatio"))

    if expense is not None and expense >= 0:

        if expense <= 0.05:
            score = 100
        elif expense <= 0.20:
            score = 80
        elif expense <= 0.50:
            score = 60
        elif expense <= 1.00:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row(
        "Expense Ratio",
        display_value(expense, "%"),
        score
    ))

    aum = safe_float(etf_data.get("totalAssets"))

    if aum is not None and aum >= 0:

        if aum >= 10_000_000_000:
            score = 100
        elif aum >= 1_000_000_000:
            score = 80
        elif aum >= 100_000_000:
            score = 60
        elif aum >= 10_000_000:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row(
        "Assets Under Management",
        f"${aum:,.0f}" if aum is not None else "N/A",
        score
    ))

    return rows


# =========================================================
# ETF PERFORMANCE SCORE — ORIGINAL FORMULA RESTORED
# =========================================================

def etf_performance_score(etf_data):

    rows = etf_performance_details(etf_data)

    return detail_average(rows)

# =========================================================
# ETF PERFORMANCE DETAILS
# =========================================================

def etf_performance_details(etf_data):

    rows = []

    for key, label in [
        ("threeYearReturn", "3-Year Return"),
        ("fiveYearReturn", "5-Year Return")
    ]:

        value = safe_float(etf_data.get(key))

        if value is not None:

            if value >= 0.15:
                score = 100
            elif value >= 0.10:
                score = 80
            elif value >= 0.05:
                score = 60
            elif value >= 0:
                score = 40
            else:
                score = 20

            actual = display_value(value * 100, "%")

        else:
            score = None
            actual = "N/A"

        rows.append(detail_row(label, actual, score))

    beta = safe_float(etf_data.get("beta"))

    if beta is not None and beta >= 0:

        if beta <= 0.8:
            score = 100
        elif beta <= 1.0:
            score = 80
        elif beta <= 1.2:
            score = 60
        elif beta <= 1.5:
            score = 40
        else:
            score = 20

    else:
        score = None

    rows.append(detail_row(
        "Beta",
        display_value(beta),
        score
    ))

    return rows



# =========================================================
# ETF PERSONAL MARKET STRATEGY DETAILS
# =========================================================

def etf_market_strategy_details(info, history, vix_value=None):

    _, rows = personal_strategy_analysis(
        info,
        history,
        vix_value
    )

    return rows

# =========================================================
# BUILD ALL COMPONENT DETAILS
# =========================================================

def build_analysis_details(
    market,
    info,
    history,
    etf_data=None,
    vix_value=None
):

    if not isinstance(info, dict):
        info = {}

    if not isinstance(etf_data, dict):
        etf_data = {}

    if market == "US ETFs":

        return {
            "ETF Quality": etf_quality_details(etf_data),

            "ETF Valuation": valuation_details(info),

            "ETF Performance": etf_performance_details(etf_data),

            "Personal Market Strategy": etf_market_strategy_details(
                info,
                history,
                vix_value
            )
        }

    return {
        "Fundamental": fundamental_details(info),
        "Valuation": valuation_details(info),
        "Technical": technical_details(history),
        "Analyst Sentiment": analyst_details(info),
        "Risk Assessment": risk_assessment_details(info, history)
    }

# =========================================================
# 13. MAIN ANALYSIS ENGINE
# =========================================================

def generate_analysis(
    ticker,
    market,
    info,
    history,
    etf_data=None
):

    ticker = str(ticker).strip().upper()

    if not isinstance(info, dict):
        info = {}

    if not isinstance(etf_data, dict):
        etf_data = {}

    # SGOV SPECIAL CLASSIFICATION
    if ticker == "SGOV":

        return {
            "scores": {},
            "details": {},
            "overall_score": None,
            "recommendation": "HOLD",
            "confidence": "Special Classification",
            "reason": "SGOV diklasifikasikan sebagai cash equivalent."
        }

    vix_value = None

    if market == "US ETFs":

        vix_value = get_vix_value()

        scores = {
            "ETF Quality": etf_quality_score(etf_data),

            "ETF Valuation": etf_valuation_score(info),

            "ETF Performance": etf_performance_score(etf_data),

            "Personal Market Strategy": etf_market_strategy_score(
                info,
                history,
                vix_value
            )
        }

        weights = ETF_WEIGHTS

    else:

        scores = {
            "Fundamental": fundamental_score(info),
            "Technical": technical_score(history),
            "Valuation": valuation_score(info),
            "Analyst Sentiment": analyst_score(info),
            "Risk Assessment": risk_assessment_score(info, history)
        }

        weights = STOCK_WEIGHTS

    details = build_analysis_details(
        market=market,
        info=info,
        history=history,
        etf_data=etf_data,
        vix_value=vix_value
    )

    overall, recommendation, confidence = score_result(
        scores,
        weights
    )

    if market != "US ETFs":

        risk_score = safe_float(
            scores.get("Risk Assessment")
        )

        if risk_score is None or risk_score < 50:

            if recommendation in ["STRONG BUY", "BUY"]:
                recommendation = "HOLD"

        elif risk_score < 65:

            if recommendation == "STRONG BUY":
                recommendation = "BUY"

    available_components = sum(
        value is not None
        for value in scores.values()
    )

    if overall is not None:

        reason = (
            f"Skor gabungan {overall:.2f}/100 "
            f"dari {available_components} komponen tersedia."
        )

    else:

        reason = "Data belum cukup untuk menghitung rekomendasi."

    return {
        "scores": scores,
        "details": details,
        "overall_score": overall,
        "recommendation": recommendation,
        "confidence": confidence,
        "reason": reason
    }


