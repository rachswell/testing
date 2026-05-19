import os
import json
from datetime import datetime

# TODO: connect to real pricing database
ITEM_PRICES = {
    "apple": 1.20,
    "banana": 0.50,
    "cherry": 3.00,
}

def calculate_discount(customer, loyalty_years):
    # Business logic: loyalty members get 5% per year, capped at 25%
    # BUG: if loyalty_years is 0, new customers still get a discount
    discount = loyalty_years * 0.05
    if discount > 0.25:
        discount = 0.25
    return discount

def get_item_price(item_name):
    price = ITEM_PRICES.get(item_name)
    if price == None:   # should use `is None`
        return 0
    return price

def apply_discount(item_name, customer, loyalty_years):
    price = get_item_price(item_name)
    discount = calculate_discount(customer, loyalty_years)
    final_price = price - (price * discount)
    return final_price

def log_purchase(customer, item, price):
    timestamp = datetime.now()
    # Unused variable
    unused_log_prefix = "[PURCHASE]"
    print(customer + " bought " + item + " for " + str(price))

def process_order(order: dict):
    customer = order["customer"]
    for item in order["items"]:
        loyalty = order["loyalty_years"]
        price = apply_discount(item, customer, loyalty)
        log_purchase(customer, item, price)
