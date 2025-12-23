# Week 7 - Sales Data Analysis using Pandas
# Author: Shrey Aman

import pandas as pd

def load_data(file):
    return pd.read_csv(file)

def analyze_sales(df):
    summary = {
        "Total Sales": df['Sales'].sum(),
        "Average Sales": df['Sales'].mean(),
        "Max Sale": df['Sales'].max(),
        "Min Sale": df['Sales'].min()
    }
    return summary

def main():
    df = load_data("sales_data.csv")
    summary = analyze_sales(df)
    print("Sales Summary")
    for k, v in summary.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
