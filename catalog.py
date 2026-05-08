"""
catalog.py — Все паки Stars и Premium.
Цены Fragment + 15% наценка. Скидка за объём показывается в описании.
"""

# Популярные паки (показываются сразу)
STARS_POPULAR = {
    "stars_100":  {"type":"stars","label":"⭐ 100 Stars", "amount":100, "price_usd":0.51,"popular":True, "save":None},
    "stars_250":  {"type":"stars","label":"⭐ 250 Stars", "amount":250, "price_usd":1.26,"popular":True, "save":None},
    "stars_500":  {"type":"stars","label":"⭐ 500 Stars", "amount":500, "price_usd":2.53,"popular":True, "save":None},
    "stars_1000": {"type":"stars","label":"⭐ 1000 Stars","amount":1000,"price_usd":5.06,"popular":True, "save":"−8%"},
    "stars_2500": {"type":"stars","label":"⭐ 2500 Stars","amount":2500,"price_usd":12.65,"popular":True,"save":"−15%"},
}

# Все паки Fragment
STARS_ALL = {
    "stars_50":    {"type":"stars","label":"⭐ 50 Stars",    "amount":50,   "price_usd":0.25,  "popular":False,"save":None},
    "stars_75":    {"type":"stars","label":"⭐ 75 Stars",    "amount":75,   "price_usd":0.38,  "popular":False,"save":None},
    "stars_100":   {"type":"stars","label":"⭐ 100 Stars",   "amount":100,  "price_usd":0.51,  "popular":True, "save":None},
    "stars_150":   {"type":"stars","label":"⭐ 150 Stars",   "amount":150,  "price_usd":0.76,  "popular":False,"save":None},
    "stars_250":   {"type":"stars","label":"⭐ 250 Stars",   "amount":250,  "price_usd":1.26,  "popular":True, "save":None},
    "stars_350":   {"type":"stars","label":"⭐ 350 Stars",   "amount":350,  "price_usd":1.77,  "popular":False,"save":None},
    "stars_500":   {"type":"stars","label":"⭐ 500 Stars",   "amount":500,  "price_usd":2.53,  "popular":True, "save":None},
    "stars_750":   {"type":"stars","label":"⭐ 750 Stars",   "amount":750,  "price_usd":3.79,  "popular":False,"save":None},
    "stars_1000":  {"type":"stars","label":"⭐ 1000 Stars",  "amount":1000, "price_usd":5.06,  "popular":True, "save":"−8%"},
    "stars_1500":  {"type":"stars","label":"⭐ 1500 Stars",  "amount":1500, "price_usd":7.59,  "popular":False,"save":"−8%"},
    "stars_2500":  {"type":"stars","label":"⭐ 2500 Stars",  "amount":2500, "price_usd":12.65, "popular":True, "save":"−15%"},
    "stars_5000":  {"type":"stars","label":"⭐ 5000 Stars",  "amount":5000, "price_usd":25.30, "popular":False,"save":"−15%"},
    "stars_10000": {"type":"stars","label":"⭐ 10 000 Stars","amount":10000,"price_usd":50.60, "popular":False,"save":"−18%"},
    "stars_25000": {"type":"stars","label":"⭐ 25 000 Stars","amount":25000,"price_usd":126.49,"popular":False,"save":"−20%"},
    "stars_35000": {"type":"stars","label":"⭐ 35 000 Stars","amount":35000,"price_usd":177.09,"popular":False,"save":"−20%"},
    "stars_50000": {"type":"stars","label":"⭐ 50 000 Stars","amount":50000,"price_usd":252.98,"popular":False,"save":"−20%"},
}

# Premium
PREMIUM_PRODUCTS = {
    "prem_1m":  {"type":"premium","label":"💎 Premium 1 мес.", "amount":1, "price_usd":5.99, "save":None},
    "prem_3m":  {"type":"premium","label":"💎 Premium 3 мес.", "amount":3, "price_usd":15.99,"save":"−11%"},
    "prem_6m":  {"type":"premium","label":"💎 Premium 6 мес.", "amount":6, "price_usd":27.99,"save":"−22%"},
    "prem_12m": {"type":"premium","label":"💎 Premium 12 мес.","amount":12,"price_usd":47.99,"save":"−33%"},
}

PRODUCTS = {**STARS_ALL, **PREMIUM_PRODUCTS}

GATEWAYS = {
    "telegram": {"label": "💳  Банковская карта",      "desc": "Visa / Mastercard · Весь мир"},
    "click":    {"label": "🟢  CLICK",                  "desc": "Uzcard · Humo · Только для UZ"},
}
