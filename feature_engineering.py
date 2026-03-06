import pandas as pd


def create_features():

    df = pd.read_csv("data/clean_network_data.csv")

    df["traffic_volume"] = df["sbytes"] + df["dbytes"]

    df["packet_ratio"] = df["spkts"] / (df["dpkts"] + 1)

    df["ttl_gap"] = abs(df["sttl"] - df["dttl"])

    df.to_csv("data/features.csv", index=False)

    print("Features engineered")


if __name__ == "__main__":
    create_features()