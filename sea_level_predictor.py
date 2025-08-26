import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data from file
    df = pd.read_csv('../data/epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])


    # Create first line of best fit
    # Calculate slope and intercept for all data
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = np.arange(df['Year'].min(), 2051) # Create years from earlier to 2050
    
    # Calculate predicted sea levels for these years
    pred_all_sea_level = res_all.slope * years_extended + res_all.intercept

    plt.plot(years_extended, pred_all_sea_level)
    

    # Create second line of best fit
    #Filter only data from 2000 onwards
    df_recent = df[df['Year'] >= 2000]

    # Calculate slope and intercept for this recent data
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = np.arange(2000, 2051)
    
    pred_recent_sea_level = res_recent.slope * years_recent + res_recent.intercept
    plt.plot(years_recent, pred_recent_sea_level)


    # Add labels and title
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.legend()
    plt.grid(True)

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()