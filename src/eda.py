import matplotlib.pyplot as plt

def perform_eda(df):
    plt.plot(df['Date'], df['Temperature'])
    plt.title("Temperature Trend")
    plt.savefig("outputs/graphs/temp_trend.png")
    plt.show()