"""مولّد تلقائياً — مكتبة ProgressPal لـ APL.

مكتبة ProgressPal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ProgressPal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROGRESSPAL_FUNCS = {
    "مكتبة_ويباب_ويباب_ونلين_تشيك_ويباب_ونلين_تشيك": "ProgressPal.webapp.webapp_online_check.webapp_online_check",
    "مكتبة_ويبلوج_بلوج": "ProgressPal.weblog.Plog",
    "مكتبة_ويبلوج_بلوج_DEBUG": "ProgressPal.weblog.Plog.DEBUG",
    "مكتبة_ويبلوج_بلوج_ERROR": "ProgressPal.weblog.Plog.ERROR",
    "مكتبة_ويبلوج_بلوج_INFO": "ProgressPal.weblog.Plog.INFO",
    "مكتبة_ويبلوج_بلوج_LOG": "ProgressPal.weblog.Plog.LOG",
    "مكتبة_ويبلوج_بلوج_كريتيكال": "ProgressPal.weblog.Plog.CRITICAL",
    "مكتبة_ويبلوج_بلوج_وارنينج": "ProgressPal.weblog.Plog.WARNING",
    "مكتبة_ويبلوج_حدّث_بروجريس": "ProgressPal.weblog.update_progress",
}

PROGRESSPAL_CONSTS = {
}

IMPORT_MODULES = ['ProgressPal', 'ProgressPal.ftrack', 'ProgressPal.ltrack', 'ProgressPal.webapp.webapp_online_check', 'ProgressPal.weblog']
IMPORT_CHECK = r"(?<![\w.])(?:ProgressPal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROGRESSPAL_HELP = [
    "# ProgressPal - مكتبة ProgressPal للغة APL",
]

_PROGRESSPAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ProgressPal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROGRESSPAL_CONSTS:
        return PROGRESSPAL_CONSTS[word]
    if word in PROGRESSPAL_FUNCS:
        return PROGRESSPAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROGRESSPAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROGRESSPAL_TOKEN.sub(_ProgressPal_replace, text)
