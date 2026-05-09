# =========================
# Trend Strategy
# =========================

def trend_strategy(df):

    df['ma_fast'] = df['close'].rolling(20).mean()
    df['ma_slow'] = df['close'].rolling(50).mean()

    if df['ma_fast'].iloc[-1] > df['ma_slow'].iloc[-1]:
        return "buy"

    elif df['ma_fast'].iloc[-1] < df['ma_slow'].iloc[-1]:
        return "sell"

    return None


# =========================
# RSI Strategy
# =========================

def rsi_strategy(df):

    delta = df['close'].diff()

    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()

    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))

    if rsi.iloc[-1] < 30:
        return "buy"

    elif rsi.iloc[-1] > 70:
        return "sell"

    return None


# =========================
# Breakout Strategy
# =========================

def breakout_strategy(df):

    high = df['high'].rolling(20).max().iloc[-2]
    low = df['low'].rolling(20).min().iloc[-2]

    current = df['close'].iloc[-1]

    if current > high:
        return "buy"

    elif current < low:
        return "sell"

    return None