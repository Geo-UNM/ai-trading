import numpy as np
import tensorflow as tf
import joblib

def generate_signal(df, model_path="ai_model/model_rl.h5"):
    model = tf.keras.models.load_model(model_path)
    scaler = joblib.load("ai_model/scaler.pkl")
    X = df[["open", "high", "low", "close", "tick_volume", "MA_20", "MA_50", "RSI"]].iloc[-1:]
    X_scaled = scaler.transform(X)
    pred = model.predict(X_scaled)[0]
    signal = np.argmax(pred)
    labels = ["SELL", "HOLD", "BUY"]
    return labels[signal], pred
