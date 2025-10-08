from data.data_collector import collect_data
from data.data_preprocess import preprocess
from strategy.signal_generator import generate_signal
from strategy.risk_manager import calculate_risk
from execution.trader import execute_trade

def main():
    df = collect_data()
    df = preprocess(df)
    signal, prob = generate_signal(df)
    print(f"AI Signal: {signal} | Confidence: {prob}")

    lot, risk = calculate_risk(balance=20)
    print(f"Lot: {lot}, Risk Amount: ${risk:.2f}")

    if signal != "HOLD":
        result = execute_trade(signal)
        print("Trade executed:", result)

if __name__ == "__main__":
    main()
