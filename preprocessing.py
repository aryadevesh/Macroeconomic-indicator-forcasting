import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def clean_data(df):
    # Drop missing values
    df = df.dropna()
    return df

def scale_features(df):
    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(df)
    return scaled, scaler