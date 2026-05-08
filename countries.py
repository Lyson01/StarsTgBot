"""
countries.py — все страны мира.
ИСПРАВЛЕНИЕ: для стран где язык не поддерживается ботом,
используем ближайший поддерживаемый язык.
Поддерживаемые языки: ru, en, uz, uk, de, fr, es, tr, ar
"""

# Поддерживаемые языки бота
SUPPORTED = {"ru", "en", "uz", "uk", "de", "fr", "es", "tr", "ar"}

# Страна → (lang, currency, symbol)
# Если язык не в SUPPORTED — берём ближайший логичный
COUNTRY_DATA = {
    # ── Европа ────────────────────────────────────────────────────────────────
    "AD": ("fr",  "EUR", "€"),    "AL": ("en",  "ALL", "L"),
    "AM": ("ru",  "AMD", "֏"),    "AT": ("de",  "EUR", "€"),
    "AZ": ("ru",  "AZN", "₼"),   "BA": ("en",  "BAM", "KM"),
    "BE": ("fr",  "EUR", "€"),    "BG": ("ru",  "BGN", "лв"),
    "BY": ("ru",  "BYN", "Br"),   "CH": ("de",  "CHF", "Fr"),
    "CY": ("en",  "EUR", "€"),    "CZ": ("en",  "CZK", "Kč"),
    "DE": ("de",  "EUR", "€"),    "DK": ("en",  "DKK", "kr"),
    "EE": ("en",  "EUR", "€"),    "ES": ("es",  "EUR", "€"),
    "FI": ("en",  "EUR", "€"),    "FR": ("fr",  "EUR", "€"),
    "GB": ("en",  "GBP", "£"),    "GE": ("ru",  "GEL", "₾"),
    "GR": ("en",  "EUR", "€"),    "HR": ("en",  "EUR", "€"),
    "HU": ("en",  "HUF", "Ft"),   "IE": ("en",  "EUR", "€"),
    "IS": ("en",  "ISK", "kr"),   "IT": ("en",  "EUR", "€"),
    "KZ": ("ru",  "KZT", "₸"),   "LI": ("de",  "CHF", "Fr"),
    "LT": ("en",  "EUR", "€"),    "LU": ("fr",  "EUR", "€"),
    "LV": ("en",  "EUR", "€"),    "MC": ("fr",  "EUR", "€"),
    "MD": ("ru",  "MDL", "L"),    "ME": ("en",  "EUR", "€"),
    "MK": ("en",  "MKD", "den"), "MT": ("en",  "EUR", "€"),
    "NL": ("en",  "EUR", "€"),    "NO": ("en",  "NOK", "kr"),
    "PL": ("en",  "PLN", "zł"),   "PT": ("en",  "EUR", "€"),
    "RO": ("en",  "RON", "lei"),  "RS": ("en",  "RSD", "din"),
    "RU": ("ru",  "RUB", "₽"),   "SE": ("en",  "SEK", "kr"),
    "SI": ("en",  "EUR", "€"),    "SK": ("en",  "EUR", "€"),
    "SM": ("en",  "EUR", "€"),    "TR": ("tr",  "TRY", "₺"),
    "UA": ("uk",  "UAH", "₴"),   "XK": ("en",  "EUR", "€"),

    # ── СНГ / Центральная Азия ────────────────────────────────────────────────
    "UZ": ("uz",  "UZS", "sum"), "TJ": ("ru",  "TJS", "SM"),
    "TM": ("ru",  "TMT", "T"),   "KG": ("ru",  "KGS", "с"),

    # ── Азия ──────────────────────────────────────────────────────────────────
    "AE": ("ar",  "AED", "AED"),  "AF": ("ar",  "AFN", "Af"),
    "BH": ("ar",  "BHD", "BD"),   "BD": ("en",  "BDT", "Tk"),
    "BN": ("en",  "BND", "B$"),   "BT": ("en",  "BTN", "Nu"),
    "CN": ("en",  "CNY", "¥"),    "HK": ("en",  "HKD", "HK$"),
    "ID": ("en",  "IDR", "Rp"),   "IL": ("en",  "ILS", "₪"),
    "IN": ("en",  "INR", "₹"),    "IQ": ("ar",  "IQD", "IQD"),
    "IR": ("ar",  "IRR", "IRR"),  "JO": ("ar",  "JOD", "JD"),
    "JP": ("en",  "JPY", "¥"),    "KH": ("en",  "KHR", "KHR"),
    "KR": ("en",  "KRW", "₩"),   "KW": ("ar",  "KWD", "KD"),
    "LA": ("en",  "LAK", "₭"),   "LB": ("ar",  "LBP", "LBP"),
    "LK": ("en",  "LKR", "Rs"),   "MM": ("en",  "MMK", "K"),
    "MN": ("ru",  "MNT", "₮"),   "MO": ("en",  "MOP", "P"),
    "MV": ("en",  "MVR", "Rf"),   "MY": ("en",  "MYR", "RM"),
    "NP": ("en",  "NPR", "Rs"),   "OM": ("ar",  "OMR", "OMR"),
    "PH": ("en",  "PHP", "₱"),   "PK": ("en",  "PKR", "Rs"),
    "PS": ("ar",  "ILS", "₪"),    "QA": ("ar",  "QAR", "QR"),
    "SA": ("ar",  "SAR", "SAR"),  "SG": ("en",  "SGD", "S$"),
    "SY": ("ar",  "SYP", "SYP"),  "TH": ("en",  "THB", "฿"),
    "TL": ("en",  "USD", "$"),    "TW": ("en",  "TWD", "NT$"),
    "VN": ("en",  "VND", "₫"),   "YE": ("ar",  "YER", "YER"),

    # ── Ближний Восток ────────────────────────────────────────────────────────
    "EG": ("ar",  "EGP", "EGP"),  "DZ": ("ar",  "DZD", "DZD"),
    "MA": ("ar",  "MAD", "MAD"),  "TN": ("ar",  "TND", "DT"),
    "LY": ("ar",  "LYD", "LYD"),  "SD": ("ar",  "SDG", "SDG"),

    # ── Африка ────────────────────────────────────────────────────────────────
    "AO": ("en",  "AOA", "Kz"),   "BF": ("fr",  "XOF", "CFA"),
    "BI": ("fr",  "BIF", "Fr"),   "BJ": ("fr",  "XOF", "CFA"),
    "BW": ("en",  "BWP", "P"),    "CD": ("fr",  "CDF", "Fr"),
    "CF": ("fr",  "XAF", "CFA"),  "CG": ("fr",  "XAF", "CFA"),
    "CI": ("fr",  "XOF", "CFA"),  "CM": ("fr",  "XAF", "CFA"),
    "CV": ("en",  "CVE", "$"),    "DJ": ("fr",  "DJF", "Fr"),
    "ER": ("en",  "ERN", "Nfk"),  "ET": ("en",  "ETB", "Br"),
    "GA": ("fr",  "XAF", "CFA"),  "GH": ("en",  "GHS", "GHS"),
    "GM": ("en",  "GMD", "D"),    "GN": ("fr",  "GNF", "Fr"),
    "GQ": ("es",  "XAF", "CFA"),  "GW": ("en",  "XOF", "CFA"),
    "KE": ("en",  "KES", "KSh"),  "KM": ("ar",  "KMF", "Fr"),
    "LR": ("en",  "LRD", "L$"),   "LS": ("en",  "LSL", "L"),
    "MG": ("fr",  "MGA", "Ar"),   "ML": ("fr",  "XOF", "CFA"),
    "MR": ("ar",  "MRU", "UM"),   "MU": ("en",  "MUR", "Rs"),
    "MW": ("en",  "MWK", "MK"),   "MZ": ("en",  "MZN", "MT"),
    "NA": ("en",  "NAD", "N$"),   "NE": ("fr",  "XOF", "CFA"),
    "NG": ("en",  "NGN", "₦"),   "RW": ("en",  "RWF", "Fr"),
    "SC": ("en",  "SCR", "Rs"),   "SL": ("en",  "SLL", "Le"),
    "SN": ("fr",  "XOF", "CFA"),  "SO": ("ar",  "SOS", "Sh"),
    "SS": ("en",  "SSP", "SSP"),  "ST": ("en",  "STN", "Db"),
    "SZ": ("en",  "SZL", "L"),    "TD": ("fr",  "XAF", "CFA"),
    "TG": ("fr",  "XOF", "CFA"),  "TZ": ("en",  "TZS", "Sh"),
    "UG": ("en",  "UGX", "Sh"),   "ZA": ("en",  "ZAR", "R"),
    "ZM": ("en",  "ZMW", "ZK"),   "ZW": ("en",  "ZWL", "Z$"),

    # ── Америка ───────────────────────────────────────────────────────────────
    "AG": ("en",  "XCD", "EC$"),  "AR": ("es",  "ARS", "$"),
    "BB": ("en",  "BBD", "Bds$"), "BO": ("es",  "BOB", "Bs."),
    "BR": ("en",  "BRL", "R$"),   "BS": ("en",  "BSD", "B$"),
    "BZ": ("en",  "BZD", "BZ$"),  "CA": ("en",  "CAD", "CA$"),
    "CL": ("es",  "CLP", "$"),    "CO": ("es",  "COP", "$"),
    "CR": ("es",  "CRC", "₡"),   "CU": ("es",  "CUP", "$"),
    "DM": ("en",  "XCD", "EC$"),  "DO": ("es",  "DOP", "RD$"),
    "EC": ("es",  "USD", "$"),    "GD": ("en",  "XCD", "EC$"),
    "GT": ("es",  "GTQ", "Q"),    "GY": ("en",  "GYD", "G$"),
    "HN": ("es",  "HNL", "L"),    "HT": ("fr",  "HTG", "G"),
    "JM": ("en",  "JMD", "J$"),   "MX": ("es",  "MXN", "$"),
    "NI": ("es",  "NIO", "C$"),   "PA": ("es",  "PAB", "B/."),
    "PE": ("es",  "PEN", "S/."),  "PR": ("es",  "USD", "$"),
    "PY": ("es",  "PYG", "Gs."),  "SR": ("en",  "SRD", "$"),
    "SV": ("es",  "USD", "$"),    "TT": ("en",  "TTD", "TT$"),
    "US": ("en",  "USD", "$"),    "UY": ("es",  "UYU", "$U"),
    "VE": ("es",  "VES", "Bs.S"), "VC": ("en",  "XCD", "EC$"),

    # ── Океания ───────────────────────────────────────────────────────────────
    "AU": ("en",  "AUD", "A$"),   "FJ": ("en",  "FJD", "FJ$"),
    "FM": ("en",  "USD", "$"),    "KI": ("en",  "AUD", "A$"),
    "MH": ("en",  "USD", "$"),    "NR": ("en",  "AUD", "A$"),
    "NZ": ("en",  "NZD", "NZ$"),  "PG": ("en",  "PGK", "K"),
    "PW": ("en",  "USD", "$"),    "SB": ("en",  "SBD", "SI$"),
    "TO": ("en",  "TOP", "T$"),   "TV": ("en",  "AUD", "A$"),
    "VU": ("fr",  "VUV", "Vt"),   "WS": ("en",  "WST", "T"),
}

