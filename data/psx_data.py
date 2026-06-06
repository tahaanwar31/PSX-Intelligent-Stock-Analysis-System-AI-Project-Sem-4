"""PSX stock dataset, historical data generation, and EDA utilities."""

import math
import random
from datetime import date, timedelta
from typing import Literal

import numpy as np
import pandas as pd

PSX_STOCKS = [
    {
        "ticker": "OGDC", "name": "Oil & Gas Development Co.", "sector": "Oil & Gas Exploration",
        "price": 138.5, "open": 137.2, "high": 140.1, "low": 136.0, "volume": 8500000,
        "dividendHistory": "High", "riskLevel": "Medium", "expectedReturn": 18.5,
        "marketTrendFactor": "Bullish", "peRatio": 6.2,
    },
    {
        "ticker": "HUBC", "name": "Hub Power Company Ltd.", "sector": "Power Generation",
        "price": 114.2, "open": 113.5, "high": 115.8, "low": 112.1, "volume": 5200000,
        "dividendHistory": "High", "riskLevel": "Low", "expectedReturn": 14.2,
        "marketTrendFactor": "Neutral", "peRatio": 5.4,
    },
    {
        "ticker": "SYS", "name": "Systems Limited", "sector": "Technology",
        "price": 432.8, "open": 428.0, "high": 437.5, "low": 423.0, "volume": 3100000,
        "dividendHistory": "Low", "riskLevel": "High", "expectedReturn": 28.0,
        "marketTrendFactor": "Bullish", "peRatio": 18.5,
    },
    {
        "ticker": "ENGRO", "name": "Engro Corporation Ltd.", "sector": "Fertilizer & conglomerate",
        "price": 312.4, "open": 315.0, "high": 318.0, "low": 310.2, "volume": 2400000,
        "dividendHistory": "High", "riskLevel": "Low", "expectedReturn": 16.5,
        "marketTrendFactor": "Neutral", "peRatio": 7.1,
    },
    {
        "ticker": "LUCK", "name": "Lucky Cement Limited", "sector": "Cement",
        "price": 685.0, "open": 692.0, "high": 695.5, "low": 678.0, "volume": 1800000,
        "dividendHistory": "Medium", "riskLevel": "Medium", "expectedReturn": 19.0,
        "marketTrendFactor": "Bearish", "peRatio": 8.9,
    },
    {
        "ticker": "MCB", "name": "MCB Bank Limited", "sector": "Commercial Banks",
        "price": 185.3, "open": 184.0, "high": 187.0, "low": 183.0, "volume": 1200000,
        "dividendHistory": "High", "riskLevel": "Low", "expectedReturn": 12.8,
        "marketTrendFactor": "Neutral", "peRatio": 4.8,
    },
    {
        "ticker": "KEL", "name": "K-Electric Limited", "sector": "Power Generation",
        "price": 4.85, "open": 4.92, "high": 5.10, "low": 4.75, "volume": 15400000,
        "dividendHistory": "Low", "riskLevel": "High", "expectedReturn": 8.5,
        "marketTrendFactor": "Bearish", "peRatio": 24.0,
    },
    {
        "ticker": "PSO", "name": "Pakistan State Oil Co.", "sector": "Oil & Gas Marketing",
        "price": 172.6, "open": 171.0, "high": 175.5, "low": 169.8, "volume": 4100000,
        "dividendHistory": "Medium", "riskLevel": "Medium", "expectedReturn": 15.0,
        "marketTrendFactor": "Neutral", "peRatio": 5.9,
    },
    {
        "ticker": "FFC", "name": "Fauji Fertilizer Co. Ltd.", "sector": "Fertilizer & conglomerate",
        "price": 121.2, "open": 120.5, "high": 122.3, "low": 119.5, "volume": 3800000,
        "dividendHistory": "High", "riskLevel": "Low", "expectedReturn": 13.5,
        "marketTrendFactor": "Bullish", "peRatio": 6.0,
    },
    {
        "ticker": "MARI", "name": "Mari Petroleum Co. Ltd.", "sector": "Oil & Gas Exploration",
        "price": 2450.0, "open": 2420.0, "high": 2485.0, "low": 2410.0, "volume": 4500000,
        "dividendHistory": "High", "riskLevel": "Medium", "expectedReturn": 21.5,
        "marketTrendFactor": "Bullish", "peRatio": 6.8,
    },
]

CORRELATION_MATRIX = {
    "features": ["Close Price", "Volume", "PE Ratio", "Dividend Yield", "Risk Factor"],
    "matrix": [
        [1.0, 0.45, 0.72, -0.28, 0.52],
        [0.45, 1.0, 0.21, 0.12, 0.38],
        [0.72, 0.21, 1.0, -0.65, 0.61],
        [-0.28, 0.12, -0.65, 1.0, -0.48],
        [0.52, 0.38, 0.61, -0.48, 1.0],
    ],
}


def get_stock_by_ticker(ticker: str) -> dict:
    for stock in PSX_STOCKS:
        if stock["ticker"] == ticker:
            return stock
    return PSX_STOCKS[0]


