from datetime import datetime


# =========================
# طباعة وقت النظام
# =========================

def log(message):

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"[{current_time}] {message}")


# =========================
# التحقق من السوق
# =========================

def market_open():

    now = datetime.now()

    # السبت = 5 ، الأحد = 6
    if now.weekday() in [5, 6]:
        return False

    return True


# =========================
# تنسيق السعر
# =========================

def format_price(price):

    return round(price, 2)