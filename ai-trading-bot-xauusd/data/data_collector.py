import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime, timedelta
import json

def collect_data():
    with open("config.json") as f:
        cfg = json.load(f)

    symbol = cfg["symbol"]
    timeframe = getattr(mt5, f"TIMEFRAME_{cfg['timeframe']}")
    limit = cfg["data_limit"]

    mt5.initialize()
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, limit)
    mt5.shutdown()

    df = pd.DataFrame(rates)
    df["time"] = pd.to_datetime(df["time"], unit="s")
    df.set_index("time", inplace=True)
    return df
