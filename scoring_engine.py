
import numpy as np
import pandas as pd


STOCK_WEIGHTS = {
    "Fundamental": 35,
    "Technical": 30,
    "Valuation": 20,
    "Analyst Sentiment": 15
}


def average_score(scores):
    valid = [
        float(x) for x in scores
        if x is not None and np.isfinite(x)
    ]
    return float(np.mean(valid)) if valid else None


def score_result(scores, weights):
    available = {
        name: score
        for name, score in scores.items()
        if score is not None and np.isfinite(score)
    }

    if not available:
        return None, "N/A", "Low"

    total_weight = sum(weights[name] for name in available)

    overall = sum(
        scores[name] * weights[name]
        for name in available
    ) / total_weight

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

    confidence = (
        "High" if total_weight >= 85 else
        "Medium" if total_weight >= 60 else
        "Low"
    )

    return round(overall, 2), recommendation, confidence


def fundamental_score(info):
    scores = []

    def add(value, rules):
        if value is None or not np.isfinite(value):
            return

        for threshold, points in rules:
            if value >= threshold:
                scores.append(points)
                return

        scores.append(20)

    add(info.get("revenueGrowth"), [
        (0.20, 100), (0.10, 80), (0.03, 60), (0, 40)
    ])

    add(info.get("profitMargins"), [
        (0.20, 100), (0.10, 80), (0.05, 60), (0, 40)
    ])

    add(info.get("returnOnEquity"), [
        (0.20, 100), (0.15, 80), (0.08, 60), (0, 40)
    ])

    add(info.get("earningsGrowth"), [
        (0.20, 100), (0.10, 80), (0, 60), (-0.10, 40)
    ])

    debt = info.get("debtToEquity")
    if debt is not None and np.isfinite(debt):
        scores.append(
            100 if debt < 30 else
            80 if debt < 60 else
            60 if debt < 100 else
            40 if debt < 200 else 20
        )

    return average_score(scores)


def valuation_score(info):
    scores = []

    pe = info.get("forwardPE") or info.get("trailingPE")
    if pe is not None and np.isfinite(pe) and pe > 0:
        scores.append(
            100 if pe < 12 else
            80 if pe < 18 else
            60 if pe < 25 else
            40 if pe < 35 else 20
        )

    pb = info.get("priceToBook")
    if pb is not None and np.isfinite(pb) and pb > 0:
        scores.append(
            100 if pb < 1.5 else
            80 if pb < 3 else
            60 if pb < 5 else
            40 if pb < 8 else 20
        )

    ps = info.get("priceToSalesTrailing12Months")
    if ps is not None and np.isfinite(ps) and ps > 0:
        scores.append(
            100 if ps < 2 else
            80 if ps < 4 else
            60 if ps < 7 else
            40 if ps < 10 else 20
        )

    return average_score(scores)


def technical_score(history):
    if history is None or len(history) < 50:
        return None

    close = history["Close"].dropna()

    if len(close) < 50:
        return None

    scores = []

    for period in [20, 50, 200]:
        if len(close) >= period:
            ma = close.rolling(period).mean().iloc[-1]
            if pd.notna(ma):
                scores.append(100 if close.iloc[-1] > ma else 20)

    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    rsi = (100 - (100 / (1 + rs))).iloc[-1]

    if pd.notna(rsi):
        scores.append(
            100 if 45 <= rsi <= 65 else
            70 if 35 <= rsi < 45 or 65 < rsi <= 70 else
            30
        )

    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()

    scores.append(100 if macd.iloc[-1] > signal.iloc[-1] else 20)

    return average_score(scores)


def analyst_score(info):
    mean = info.get("recommendationMean")

    if mean is None or not np.isfinite(mean) or not 1 <= mean <= 5:
        return None

    return float((5 - mean) * 25)


