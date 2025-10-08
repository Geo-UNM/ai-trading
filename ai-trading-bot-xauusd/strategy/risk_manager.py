import json

def calculate_risk(balance):
    with open("config.json") as f:
        cfg = json.load(f)

    risk_percent = cfg["risk_percent"]
    lot = cfg["lot"]

    risk_amount = balance * (risk_percent / 100)
    return lot, risk_amount
