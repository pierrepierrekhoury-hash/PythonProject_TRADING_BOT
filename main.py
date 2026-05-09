import MetaTrader5 as mt5

# =========================
# Imports
# =========================

from config import SYMBOL, TIMEFRAME

from data.data_engine import get_data

from strategy.strategies import (
    trend_strategy,
    rsi_strategy,
    breakout_strategy
)

from risk.risk_manager import (
    calculate_lot,
    check_drawdown,
    max_open_trades
)

from utils.helpers import (
    log,
    market_open
)

# =========================
# تشغيل MT5
# =========================

if not mt5.initialize():

    print("❌ فشل الاتصال بـ MT5")
    quit()

log("✅ Connected To MT5")

# =========================
# التحقق من السوق
# =========================

if not market_open():

    log("❌ السوق مغلق")
    quit()

log("✅ Market Open")

# =========================
# معلومات الحساب
# =========================

account = mt5.account_info()

balance = account.balance
equity = account.equity

log(f"Balance: {balance}")
log(f"Equity: {equity}")

# =========================
# إدارة المخاطر
# =========================

if not check_drawdown(balance, equity):

    log("❌ Max Drawdown Reached")
    quit()

positions = mt5.positions_get()

if positions is None:
    positions_count = 0
else:
    positions_count = len(positions)

if not max_open_trades(positions_count):

    log("❌ Max Open Trades Reached")
    quit()

# =========================
# جلب البيانات
# =========================

df = get_data(SYMBOL, TIMEFRAME)

if df is None:

    log("❌ No Data")
    quit()

log("✅ Data Loaded")

# =========================
# تشغيل الاستراتيجيات
# =========================

trend_signal = trend_strategy(df)

rsi_signal = rsi_strategy(df)

breakout_signal = breakout_strategy(df)

# =========================
# عرض الإشارات
# =========================

log(f"Trend Signal: {trend_signal}")

log(f"RSI Signal: {rsi_signal}")

log(f"Breakout Signal: {breakout_signal}")

# =========================
# حساب اللوت
# =========================

lot = calculate_lot(balance)

log(f"Lot Size: {lot}")

# =========================
# القرار النهائي
# =========================

signals = [
    trend_signal,
    rsi_signal,
    breakout_signal
]

buy_count = signals.count("buy")
sell_count = signals.count("sell")

if buy_count >= 2:

    final_signal = "BUY"

elif sell_count >= 2:

    final_signal = "SELL"

else:

    final_signal = "NO TRADE"

log(f"Final Signal: {final_signal}")

# =========================
# إنهاء MT5
# =========================

mt5.shutdown()