from sklearn.linear_model import LinearRegression
import numpy as np

def forecast(df):
    df['Year'] = df['Date'].dt.year

    X = df[['Year']]
    y = df['Temperature']

    model = LinearRegression()
    model.fit(X, y)

    future_years = np.array([[2025],[2026],[2027]])
    preds = model.predict(future_years)

    print("Forecast:", preds)