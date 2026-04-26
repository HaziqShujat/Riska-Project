# core/cleaner.py

import pandas as pd

pd.set_option('display.float_format', '{:.0f}'.format)

def clean_data(df):
    """
    Basic cleaning:
    - Drop missing values
    - Rename columns
    """

    df = df.dropna()

    df = df.rename(columns={
        "Price": "Close",
        "Vol.": "Volume",
        "Change %": "Change"
    })

    print("✅ Columns cleaned")

    return df


def convert_date(df):
    
    # Convert Date column to datetime and sort
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(by='Date').reset_index(drop=True)

    print("✅ Date converted")

    return df



def convert_volume(df):
    """
    Convert Volume column from string → numeric
    """

    def parse_volume(v):
        if isinstance(v, str):
            v = v.replace(",", "")

            if "M" in v:
                return float(v.replace("M", "")) * 1_000_000
            elif "K" in v:
                return float(v.replace("K", "")) * 1_000
            elif "B" in v:
                return float(v.replace("B", "")) * 1_000_000_000
            else:
                return float(v)

        return float(v)

    df['Volume'] = df['Volume'].apply(parse_volume)

    print("✅ Volume converted")
    print(df['Volume'].describe())

    return df

def convert_change(df):
    """
    Convert Change % → float
    """

    df['Change'] = df['Change'].str.replace('%', '').astype(float)

    print("✅ Change converted")

    return df