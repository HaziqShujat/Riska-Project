import pandas as pd


def detect_missing_dates(df):
    
     df['Date'] = pd.to_datetime(df['Date'])
     df = df.sort_values(by='Date').reset_index(drop=True)
     df = df.set_index('Date')
     fullrange = pd.date_range(start=df.index.min(), end=df.index.max(), freq='B')  # Business days
     missing_dates = fullrange.difference(df.index)
     
     print("✅ Missing dates detected")
     print("Missing dates:", missing_dates)
     
     return missing_dates  
     

  
def Show_missing_dates(missing_dates):
    if missing_dates.empty:
        print("No missing dates detected.")
    else:
        print("Missing dates:")
        for date in missing_dates:
            print(date.strftime('%Y-%m-%d'))