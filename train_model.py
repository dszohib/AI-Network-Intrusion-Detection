import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier


def train():

    df = pd.read_csv("data/features.csv")

    X = df.drop("label", axis=1)

    y = df["label"]

    X_train,X_test,y_train,y_test = train_test_split(
        X,y,test_size=0.2,random_state=42
    )

    model = XGBClassifier()

    model.fit(X_train,y_train)

    preds = model.predict(X_test)

    acc = accuracy_score(y_test,preds)

    joblib.dump(model,"models/intrusion_model.pkl")

    print("Model trained")
    print("Accuracy:",acc)


if __name__ == "__main__":
    train()