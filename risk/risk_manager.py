# =========================
# حساب حجم اللوت
# =========================

def calculate_lot(balance, risk_percent=0.01, stop_loss_pips=100):

    risk_amount = balance * risk_percent

    lot = risk_amount / stop_loss_pips

    return round(lot, 2)


# =========================
# حماية من الانهيار
# =========================

def check_drawdown(balance, equity, max_drawdown=0.2):

    drawdown = (balance - equity) / balance

    if drawdown >= max_drawdown:
        return False

    return True


# =========================
# الحد الأقصى للصفقات
# =========================

def max_open_trades(current_trades, max_trades=3):

    if current_trades >= max_trades:
        return False

    return True