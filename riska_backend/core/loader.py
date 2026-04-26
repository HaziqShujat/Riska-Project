# core/loader.py

from matplotlib.style import use
import pandas as pd


def load_data(path):
#    here we load the data from the main
#    file the data is comming from the raw folder 
#    and we will save it in the processed folder after cleaning and validating
# this is the tomcl data that we will use for our analysis
    TOMCL = pd.read_csv(path)
   
    print("✅ Data loaded successfully")
    print("Shape:", TOMCL.shape)

    return TOMCL