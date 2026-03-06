import joblib
import pandas as pd

model = joblib.load("models/intrusion_model.pkl")

def detect_intrusion(data):

    df = pd.DataFrame([data])

    pred = model.predict(df)[0]

    prob = model.predict_proba(df)[0][1]

    return pred, prob