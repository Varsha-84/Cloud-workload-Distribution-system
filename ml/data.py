import pandas as pd


def load_workload_data(file_path):
    return pd.read_csv(file_path)


def get_request_series(df):

    df = df.dropna()
    return df["requests"].tolist()