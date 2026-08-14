from pathlib import Path
from typing import Optional

import pandas as pd

import backtrader as bt
import yfinance as yf

def main():

    # load cerebro engine
    cerebro = bt.Cerebro()

    # set up data feed
    df = yf.download("AAPL", start="2020-01-01", end="2021-01-01")

    # yfinance >= 0.2.31 returns MultiIndex columns like ('Close', 'AAPL')
    # backtrader's PandasData expects flat string columns, so flatten them.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    data = bt.feeds.PandasData(dataname=df)
    cerebro.adddata(data)

    # set cash
    cerebro.broker.setcash(100000.0)

    # run the strategy
    print(f"Starting Portfolio Value: {cerebro.broker.getvalue():.2f}")
    cerebro.run()
    print(f"Final Portfolio Value: {cerebro.broker.getvalue():.2f}")


if __name__ == "__main__":
    main()
