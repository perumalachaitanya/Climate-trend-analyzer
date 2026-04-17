from src.data_loader import load_data
from src.preprocessing import clean_data
from src.eda import perform_eda
from src.trend_analysis import analyze_trend
from src.anomaly import detect_anomalies
from src.forecasting import forecast

def main():
    df = load_data("data/raw/climate_data.csv")
    df = clean_data(df)

    perform_eda(df)
    analyze_trend(df)
    detect_anomalies(df)
    forecast(df)

if __name__ == "__main__":
    main()