def generate_stock_history(ticker: str, seed: int = 42) -> list[dict]:
    """Generate 50-day historical data with missing value and outlier demonstrations."""
    rng = random.Random(seed)
    stock = get_stock_by_ticker(ticker)
    base_price = stock["price"] * 0.9
    base_vol = stock["volume"] / 50
    history = []
    start_date = date(2026, 4, 10)

    for i in range(50):
        d = start_date + timedelta(days=i)
        date_str = d.strftime("%b %d")

        change_pct = (rng.random() - 0.48) * 0.03
        if stock["marketTrendFactor"] == "Bullish":
            change_pct += 0.005
        elif stock["marketTrendFactor"] == "Bearish":
            change_pct -= 0.005

        open_price = base_price * (1 + change_pct * 0.2)
        close_price = base_price * (1 + change_pct)

        if i == 24:
            close_price = base_price * 1.35

        is_missing = i == 11
        high_price = max(open_price, close_price) * (1 + rng.random() * 0.012)
        low_price = min(open_price, close_price) * (1 - rng.random() * 0.012)
        vol = base_vol * (0.6 + rng.random() * 0.8)

        if i == 24:
            vol *= 4.2
            high_price = close_price * 1.05

        history.append({
            "date": date_str,
            "open": round(open_price, 2),
            "high": round(high_price, 2),
            "low": round(low_price, 2),
            "close": float("nan") if is_missing else round(close_price, 2),
            "volume": round(vol),
            "dividend": round(stock["price"] * 0.015, 2) if i % 15 == 0 else 0,
            "sma20": None,
            "sma50": None,
        })

        if not is_missing:
            base_price = close_price
        else:
            base_price = open_price

    for i, row in enumerate(history):
        if i >= 4:
            vals = [history[j]["close"] for j in range(i - 4, i + 1) if not math.isnan(history[j]["close"])]
            row["sma20"] = round(sum(vals) / len(vals), 2) if vals else None
        if i >= 9:
            vals = [history[j]["close"] for j in range(i - 9, i + 1) if not math.isnan(history[j]["close"])]
            row["sma50"] = round(sum(vals) / len(vals), 2) if vals else None

    return history


def clean_stock_history(
    raw_history: list[dict],
    method: Literal["Interpolation", "ForwardFill", "None"] = "Interpolation",
) -> list[dict]:
    history = [dict(h) for h in raw_history]
    if method == "None":
        return history

    for i, row in enumerate(history):
        if math.isnan(row["close"]):
            if method == "ForwardFill":
                prev_valid = i - 1
                while prev_valid >= 0 and math.isnan(history[prev_valid]["close"]):
                    prev_valid -= 1
                row["close"] = history[prev_valid]["close"] if prev_valid >= 0 else row["open"]
            else:
                prev_valid = i - 1
                while prev_valid >= 0 and math.isnan(history[prev_valid]["close"]):
                    prev_valid -= 1
                next_valid = i + 1
                while next_valid < len(history) and math.isnan(history[next_valid]["close"]):
                    next_valid += 1
                prev_price = history[prev_valid]["close"] if prev_valid >= 0 else row["open"]
                next_price = history[next_valid]["close"] if next_valid < len(history) else row["open"]
                denom = next_valid - prev_valid
                if denom > 0:
                    row["close"] = round(
                        prev_price + ((i - prev_valid) * (next_price - prev_price) / denom), 2
                    )
                else:
                    row["close"] = prev_price

    for i, row in enumerate(history):
        if i >= 4:
            row["sma20"] = round(sum(history[j]["close"] for j in range(i - 4, i + 1)) / 5, 2)
        if i >= 9:
            row["sma50"] = round(sum(history[j]["close"] for j in range(i - 9, i + 1)) / 10, 2)

    return history


def detect_outliers(history: list[dict]) -> dict:
    valid_closes = sorted(h["close"] for h in history if not math.isnan(h["close"]))
    if not valid_closes:
        return {"lowerBound": 0, "upperBound": 0, "outlierIndices": [], "q1": 0, "q3": 0}

    q1_idx = int(len(valid_closes) * 0.25)
    q3_idx = int(len(valid_closes) * 0.75)
    q1 = valid_closes[q1_idx]
    q3 = valid_closes[q3_idx]
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outlier_indices = [
        idx for idx, h in enumerate(history)
        if not math.isnan(h["close"]) and (h["close"] < lower_bound or h["close"] > upper_bound)
    ]

    return {
        "lowerBound": lower_bound,
        "upperBound": upper_bound,
        "outlierIndices": outlier_indices,
        "q1": q1,
        "q3": q3,
    }


def calculate_stats(raw_history: list[dict]) -> dict:
    closes = [h["close"] for h in raw_history if not math.isnan(h["close"])]
    missing_count = sum(1 for h in raw_history if math.isnan(h["close"]))

    if not closes:
        return {"mean": 0, "median": 0, "stdDev": 0, "min": 0, "max": 0, "missingCount": missing_count}

    mean = sum(closes) / len(closes)
    sorted_closes = sorted(closes)
    median = sorted_closes[len(sorted_closes) // 2]
    std_dev = math.sqrt(sum((c - mean) ** 2 for c in closes) / len(closes))

    return {
        "mean": round(mean, 2),
        "median": round(median, 2),
        "stdDev": round(std_dev, 2),
        "min": min(closes),
        "max": max(closes),
        "missingCount": missing_count,
    }


def stocks_to_dataframe() -> pd.DataFrame:
    return pd.DataFrame(PSX_STOCKS)
