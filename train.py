from models import train_arima

def train_model(series):
    model = train_arima(series)
    return model