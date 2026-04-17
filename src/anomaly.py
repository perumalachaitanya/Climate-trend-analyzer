def detect_anomalies(df):
    mean = df['Temperature'].mean()
    std = df['Temperature'].std()

    df['Anomaly'] = df['Temperature'].apply(
        lambda x: 1 if abs(x - mean) > 2*std else 0
    )

    print("Anomalies detected")