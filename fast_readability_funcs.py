"""مولّد تلقائياً — مكتبة fast_readability لـ APL.

مكتبة fast_readability للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fast_readability، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAST_READABILITY_FUNCS = {
    "فاست_ريدابيليتي_ريدابيليتي_ريدابيليتي": "fast_readability.readability.Readability",
    "فاست_ريدابيليتي_ريدابيليتي_ريدابيليتي_جلب_تيتل": "fast_readability.readability.Readability.get_title",
    "فاست_ريدابيليتي_ريدابيليتي_ريدابيليتي_جلب_نص_كونتينت": "fast_readability.readability.Readability.get_text_content",
    "فاست_ريدابيليتي_ريدابيليتي_ريدابيليتي_هل_بروبابلي_ريدابل": "fast_readability.readability.Readability.is_probably_readable",
    "فاست_ريدابيليتي_ريدابيليتي_ريدابيليتي_يكستراكت_فروم_هتمل": "fast_readability.readability.Readability.extract_from_html",
    "فاست_ريدابيليتي_ريدابيليتي_يكستراكت_كونتينت": "fast_readability.readability.extract_content",
}

FAST_READABILITY_CONSTS = {
}

IMPORT_MODULES = ['fast_readability', 'fast_readability.readability']
IMPORT_CHECK = r"(?<![\w.])(?:fast_readability)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAST_READABILITY_HELP = [
    "# fast_readability - مكتبة fast_readability للغة APL",
]

_FAST_READABILITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fast_readability_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAST_READABILITY_CONSTS:
        return FAST_READABILITY_CONSTS[word]
    if word in FAST_READABILITY_FUNCS:
        return FAST_READABILITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAST_READABILITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAST_READABILITY_TOKEN.sub(_fast_readability_replace, text)
