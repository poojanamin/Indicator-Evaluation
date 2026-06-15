import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from util import get_data
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

def author():
    return 'pamin33'

def calculate_bollinger_bands(prices, window=20):
    rm = prices.rolling(window=window).mean()
    rstd = prices.rolling(window=window).std()
    upper_band = rm + 2 * rstd
    lower_band = rm - 2 * rstd
    bb_value = (prices - rm) / (2 * rstd)
    return upper_band, lower_band, bb_value

def calculate_macd(prices, n_fast=12, n_slow=26):
    ema_fast = prices.ewm(span=n_fast, min_periods=n_slow, adjust=False).mean()
    ema_slow = prices.ewm(span=n_slow, min_periods=n_slow, adjust=False).mean()
    macd = ema_fast - ema_slow
    signal = macd.ewm(span=9, min_periods=9, adjust=False).mean()
    return macd, signal

def calculate_rsi(prices, window=14):
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).fillna(0)
    loss = (-delta.where(delta < 0, 0)).fillna(0)
    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def calculate_stochastic_oscillator(prices, high, low, k_window=14, d_window=3):
    lowest_low = low.rolling(window=k_window).min()
    highest_high = high.rolling(window=k_window).max()
    k_percent = 100 * ((prices - lowest_low) / (highest_high - lowest_low))
    d_percent = k_percent.rolling(window=d_window).mean()
    return k_percent, d_percent

def calculate_cci(prices, high, low, window=20):
    tp = (high + low + prices) / 3
    tp_sma = tp.rolling(window=window).mean()
    mad = lambda x: np.fabs(x - x.mean()).mean()
    tp_mad = tp.rolling(window=window).apply(mad, raw=True)
    cci = (tp - tp_sma) / (0.015 * tp_mad)
    return cci

def main():
    script_dir = os.path.abspath("/Users/poojaamin/Documents/ML4T_2023Fall/data")
    plt_dir = os.path.abspath("/Users/poojaamin/Documents/ML4T_2023Fall/indicator_evaluation")

    symbol = 'JPM'
    dates = pd.date_range('2008-01-01', '2009-12-31')
    file_path = os.path.join(script_dir, f"{symbol}.csv")

    if not os.path.isfile(file_path):
        print(f"Error: The file {file_path} does not exist.")
        return

    df = pd.read_csv(file_path, index_col='Date', parse_dates=True)
    df = df.reindex(dates)
    df.fillna(method="ffill", inplace=True)
    df.fillna(method="bfill", inplace=True)

    try:
        prices = df['Adj Close']
        high = df['High']
        low = df['Low']
    except KeyError as e:
        print(f"Column not found in the DataFrame: {e}")
        print(f"DataFrame columns: {df.columns}")
        return

    upper_band, lower_band, bb_value = calculate_bollinger_bands(prices)
    macd, signal = calculate_macd(prices)
    rsi = calculate_rsi(prices)
    k_percent, d_percent = calculate_stochastic_oscillator(prices, high, low)
    cci = calculate_cci(prices, high, low)

    plt.figure()
    plt.plot(prices.index, prices, label='Prices')
    plt.plot(prices.index, upper_band, label='Upper Band')
    plt.plot(prices.index, lower_band, label='Lower Band')
    plt.title(f'{symbol} Bollinger Bands')
    plt.legend()
    plt.savefig(os.path.join(plt_dir, f"{symbol}_bollinger_bands.png"))
    plt.close()

    plt.figure()
    plt.plot(prices.index, macd, label='MACD')
    plt.plot(prices.index, signal, label='Signal Line')
    plt.title(f'{symbol} MACD')
    plt.legend()
    plt.savefig(os.path.join(plt_dir, f"{symbol}_macd.png"))
    plt.close()

    plt.figure()
    plt.plot(prices.index, rsi, label='RSI')
    plt.title(f'{symbol} RSI')
    plt.legend()
    plt.savefig(os.path.join(plt_dir, f"{symbol}_rsi.png"))
    plt.close()

    plt.figure()
    plt.plot(prices.index, k_percent, label='%K')
    plt.plot(prices.index, d_percent, label='%D')
    plt.title(f'{symbol} Stochastic Oscillator')
    plt.legend()
    plt.savefig(os.path.join(plt_dir, f"{symbol}_stochastic_oscillator.png"))
    plt.close()

    plt.figure()
    plt.plot(prices.index, cci, label='CCI')
    plt.title(f'{symbol} Commodity Channel Index (CCI)')
    plt.legend()
    plt.savefig(os.path.join(plt_dir, f"{symbol}_cci.png"))
    plt.close()

if __name__ == "__main__":
    main()
