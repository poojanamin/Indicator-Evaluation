import pandas as pd
from util import get_data
def simulate_trades(start_val, trades, symbol, start_date, end_date):
    dates = pd.date_range(start_date, end_date)
    prices = get_data([symbol], dates)
    prices.fillna(method="ffill", inplace=True)
    prices.fillna(method="bfill", inplace=True)

    portvals = start_val + (trades * prices[symbol]).cumsum()
    return portvals


def author():
    return 'pamin33'
