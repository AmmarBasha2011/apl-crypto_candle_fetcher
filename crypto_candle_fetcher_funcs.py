"""مولّد تلقائياً — مكتبة crypto_candle_fetcher لـ APL.

مكتبة crypto_candle_fetcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crypto_candle_fetcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRYPTO_CANDLE_FETCHER_FUNCS = {
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور": "crypto_candle_fetcher.data_processing.DataProcessor",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_اجريجات_كاندليس": "crypto_candle_fetcher.data_processing.DataProcessor.aggregate_candles",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_جلب_وقت_مدى": "crypto_candle_fetcher.data_processing.DataProcessor.get_time_range",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_ساف_داتافرام": "crypto_candle_fetcher.data_processing.DataProcessor.save_dataframe",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_سجل_ميساج": "crypto_candle_fetcher.data_processing.DataProcessor.log_message",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_نورماليز_تيميستامب": "crypto_candle_fetcher.data_processing.DataProcessor.normalize_timestamp",
    "كريبتو_كاندل_فيتشير_بيانات_بروسيسينج_بيانات_بروسيسور_نورماليز_كاندل_دف": "crypto_candle_fetcher.data_processing.DataProcessor.normalize_candle_df",
    "كريبتو_كاندل_فيتشير_كريبتو_كاندل_فيتشير_كريبتو_كاندل_فيتشير": "crypto_candle_fetcher.crypto_candle_fetcher.CryptoCandleFetcher",
    "كريبتو_كاندل_فيتشير_كريبتو_كاندل_فيتشير_كريبتو_كاندل_فيتشير_فيتش_كاندليس": "crypto_candle_fetcher.crypto_candle_fetcher.CryptoCandleFetcher.fetch_candles",
}

CRYPTO_CANDLE_FETCHER_CONSTS = {
}

IMPORT_MODULES = ['crypto_candle_fetcher', 'crypto_candle_fetcher.crypto_candle_fetcher', 'crypto_candle_fetcher.data_processing']
IMPORT_CHECK = r"(?<![\w.])(?:crypto_candle_fetcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRYPTO_CANDLE_FETCHER_HELP = [
    "# crypto_candle_fetcher - مكتبة crypto_candle_fetcher للغة APL",
]

_CRYPTO_CANDLE_FETCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crypto_candle_fetcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRYPTO_CANDLE_FETCHER_CONSTS:
        return CRYPTO_CANDLE_FETCHER_CONSTS[word]
    if word in CRYPTO_CANDLE_FETCHER_FUNCS:
        return CRYPTO_CANDLE_FETCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRYPTO_CANDLE_FETCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRYPTO_CANDLE_FETCHER_TOKEN.sub(_crypto_candle_fetcher_replace, text)
