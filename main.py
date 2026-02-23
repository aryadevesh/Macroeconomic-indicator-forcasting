from data_loader import load_data
from preprocessing import clean_data, scale_features
from train import train_model
from evaluate import evaluate
import numpy as np

def main():
    df = load_data("data.csv")   # your dataset file

    df = clean_data(df)

    scaled_data, scaler = scale_features(df)

    series = scaled_data[:, 0]

    model = train_model(series)

    forecast = model.forecast(steps=10)

    actual = series[-10:]

    rmse = evaluate(actual, forecast)

    print("Forecasted Values:", forecast)
    print("RMSE:", rmse)

if __name__ == "__main__":
    main()