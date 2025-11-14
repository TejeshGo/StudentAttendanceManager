import pandas as pd

def load_data(file):
    """Load CSV or Excel file into DataFrame"""
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    elif file.name.endswith(".xlsx"):
        df = pd.read_excel(file, engine="openpyxl")
    else:
        raise ValueError("Unsupported file format! Use .csv or .xlsx")

    return df

