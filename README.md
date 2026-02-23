# Macroeconomic Indicator Forecasting

A small Python project for preparing data, training a time series forecasting model, and evaluating forecasts for macroeconomic indicators.

## Overview

This repository contains a lightweight pipeline that loads a CSV dataset, performs basic cleaning and scaling, trains a forecasting model, and evaluates predictions using RMSE.

## Features

- Data loading and preprocessing
- Feature scaling
- Time series model training and forecasting
- Simple evaluation with RMSE

## Requirements

- Python 3.8+
- pip

Recommended: create and use a virtual environment.

## Installation

1. Clone the repository:

   git clone <repository-url>
   cd macroeconomic_indicator_forcasting

2. Create a virtual environment and activate it:

   python -m venv venv
   source venv/bin/activate  # macOS / Linux
   venv\Scripts\activate     # Windows

3. Install dependencies (if a requirements.txt is provided):

   pip install -r requirements.txt

## Usage

Place your dataset as `data.csv` in the project root or update the path in `main.py`.

Run the pipeline:

   python main.py

The script will load and preprocess data, train a model, produce a 10-step forecast, and print the RMSE.

## Project structure

- main.py              - Entry point that runs the pipeline
- data_loader.py       - Data loading utilities
- preprocessing.py     - Cleaning and scaling routines
- train.py             - Model training and forecasting
- evaluate.py          - Evaluation metrics (RMSE)
- data.csv             - Example dataset (expected)

## Data

The pipeline expects a tabular CSV file with one or more columns representing time-ordered indicators. Adjust preprocessing and feature selection in `preprocessing.py` to match your dataset.

## Model & Evaluation

The training module is intended to wrap a time series forecasting model. Forecasts are evaluated against holdout actuals using Root Mean Squared Error (RMSE).

## Contributing

Contributions are welcome. Please open issues or pull requests with a clear description of changes.

## License

This project is provided under the MIT License or as otherwise specified in the repository.
