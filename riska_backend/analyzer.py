# analyzer.py
from tabulate import tabulate
from core.loader import load_data
from core.validator import ( detect_missing_dates, Show_missing_dates )
# from core.cleaner import clean_data
from core.cleaner import (
    clean_data,
    convert_date,
    convert_volume,
    convert_change,
    # convert_prices,
    # remove_duplicates
)
# from core.validator import validate_ohlc
# from features.liquidity import calculate_illiquidity, classify_liquidity
# from visuals.plot_liquidity import plot_liquidity


def run_pipeline():
    """
    Main pipeline:
    Load → Clean → Validate → Analyze → Save
    """

    # Step 1: Load
    TOMCL = load_data("data/raw/TOMCL.csv")
    
    print("After load:", type(TOMCL))

    TOMCL = clean_data(TOMCL)
    print("After clean:", type(TOMCL))

    TOMCL = convert_date(TOMCL) 
    print("After date:", type(TOMCL))

    TOMCL = convert_volume(TOMCL)
    print("After volume:", type(TOMCL))

    # Step 2: Clean (unpack the list)
    TOMCL = clean_data(TOMCL)
    TOMCL = convert_date(TOMCL)
    TOMCL = convert_volume(TOMCL)
    TOMCL = convert_change(TOMCL)
    missing_dates = detect_missing_dates(TOMCL)
    Show_missing_dates(missing_dates)
    print("\n✅ Data cleaning and validation complete. Ready for analysis.")
    # print("Missing dates:", missing_dates)
    print("Data types after cleaning:")
    
    print(tabulate(TOMCL.head().values, headers=list(TOMCL.columns), tablefmt='psql'))  # type: ignore # Display first few rows for verification
    # print(df.head())
    # print(df.dtypes)
    # missing days and dates
   
    
    # Use the renamed version (this has the new column names)
    # TOMCL = TOMCL_renamed
    
    # Print to verify column names changed
    # print("\n✅ After cleaning and renaming:")
    # print("Columns:", TOMCL.columns.tolist())
    # print(TOMCL.head())

    # # Step 3: Validate
    # df = validate_ohlc(df)

    # # Step 4: Feature Engineering
    # df = calculate_illiquidity(df)

    # # Step 5: Classification
    # liquidity_status = classify_liquidity(df)

    # # Step 6: Save cleaned data
    # df.to_csv("data/processed/TOMCL_clean.csv", index=False)

    # # Step 7: Visualization
    # plot_liquidity(df)

    # Final Output
    # print("📊 Liquidity Status:", liquidity_status)


if __name__ == "__main__":
    run_pipeline()