# language_code Telegram → (lang, currency, symbol)
# Если язык не поддерживается → en + USD
LANG_CODE_TO_DATA = {
    "ru":  ("ru",  "RUB", "₽"),   "en":  ("en",  "USD", "$"),
    "uz":  ("uz",  "UZS", "sum"), "uk":  ("uk",  "UAH", "₴"),
    "de":  ("de",  "EUR", "€"),   "fr":  ("fr",  "EUR", "€"),
    "es":  ("es",  "EUR", "€"),   "tr":  ("tr",  "TRY", "₺"),
    "ar":  ("ar",  "SAR", "SAR"), "it":  ("en",  "EUR", "€"),
    "pt":  ("en",  "BRL", "R$"),  "zh":  ("en",  "CNY", "¥"),
    "ja":  ("en",  "JPY", "¥"),   "ko":  ("en",  "KRW", "₩"),
    "pl":  ("en",  "PLN", "zł"),  "nl":  ("en",  "EUR", "€"),
    "sv":  ("en",  "SEK", "kr"),  "fi":  ("en",  "EUR", "€"),
    "da":  ("en",  "DKK", "kr"),  "nb":  ("en",  "NOK", "kr"),
    "cs":  ("en",  "CZK", "Kč"),  "sk":  ("en",  "EUR", "€"),
    "ro":  ("en",  "RON", "lei"), "hu":  ("en",  "HUF", "Ft"),
    "bg":  ("ru",  "BGN", "лв"),  "hr":  ("en",  "EUR", "€"),
    "sr":  ("en",  "RSD", "din"), "lt":  ("en",  "EUR", "€"),
    "lv":  ("en",  "EUR", "€"),   "et":  ("en",  "EUR", "€"),
    "el":  ("en",  "EUR", "€"),   "he":  ("en",  "ILS", "₪"),
    "fa":  ("ar",  "IRR", "IRR"), "hi":  ("en",  "INR", "₹"),
    "id":  ("en",  "IDR", "Rp"),  "ms":  ("en",  "MYR", "RM"),
    "th":  ("en",  "THB", "฿"),  "vi":  ("en",  "VND", "₫"),
    "kk":  ("ru",  "KZT", "₸"),  "az":  ("ru",  "AZN", "₼"),
    "ka":  ("ru",  "GEL", "₾"),  "hy":  ("ru",  "AMD", "֏"),
    "be":  ("ru",  "BYN", "Br"),  "mk":  ("en",  "MKD", "den"),
    "sq":  ("en",  "ALL", "L"),   "mn":  ("ru",  "MNT", "₮"),
    "bn":  ("en",  "BDT", "Tk"),  "si":  ("en",  "LKR", "Rs"),
    "sw":  ("en",  "KES", "KSh"), "am":  ("en",  "ETB", "Br"),
    "fil": ("en",  "PHP", "₱"),  "km":  ("en",  "KHR", "KHR"),
    "lo":  ("en",  "LAK", "₭"),  "my":  ("en",  "MMK", "K"),
    "ne":  ("en",  "NPR", "Rs"),  "ur":  ("en",  "PKR", "Rs"),
    "tg":  ("ru",  "TJS", "SM"),  "ky":  ("ru",  "KGS", "с"),
    "tk":  ("ru",  "TMT", "T"),
}


def get_data_by_country(country_code: str) -> tuple:
    """(lang, currency, symbol) по ISO коду страны. Fallback → en/USD."""
    return COUNTRY_DATA.get(country_code.upper(), ("en", "USD", "$"))


def get_data_by_lang(lang_code: str) -> tuple:
    """(lang, currency, symbol) по language_code Telegram. Fallback → en/USD."""
    lang = lang_code.lower().split("-")[0]
    return LANG_CODE_TO_DATA.get(lang, ("en", "USD", "$"))
