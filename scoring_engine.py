import numpy as np
import pandas as pd

def average_score(scores):
    valid_scores = [
        score for score in scores
        if score is not None and np.isfinite(score)
    ]

    if not valid_scores:
        return None

    return float(np.mean(valid_scores))
def etf_quality_score(etf_data):
    scores = []

    expense = etf_data.get("expenseRatio")
    if expense is not None:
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

    aum = etf_data.get("totalAssets")
    if aum is not None:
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


def etf_valuation_score(info):
    return valuation_score(info)


def etf_performance_score(etf_data):
    scores = []

    for key in ["threeYearReturn", "fiveYearReturn"]:
        value = etf_data.get(key)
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

    beta = etf_data.get("beta")
    if beta is not None:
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
