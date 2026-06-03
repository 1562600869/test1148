import json
import os
import re
from datetime import datetime

DATA_FILE = os.path.expanduser("~/.forex_tracker.json")

CATEGORIES = ["餐饮", "交通", "住宿", "购物", "景点", "其他"]

MONTH_PATTERN = re.compile(r'^\d{4}-\d{2}$')


def validate_positive_integer(value, field_name):
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{field_name}必须是正整数，当前值: {value}")


def validate_category(category):
    if category not in CATEGORIES:
        raise ValueError(f"类别必须是以下之一: {', '.join(CATEGORIES)}，当前值: {category}")


def validate_month_format(month):
    if not MONTH_PATTERN.match(month):
        raise ValueError(f"月份格式不正确，应为 YYYY-MM（如 2024-03），当前值: {month}")
    year, month_num = month.split("-")
    if int(month_num) < 1 or int(month_num) > 12:
        raise ValueError(f"月份必须在 01-12 之间，当前值: {month}")


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"exchanges": [], "spends": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_exchange(from_currency, to_currency, cny_amount, rate):
    validate_positive_integer(cny_amount, "CNY金额")
    data = load_data()
    exchange = {
        "from": from_currency,
        "to": to_currency,
        "cny_amount": cny_amount,
        "rate": rate,
        "foreign_amount": int(cny_amount / rate),
        "date": datetime.now().strftime("%Y-%m-%d")
    }
    data["exchanges"].append(exchange)
    save_data(data)
    return exchange


def add_spend(currency, amount, category, date, notes):
    validate_positive_integer(amount, "花费金额")
    validate_category(category)
    data = load_data()
    spend = {
        "currency": currency,
        "amount": amount,
        "category": category,
        "date": date,
        "notes": notes
    }
    data["spends"].append(spend)
    save_data(data)
    return spend


def get_balance(currency):
    data = load_data()
    total_exchanged = sum(
        e["foreign_amount"] for e in data["exchanges"] if e["to"] == currency
    )
    total_spent = sum(
        s["amount"] for s in data["spends"] if s["currency"] == currency
    )
    return total_exchanged - total_spent, total_exchanged, total_spent


def get_trip_summary(currency):
    data = load_data()
    exchanges = [e for e in data["exchanges"] if e["to"] == currency]
    spends = [s for s in data["spends"] if s["currency"] == currency]
    
    exchange_count = len(exchanges)
    total_cny = sum(e["cny_amount"] for e in exchanges)
    total_foreign_spent = sum(s["amount"] for s in spends)
    total_foreign_exchanged = sum(e["foreign_amount"] for e in exchanges)
    remaining = total_foreign_exchanged - total_foreign_spent
    
    return {
        "exchange_count": exchange_count,
        "total_cny": total_cny,
        "total_foreign_spent": total_foreign_spent,
        "total_foreign_exchanged": total_foreign_exchanged,
        "remaining": remaining,
        "currency": currency
    }


def get_monthly_spend(month):
    validate_month_format(month)
    data = load_data()
    spends = [s for s in data["spends"] if s["date"].startswith(month)]
    
    category_totals = {cat: 0 for cat in CATEGORIES}
    for s in spends:
        category_totals[s["category"]] += s["amount"]
    
    return category_totals, len(spends)
