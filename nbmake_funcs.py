"""مولّد تلقائياً — مكتبة nbmake لـ APL.

مكتبة nbmake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nbmake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NBMAKE_FUNCS = {
    "نبماك_بيتيست_بلوجين_بيتيست_ادوبتيون": "nbmake.pytest_plugin.pytest_addoption",
    "نبماك_بيتيست_بلوجين_بيتيست_تيرمينال_سوماري": "nbmake.pytest_plugin.pytest_terminal_summary",
    "نبماك_بيتيست_بلوجين_بيتيست_كوليكت_ملف": "nbmake.pytest_plugin.pytest_collect_file",
    "نبماك_بيتيست_عناصر_نب_ماك_فيلور_ريبر": "nbmake.pytest_items.NbMakeFailureRepr",
    "نبماك_بيتيست_عناصر_نب_ماك_فيلور_ريبر_توتيرمينال": "nbmake.pytest_items.NbMakeFailureRepr.toterminal",
    "نبماك_بيتيست_عناصر_نوتيبوك_عنصر": "nbmake.pytest_items.NotebookItem",
    "نبماك_بيتيست_عناصر_نوتيبوك_عنصر_رونتيست": "nbmake.pytest_items.NotebookItem.runtest",
    "نبماك_بيتيست_عناصر_نوتيبوك_عنصر_ريبر_فيلور": "nbmake.pytest_items.NotebookItem.repr_failure",
    "نبماك_بيتيست_عناصر_نوتيبوك_عنصر_ريبورتينفو": "nbmake.pytest_items.NotebookItem.reportinfo",
    "نبماك_بيتيست_عناصر_نوتيبوك_فيليد_استثناء": "nbmake.pytest_items.NotebookFailedException",
    "نبماك_بيتيست_عناصر_نوتيبوك_ملف": "nbmake.pytest_items.NotebookFile",
    "نبماك_بيتيست_عناصر_نوتيبوك_ملف_كوليكت": "nbmake.pytest_items.NotebookFile.collect",
    "نبماك_نب_شغّل_سيل_يمبورت_خطأ": "nbmake.nb_run.CellImportError",
    "نبماك_نب_شغّل_نوتيبوك_شغّل": "nbmake.nb_run.NotebookRun",
    "نبماك_نب_شغّل_نوتيبوك_شغّل_يكسيكوت": "nbmake.nb_run.NotebookRun.execute",
    "نبماك_نب_نتيجة_نوتيبوك_خطأ": "nbmake.nb_result.NotebookError",
    "نبماك_نب_نتيجة_نوتيبوك_نتيجة": "nbmake.nb_result.NotebookResult",
}

NBMAKE_CONSTS = {
    "نبماك_نب_شغّل_NB_فيرسيون": "nbmake.nb_run.NB_VERSION",
}

IMPORT_MODULES = ['nbmake', 'nbmake.nb_result', 'nbmake.nb_run', 'nbmake.pytest_items', 'nbmake.pytest_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:nbmake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NBMAKE_HELP = [
    "# nbmake - مكتبة nbmake للغة APL",
]

_NBMAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nbmake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NBMAKE_CONSTS:
        return NBMAKE_CONSTS[word]
    if word in NBMAKE_FUNCS:
        return NBMAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NBMAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NBMAKE_TOKEN.sub(_nbmake_replace, text)
