import MetaTrader5 as mt5
import json

def execute_trade(signal):
    with open("config.json") as f:
        cfg = json.load(f)

    symbol = cfg["symbol"]
    lot = cfg["lot"]
    sl_pips = cfg["stop_loss_pips"]
    tp_pips = cfg["take_profit_pips"]

    mt5.initialize()
    symbol_info = mt5.symbol_info(symbol)
    if symbol_info is None:
        print(f"Symbol {symbol} not found.")
        return

    price = mt5.symbol_info_tick(symbol).ask if signal == "BUY" else mt5.symbol_info_tick(symbol).bid
    point = symbol_info.point

    sl = price - sl_pips * point if signal == "BUY" else price + sl_pips * point
    tp = price + tp_pips * point if signal == "BUY" else price - tp_pips * point

    order_type = mt5.ORDER_BUY if signal == "BUY" else mt5.ORDER_SELL
    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": order_type,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 234000,
        "comment": "AI-BOT",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC
    }

    result = mt5.order_send(request)
    mt5.shutdown()
    return result
