from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error
import numpy as np

def train_arima(data, order=(5,1,0)):
    model = ARIMA(data, order=order)
    model_fit = model.fit()
    return model_fit

def evaluate_model(actual, predicted):
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    return rmse