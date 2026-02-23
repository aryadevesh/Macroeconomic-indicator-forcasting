import pandas as pd

def load_data(filepath):
    """
    Load macroeconomic dataset
    """
    df = pd.read_csv(filepath)
    return df