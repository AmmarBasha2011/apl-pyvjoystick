"""مولّد تلقائياً — مكتبة pyvjoystick لـ APL.

مكتبة pyvjoystick للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvjoystick، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVJOYSTICK_FUNCS = {
    "بيفجويستيك_ريساورك_لودير_جلب_اس_بايتات": "pyvjoystick.resource_loader.get_as_bytes",
    "بيفجويستيك_ريساورك_لودير_جلب_اس_ملف_ليك_بايتات": "pyvjoystick.resource_loader.get_as_file_like_bytes",
    "بيفجويستيك_ريساورك_لودير_جلب_اس_ملف_ليك_نص": "pyvjoystick.resource_loader.get_as_file_like_string",
    "بيفجويستيك_ريساورك_لودير_جلب_اس_نص": "pyvjoystick.resource_loader.get_as_string",
    "بيفجويستيك_ريساورك_لودير_جلب_مسار": "pyvjoystick.resource_loader.get_path",
    "بيفجويستيك_وتيلس_كسول_يفال": "pyvjoystick.utils.lazy_eval",
}

PYVJOYSTICK_CONSTS = {
}

IMPORT_MODULES = ['pyvjoystick', 'pyvjoystick.resource_loader', 'pyvjoystick.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyvjoystick)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVJOYSTICK_HELP = [
    "# pyvjoystick - مكتبة pyvjoystick للغة APL",
]

_PYVJOYSTICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvjoystick_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVJOYSTICK_CONSTS:
        return PYVJOYSTICK_CONSTS[word]
    if word in PYVJOYSTICK_FUNCS:
        return PYVJOYSTICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVJOYSTICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVJOYSTICK_TOKEN.sub(_pyvjoystick_replace, text)
