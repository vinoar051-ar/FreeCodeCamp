import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file

    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot

    plt.scatter(x=df['Year'], y=df['CSIRO Adjusted Sea Level'])


    # Create first line of best fit
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']

    result = linregress(x, y)
    slope = result.slope
    intercept = result.intercept

    min_year = df['Year'].min()

    years = np.arange(min_year,2051)

    plt.plot(years, slope* years + intercept)

    # Create second line of best fit

    df_2000 = df[df['Year']>=2000]

    x = df_2000['Year']
    y = df_2000['CSIRO Adjusted Sea Level']
    
    result = linregress(x, y)
    slope2 = result.slope
    intercept2 = result.intercept
    
    min_year2 = df_2000['Year'].min()
    
    years2 = np.arange(min_year2,2051)
    
    plt.plot(years2, slope2* years2 + intercept2)


    # Add labels and title

    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()