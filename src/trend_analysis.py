def analyze_trend(df):
    df['Rolling'] = df['Temperature'].rolling(12).mean()
    print("Trend calculated")