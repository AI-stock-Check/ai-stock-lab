import numpy as np
import pandas as pd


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
# 11. ETF PERFORMANCE SCORE — ORIGINAL, UNCHANGED
# =========================================================

def etf_performance_score(etf_data):

    scores = []

    for key in ["threeYearReturn", "fiveYearReturn"]:

        value = safe_float(
            etf_data.get(key)
        )

        if value is not None:

            if value >= 0.15:
                scores.append(100)

            elif value >= 0.10:
                scores.append(80)

            elif value >= 0.05:
                scores.append(60)

            elif value >= 0:
                scores.append(40)

            else:
                scores.append(20)

    # Beta
    beta = safe_float(
        etf_data.get("beta")
    )

    if beta is not None and beta >= 0:

        if beta <= 0.8:
            scores.append(100)

        elif beta <= 1.0:
            scores.append(80)

        elif beta <= 1.2:
            scores.append(60)

        elif beta <= 1.5:
            scores.append(40)

        else:
            scores.append(20)

    return average_score(scores)


# =========================================================
# 12. PERSONAL MARKET STRATEGY — ORIGINAL, UNCHANGED
# =========================================================

def etf_market_strategy_score(info, history):

    close = get_close_series(history)

    if close.empty or len(close) < 50:
        return None

    current_price = safe_float(
        close.iloc[-1]
    )

    ath = safe_float(
        info.get("allTimeHigh")
    )

    if current_price is None or ath is None or ath <= 0:
        return None

    # Hitung YTD berdasarkan data tahun berjalan
    last_date = close.index[-1]

    current_year = last_date.year

    ytd_data = close[
        close.index.year == current_year
    ]

    if ytd_data.empty:
        return None

    year_start_price = safe_float(
        ytd_data.iloc[0]
    )

    if year_start_price is None or year_start_price <= 0:
        return None

    ytd_return = (
        (current_price / year_start_price) - 1
    ) * 100

    # Skor berdasarkan jarak dari ATH
    drawdown = (
        (current_price / ath) - 1
    ) * 100

    if drawdown <= -20:
        score = 100

    elif drawdown <= -10:
        score = 80

    else:

        ma20 = close.tail(20).mean()

        ma50 = close.tail(50).mean()

        if current_price > ma20 and current_price > ma50:
            score = 70

        else:
            score = 45

    # Batasi skor berdasarkan kenaikan YTD
    if ytd_return > 30:
        score = min(score, 40)

    elif ytd_return > 20:
        score = min(score, 60)

    elif ytd_return > 10:
        score = min(score, 80)

    return score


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

    # -----------------------------------------------------
    # SGOV SPECIAL CLASSIFICATION — ORIGINAL
    # -----------------------------------------------------

    if ticker == "SGOV":

        return {
            "scores": {},
            "overall_score": None,
            "recommendation": "HOLD",
            "confidence": "Special Classification",
            "reason": "SGOV diklasifikasikan sebagai cash equivalent."
        }

    # -----------------------------------------------------
    # ETF ANALYSIS — ORIGINAL, UNCHANGED
    # -----------------------------------------------------

    if market == "US ETFs":

        scores = {
            "ETF Quality": etf_quality_score(etf_data),

            "ETF Valuation": etf_valuation_score(info),

            "ETF Performance": etf_performance_score(etf_data),

            "Personal Market Strategy": etf_market_strategy_score(
                info,
                history
            )
        }

        weights = ETF_WEIGHTS

    # -----------------------------------------------------
    # STOCK ANALYSIS — US STOCKS + INDONESIA STOCKS
    # -----------------------------------------------------

    else:

        scores = {
            "Fundamental": fundamental_score(info),

            "Technical": technical_score(history),

            "Valuation": valuation_score(info),

            "Analyst Sentiment": analyst_score(info),

            "Risk Assessment": risk_assessment_score(
                info,
                history
            )
        }

        weights = STOCK_WEIGHTS

    # -----------------------------------------------------
    # CALCULATE FINAL SCORE
    # -----------------------------------------------------

    overall, recommendation, confidence = score_result(
        scores,
        weights
    )

    # -----------------------------------------------------
    # STOCK RISK GATE
    # ETF RECOMMENDATION IS NOT MODIFIED
    # -----------------------------------------------------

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

    # -----------------------------------------------------
    # ANALYSIS REASON
    # -----------------------------------------------------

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

        reason = (
            "Data belum cukup untuk menghitung rekomendasi."
        )

    # Risk explanation for stocks only
    if market != "US ETFs":

        risk_score = safe_float(
            scores.get("Risk Assessment")
        )

        if risk_score is None:

            reason += (
                " Risk Assessment belum tersedia."
            )

        elif risk_score < 50:

            reason += (
                f" Risk Assessment rendah ({risk_score:.1f}); "
                "rekomendasi BUY dibatasi menjadi HOLD."
            )

        elif risk_score < 65:

            reason += (
                f" Risk Assessment sedang ({risk_score:.1f})."
            )

        else:

            reason += (
                f" Risk Assessment cukup baik ({risk_score:.1f})."
            )

    # -----------------------------------------------------
    # FINAL OUTPUT
    # -----------------------------------------------------

    return {
        "scores": scores,
        "overall_score": overall,
        "recommendation": recommendation,
        "confidence": confidence,
        "reason": reason
    }
