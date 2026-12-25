import joblib
import pandas as pd


def load_bundle():
    return joblib.load("model/salary_model.pkl")


def inference(data):
    bundle = load_bundle()
    df = pd.DataFrame([data])
    prediction = bundle["pipeline"].predict(df)
    return float(prediction[0])
