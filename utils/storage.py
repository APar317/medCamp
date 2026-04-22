import pandas as pd
import os

PRESCRIPTION_FILE = "data/prescriptions.csv"
LAB_FILE = "data/lab_tests.csv"


def load_data(file):
    if os.path.exists(file):
        return pd.read_csv(file)
    else:
        return pd.DataFrame()


def save_data(file, df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(file, index=False)