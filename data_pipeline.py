import pandas as pd


def clean_data():

    df = pd.read_csv("data/UNSW_NB15_sample.csv")

    df = df.drop_duplicates()

    df = df.fillna(0)

    df = pd.get_dummies(df, columns=["proto","service","state"])

    df.to_csv("data/clean_network_data.csv", index=False)

    print("Dataset cleaned and encoded")


if __name__ == "__main__":
    clean_data()