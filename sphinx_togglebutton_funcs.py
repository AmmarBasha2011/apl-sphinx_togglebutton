"""مولّد تلقائياً — مكتبة sphinx_togglebutton لـ APL.

مكتبة sphinx_togglebutton للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_togglebutton، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_TOGGLEBUTTON_FUNCS = {
    "مكتبة_أدرج_كوستوم_سيليكتيون_إعداد": "sphinx_togglebutton.insert_custom_selection_config",
    "مكتبة_توجل": "sphinx_togglebutton.Toggle",
    "مكتبة_توجل_شغّل": "sphinx_togglebutton.Toggle.run",
    "مكتبة_ست_ستاتيك_مسار": "sphinx_togglebutton.st_static_path",
    "مكتبة_سيتوب": "sphinx_togglebutton.setup",
    "مكتبة_ينيتياليز_جس_اسيتس": "sphinx_togglebutton.initialize_js_assets",
}

SPHINX_TOGGLEBUTTON_CONSTS = {
    "مكتبة_ميساج_كاتالوج_NAME": "sphinx_togglebutton.MESSAGE_CATALOG_NAME",
}

IMPORT_MODULES = ['sphinx_togglebutton']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_togglebutton)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_TOGGLEBUTTON_HELP = [
    "# sphinx_togglebutton - مكتبة sphinx_togglebutton للغة APL",
]

_SPHINX_TOGGLEBUTTON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_togglebutton_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_TOGGLEBUTTON_CONSTS:
        return SPHINX_TOGGLEBUTTON_CONSTS[word]
    if word in SPHINX_TOGGLEBUTTON_FUNCS:
        return SPHINX_TOGGLEBUTTON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_TOGGLEBUTTON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_TOGGLEBUTTON_TOKEN.sub(_sphinx_togglebutton_replace, text)
