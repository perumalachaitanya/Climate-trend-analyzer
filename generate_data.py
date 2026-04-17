import pandas as pd
import numpy as np

# Create date range
dates = pd.date_range(start="2000-01-01", periods=300)

# Simulate temperature data (trend + seasonality + noise)
temp = 20 + np.sin(np.arange(300)/12) + np.random.normal(0,1,300)

# Create dataframe
df = pd.DataFrame({
    "Date": dates,
    "Temperature": temp
})

# Save dataset
df.to_csv("data/raw/climate_data.csv", index=False)

print("Dataset created successfully!")