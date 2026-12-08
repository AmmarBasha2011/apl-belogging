"""مولّد تلقائياً — مكتبة belogging لـ APL.

مكتبة belogging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية belogging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BELOGGING_FUNCS = {
    "بيلوجينج_جلب_لوجير": "belogging.getLogger",
    "بيلوجينج_حمّل": "belogging.load",
    "بيلوجينج_فيلتيرس_لوجير_دوبليكاتيون_صفّي": "belogging.filters.LoggerDuplicationFilter",
    "بيلوجينج_فيلتيرس_لوجير_دوبليكاتيون_صفّي_صفّي": "belogging.filters.LoggerDuplicationFilter.filter",
    "بيلوجينج_فيلتيرس_لوجير_صفّي": "belogging.filters.LoggerFilter",
    "بيلوجينج_فيلتيرس_لوجير_صفّي_صفّي": "belogging.filters.LoggerFilter.filter",
    "بيلوجينج_لودير_بيلوجينج_لودير": "belogging.loader.BeloggingLoader",
    "بيلوجينج_لودير_بيلوجينج_لودير_أضف_صفّي": "belogging.loader.BeloggingLoader.add_filter",
    "بيلوجينج_لودير_بيلوجينج_لودير_حدّث_افتراضي_فورماتير": "belogging.loader.BeloggingLoader.update_default_formatter",
    "بيلوجينج_لودير_بيلوجينج_لودير_سيتوب": "belogging.loader.BeloggingLoader.setup",
    "بيلوجينج_لودير_بيلوجينج_لودير_ينابل_جسون_فورماتير": "belogging.loader.BeloggingLoader.enable_json_formatter",
    "بيلوجينج_يكسيبتيونس_كونفيجوراتيون_وارنينج": "belogging.exceptions.ConfigurationWarning",
}

BELOGGING_CONSTS = {
    "بيلوجينج_ديفاولتس_افتراضي_JSON_فورمات": "belogging.defaults.DEFAULT_JSON_FORMAT",
    "بيلوجينج_ديفاولتس_افتراضي_KVP_فورمات": "belogging.defaults.DEFAULT_KVP_FORMAT",
    "بيلوجينج_لودير_افتراضي_JSON_فورمات": "belogging.loader.DEFAULT_JSON_FORMAT",
    "بيلوجينج_لودير_افتراضي_KVP_فورمات": "belogging.loader.DEFAULT_KVP_FORMAT",
}

IMPORT_MODULES = ['belogging', 'belogging.defaults', 'belogging.exceptions', 'belogging.filters', 'belogging.loader']
IMPORT_CHECK = r"(?<![\w.])(?:belogging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BELOGGING_HELP = [
    "# belogging - مكتبة belogging للغة APL",
]

_BELOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _belogging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BELOGGING_CONSTS:
        return BELOGGING_CONSTS[word]
    if word in BELOGGING_FUNCS:
        return BELOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BELOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BELOGGING_TOKEN.sub(_belogging_replace, text)
