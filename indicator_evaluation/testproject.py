import pandas as pd
import matplotlib.pyplot as plt
import TheoreticallyOptimalStrategy as tos
import marketsimcode as msc
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

def main():
    symbol = "JPM"
    sv = 100000
    sd = "2008-01-01"
    ed = "2009-12-31"

    trades = tos.testPolicy(symbol=symbol, sd=sd, ed=ed, sv=sv)

    portvals = msc.simulate_trades(start_val=sv, trades=trades[symbol], symbol=symbol, start_date=sd, end_date=ed)

    plt.figure(figsize=(14, 7))
    plt.plot(portvals, label='Portfolio Value')
    plt.title('Portfolio Performance')
    plt.xlabel('Date')
    plt.ylabel('Portfolio Value')
    plt.legend()
    plt.grid(True)
    plt.savefig('portfolio_performance.png')


if __name__ == "__main__":
    main()


def author():
    return 'pamin33'
