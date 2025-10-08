import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
from tensorflow.keras.utils import to_categorical
from .model import create_model
import joblib

def train_model(df):
    features = ["open", "high", "low", "close", "tick_volume", "MA_20", "MA_50", "RSI"]
    df["target"] = np.where(df["MA_20"] > df["MA_50"], 2, np.where(df["MA_20"] < df["MA_50"], 0, 1))

    X = df[features]
    y = df["target"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    joblib.dump(scaler, "ai_model/scaler.pkl")

    y_enc = to_categorical(y, num_classes=3)

    model = create_model((X_scaled.shape[1],))
    model.fit(X_scaled, y_enc, epochs=20, batch_size=32, verbose=1)
    model.save("ai_model/model_rl.h5")
