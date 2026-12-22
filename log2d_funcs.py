"""مولّد تلقائياً — مكتبة log2d لـ APL.

مكتبة log2d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية log2d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOG2D_FUNCS = {
    "مكتبة_سجل": "log2d.Log",
    "مكتبة_سجل_أضف_ليفيل": "log2d.Log.add_level",
    "مكتبة_سجل_بريفيو": "log2d.Log.preview",
    "مكتبة_سجل_بريفيو_كل": "log2d.Log.preview_all",
    "مكتبة_سجل_جلب_هاندليرس": "log2d.Log.get_handlers",
    "مكتبة_سجل_ديسابل_روتلوجير": "log2d.Log.disable_rootlogger",
}

LOG2D_CONSTS = {
}

IMPORT_MODULES = ['log2d']
IMPORT_CHECK = r"(?<![\w.])(?:log2d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOG2D_HELP = [
    "# log2d - مكتبة log2d للغة APL",
]

_LOG2D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _log2d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOG2D_CONSTS:
        return LOG2D_CONSTS[word]
    if word in LOG2D_FUNCS:
        return LOG2D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOG2D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOG2D_TOKEN.sub(_log2d_replace, text)
