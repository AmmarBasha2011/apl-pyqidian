"""مولّد تلقائياً — مكتبة pyqidian لـ APL.

مكتبة pyqidian للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyqidian، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYQIDIAN_FUNCS = {
    "بيقيديان_أساس_أساس": "pyqidian.base.base",
    "بيقيديان_أساس_أساس_ريسبونس": "pyqidian.base.base.response",
    "بيقيديان_أساس_أساس_ريكويست": "pyqidian.base.base.request",
    "بيقيديان_أساس_جلب_سيجن": "pyqidian.base.get_sign",
    "بيقيديان_افتح_افتح": "pyqidian.open.OPen",
    "بيقيديان_افتح_افتح_باتش_إنشاء": "pyqidian.open.OPen.batch_create",
    "بيقيديان_افتح_افتح_باتش_احذف": "pyqidian.open.OPen.batch_delete",
    "بيقيديان_افتح_افتح_بيانات_ديتيل": "pyqidian.open.OPen.dataDetail",
    "بيقيديان_افتح_افتح_بيانات_قائمة": "pyqidian.open.OPen.dataList",
    "بيقيديان_افتح_افتح_يديت": "pyqidian.open.OPen.edit",
    "بيقيديان_وسير_وسير": "pyqidian.user.User",
    "بيقيديان_وسير_وسير_إنشاء": "pyqidian.user.User.create",
    "بيقيديان_وسير_وسير_باتش_إنشاء": "pyqidian.user.User.batch_create",
    "بيقيديان_وسير_وسير_باتش_احذف": "pyqidian.user.User.batch_delete",
    "بيقيديان_وسير_وسير_باتش_يديت": "pyqidian.user.User.batch_edit",
    "بيقيديان_وسير_وسير_بروبيرتي_قائمة": "pyqidian.user.User.propertyList",
    "بيقيديان_وسير_وسير_بيند": "pyqidian.user.User.bind",
    "بيقيديان_وسير_وسير_ريسيت": "pyqidian.user.User.reset",
    "بيقيديان_وسير_وسير_كويري_ديتيل": "pyqidian.user.User.queryDetail",
    "بيقيديان_وسير_وسير_كويري_قائمة": "pyqidian.user.User.queryList",
    "بيقيديان_وسير_وسير_ونبيند": "pyqidian.user.User.unbind",
}

PYQIDIAN_CONSTS = {
}

IMPORT_MODULES = ['pyqidian', 'pyqidian.base', 'pyqidian.open', 'pyqidian.user']
IMPORT_CHECK = r"(?<![\w.])(?:pyqidian)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYQIDIAN_HELP = [
    "# pyqidian - مكتبة pyqidian للغة APL",
]

_PYQIDIAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyqidian_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYQIDIAN_CONSTS:
        return PYQIDIAN_CONSTS[word]
    if word in PYQIDIAN_FUNCS:
        return PYQIDIAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYQIDIAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYQIDIAN_TOKEN.sub(_pyqidian_replace, text)
