import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/raw/climate_data.csv")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Sort data
df = df.sort_values('Date')

# ----------- GRAPH 1: Temperature Trend -----------

plt.figure()
plt.plot(df['Date'], df['Temperature'])
plt.title("Temperature Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.savefig("outputs/graphs/temp_trend.png")
plt.show()

# ----------- GRAPH 2: Rolling Average -----------

df['Rolling'] = df['Temperature'].rolling(12).mean()

plt.figure()
plt.plot(df['Date'], df['Temperature'], label="Original")
plt.plot(df['Date'], df['Rolling'], label="Smoothed")
plt.legend()
plt.title("Temperature Trend with Rolling Average")
plt.savefig("outputs/graphs/rolling.png")
plt.show()

# ----------- ANOMALY DETECTION -----------

mean = df['Temperature'].mean()
std = df['Temperature'].std()

df['Anomaly'] = df['Temperature'].apply(
    lambda x: 1 if abs(x - mean) > 2*std else 0
)

print("Anomalies found:")
print(df[df['Anomaly'] == 1].head())

# ----------- FORECASTING -----------

from sklearn.linear_model import LinearRegression
import numpy as np

# Extract year from date
df['Year'] = df['Date'].dt.year

# Prepare data
X = df[['Year']]
y = df['Temperature']

# Train model
model = LinearRegression()
model.fit(X, y)

# Future years
future_years = np.array([[2025], [2026], [2027], [2028], [2029]])

# Predict
predictions = model.predict(future_years)

# Print results
print("\nFuture Temperature Predictions:")
for year, temp in zip(future_years, predictions):
    print(f"{year[0]} → {temp:.2f}")

# ----------- FORECAST GRAPH -----------

plt.figure()

# Original data
plt.plot(df['Year'], df['Temperature'], label="Historical")

# Future predictions
plt.plot(future_years, predictions, marker='o', linestyle='dashed', label="Forecast")

plt.title("Temperature Forecast")
plt.xlabel("Year")
plt.ylabel("Temperature")
plt.legend()

plt.savefig("outputs/graphs/forecast.png")
plt.show()