import backtrader as bt


class PrintCloseStrategy(bt.Strategy):
    """Print each bar's date and closing price without placing orders."""

    def __init__(self):
        self.dataclose = self.data.close

    def next(self):
        current_date = self.data.datetime.date(0)
        print(f"{current_date.isoformat()} - Close: {self.dataclose[0]:.2f}")
