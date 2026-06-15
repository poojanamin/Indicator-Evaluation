import pandas as pd
from util import get_data

def testPolicy(symbol="JPM", sd="2008-01-01", ed="2009-12-31", sv=100000):
    dates = pd.date_range(sd, ed)
    prices = get_data([symbol], dates)[symbol]
    trades = pd.DataFrame(index=prices.index, data=0, columns=[symbol])

    for i in range(len(prices) - 1):
        if prices[i + 1] > prices[i]:
            trades[symbol].iloc[i] = 1000
        elif prices[i + 1] < prices[i]:
            trades[symbol].iloc[i] = -1000
    return trades


def author():
    return 'pamin33'
