import pandas as pd
import numpy as np

def backtest(df, model, scaler):
    X = scaler.transform(df[["open","high","low","close","tick_volume","MA_20","MA_50","RSI"]])
    preds = model.predict(X)
    actions = np.argmax(preds, axis=1)

    profit = 0
    for i in range(1, len(actions)):
        if actions[i-1] == 2:  # BUY
            profit += df["close"].iloc[i] - df["open"].iloc[i]
        elif actions[i-1] == 0:  # SELL
            profit += df["open"].iloc[i] - df["close"].iloc[i]
    return profit
