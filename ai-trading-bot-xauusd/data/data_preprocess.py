import pandas as pd
import numpy as np

def preprocess(df):
    # tambahkan indikator teknikal dasar
    df["MA_20"] = df["close"].rolling(20).mean()
    df["MA_50"] = df["close"].rolling(50).mean()
    df["RSI"] = compute_rsi(df["close"], 14)
    df = df.dropna()
    return df

def compute_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))
