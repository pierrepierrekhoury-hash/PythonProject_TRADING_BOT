import MetaTrader5 as mt5
import pandas as pd


def get_data(symbol, timeframe, n=500):

    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, n)

    if rates is None:
        print("❌ No Data")
        return None

    df = pd.DataFrame(rates)

    df['time'] = pd.to_datetime(df['time'], unit='s')

    return df