def etf_quality_score(etf_data):
    scores = []

    expense = etf_data.get("expenseRatio")
    if expense is not None and np.isfinite(expense) and expense >= 0:
        scores.append(
            100 if expense <= 0.05 else
            80 if expense <= 0.20 else
            60 if expense <= 0.50 else
            40 if expense <= 1.00 else 20
        )

    assets = etf_data.get("totalAssets")
    if assets is not None and np.isfinite(assets) and assets > 0:
        scores.append(
            100 if assets >= 10_000_000_000 else
            80 if assets >= 1_000_000_000 else
            60 if assets >= 100_000_000 else
            40 if assets >= 10_000_000 else 20
        )

    return average_score(scores)


def etf_valuation_score(info):
    return valuation_score(info)


def etf_performance_score(etf_data):
    scores = []

    return_3y = etf_data.get("threeYearReturn")
    if return_3y is not None and np.isfinite(return_3y):
        scores.append(
            100 if return_3y >= 0.15 else
            80 if return_3y >= 0.10 else
            60 if return_3y >= 0.05 else
            40 if return_3y >= 0 else 20
        )

    return_5y = etf_data.get("fiveYearReturn")
    if return_5y is not None and np.isfinite(return_5y):
        scores.append(
            100 if return_5y >= 0.15 else
            80 if return_5y >= 0.10 else
            60 if return_5y >= 0.05 else
            40 if return_5y >= 0 else 20
        )

    beta = etf_data.get("beta")
    if beta is not None and np.isfinite(beta) and beta > 0:
        scores.append(
            100 if beta <= 0.80 else
            80 if beta <= 1.00 else
            60 if beta <= 1.20 else
            40 if beta <= 1.50 else 20
        )

    return average_score(scores)
    


# PERSONAL MARKET STRATEGY
def etf_market_strategy_score(info, history):
    if history is None or len(history) < 50:
        return None

    close = history["Close"].dropna()

    if len(close) < 50:
        return None

    ath = info.get("allTimeHigh")
    current_price = close.iloc[-1]

    if ath is None or not np.isfinite(ath) or ath <= 0:
        return None

    drawdown = (current_price - ath) / ath * 100

    if drawdown <= -20:
        return 100

    elif drawdown <= -10:
        return 80

    ma20 = close.rolling(20).mean().iloc[-1]
    ma50 = close.rolling(50).mean().iloc[-1]

    if current_price > ma20 and current_price > ma50:
        return 70

    return 45


def generate_analysis(ticker, market, info, history, etf_data=None):

def generate_analysis(ticker, market, info, history, etf_data=None):
    if ticker.strip().upper() == "SGOV":
        return {
            "scores": {},
            "overall_score": None,
            "recommendation": "HOLD",
            "confidence": "Special Classification",
            "reason": "SGOV diklasifikasikan sebagai cash equivalent."
        }

    if not isinstance(info, dict):
        info = {}

    if not isinstance(etf_data, dict):
        etf_data = {}

    if market == "US ETFs":
    scores = {
        "ETF Quality": etf_quality_score(etf_data),
        "ETF Valuation": etf_valuation_score(info),
        "ETF Performance": etf_performance_score(etf_data),
        "Personal Market Strategy": etf_market_strategy_score(info, history)
    }

    weights = {
        "ETF Quality": 23.33,
        "ETF Valuation": 23.33,
        "ETF Performance": 23.34,
        "Personal Market Strategy": 30
    }
    else:
        scores = {
            "Fundamental": fundamental_score(info),
            "Technical": technical_score(history),
            "Valuation": valuation_score(info),
            "Analyst Sentiment": analyst_score(info)
        }

        weights = STOCK_WEIGHTS

    overall, recommendation, confidence = score_result(
        scores, weights
    )

    return {
        "scores": scores,
        "overall_score": overall,
        "recommendation": recommendation,
        "confidence": confidence,
        "reason": (
            f"Skor gabungan {overall:.2f}/100 "
            f"dari {sum(v is not None for v in scores.values())} "
            "komponen tersedia."
            if overall is not None else
            "Data belum cukup untuk menghitung rekomendasi."
        )
    }
