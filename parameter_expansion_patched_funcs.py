"""مولّد تلقائياً — مكتبة parameter_expansion_patched لـ APL.

مكتبة parameter_expansion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parameter_expansion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAMETER_EXPANSION_PATCHED_FUNCS = {
    "باراميتير_يكسبانسيون_بي_احذف_افيكس": "parameter_expansion.pe.remove_affix",
    "باراميتير_يكسبانسيون_بي_احذف_بريفيكس": "parameter_expansion.pe.remove_prefix",
    "باراميتير_يكسبانسيون_بي_احذف_سوفيكس": "parameter_expansion.pe.remove_suffix",
    "باراميتير_يكسبانسيون_بي_باراميتير_يكسبانسيون_بارس_خطأ": "parameter_expansion.pe.ParameterExpansionParseError",
    "باراميتير_يكسبانسيون_بي_باراميتير_يكسبانسيون_نول_خطأ": "parameter_expansion.pe.ParameterExpansionNullError",
    "باراميتير_يكسبانسيون_بي_توكينيز": "parameter_expansion.pe.tokenize",
    "باراميتير_يكسبانسيون_بي_جلب_بلين_يكسبريسيونس": "parameter_expansion.pe.get_plain_expressions",
    "باراميتير_يكسبانسيون_بي_فولو_براك": "parameter_expansion.pe.follow_brace",
    "باراميتير_يكسبانسيون_بي_فولو_سيجيل": "parameter_expansion.pe.follow_sigil",
    "باراميتير_يكسبانسيون_بي_لوجير_ديبوج": "parameter_expansion.pe.logger_debug",
    "باراميتير_يكسبانسيون_بي_هل_وهيتيسباك": "parameter_expansion.pe.is_whitespace",
    "باراميتير_يكسبانسيون_بي_يكسباند": "parameter_expansion.pe.expand",
    "باراميتير_يكسبانسيون_بي_يكسباند_توكينس": "parameter_expansion.pe.expand_tokens",
    "باراميتير_يكسبانسيون_بي_يكسباند_سيمبل": "parameter_expansion.pe.expand_simple",
}

PARAMETER_EXPANSION_PATCHED_CONSTS = {
    "باراميتير_يكسبانسيون_بي_TRACE": "parameter_expansion.pe.TRACE",
}

IMPORT_MODULES = ['parameter_expansion', 'parameter_expansion.pe']
IMPORT_CHECK = r"(?<![\w.])(?:parameter_expansion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAMETER_EXPANSION_PATCHED_HELP = [
    "# parameter_expansion_patched - مكتبة parameter_expansion للغة APL",
]

_PARAMETER_EXPANSION_PATCHED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parameter_expansion_patched_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAMETER_EXPANSION_PATCHED_CONSTS:
        return PARAMETER_EXPANSION_PATCHED_CONSTS[word]
    if word in PARAMETER_EXPANSION_PATCHED_FUNCS:
        return PARAMETER_EXPANSION_PATCHED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAMETER_EXPANSION_PATCHED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAMETER_EXPANSION_PATCHED_TOKEN.sub(_parameter_expansion_patched_replace, text)
