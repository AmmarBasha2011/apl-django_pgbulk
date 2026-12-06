"""مولّد تلقائياً — مكتبة django_pgbulk لـ APL.

مكتبة pgbulk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgbulk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_PGBULK_FUNCS = {
    "بجبولك_كور_اكوبي": "pgbulk.core.acopy",
    "بجبولك_كور_انسخ": "pgbulk.core.copy",
    "بجبولك_كور_اوبدات": "pgbulk.core.aupdate",
    "بجبولك_كور_اوبسيرت": "pgbulk.core.aupsert",
    "بجبولك_كور_حدّث": "pgbulk.core.update",
    "بجبولك_كور_حدّث_فيلد": "pgbulk.core.UpdateField",
    "بجبولك_كور_ليتيرال_دومبير": "pgbulk.core.LiteralDumper",
    "بجبولك_كور_ليتيرال_دومبير_فرّغ": "pgbulk.core.LiteralDumper.dump",
    "بجبولك_كور_ليتيرال_دومبير_كوت": "pgbulk.core.LiteralDumper.quote",
    "بجبولك_كور_ليتيرال_قيمة": "pgbulk.core.LiteralValue",
    "بجبولك_كور_وبسيرت": "pgbulk.core.upsert",
    "بجبولك_كور_وبسيرت_نتيجة": "pgbulk.core.UpsertResult",
}

DJANGO_PGBULK_CONSTS = {
    "بجبولك_كور_TYPE_تشيكينج": "pgbulk.core.TYPE_CHECKING",
    "بجبولك_كور_دجانجو_فيرسيون": "pgbulk.core.DJANGO_VERSION",
}

IMPORT_MODULES = ['pgbulk', 'pgbulk.core']
IMPORT_CHECK = r"(?<![\w.])(?:pgbulk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_PGBULK_HELP = [
    "# django_pgbulk - مكتبة pgbulk للغة APL",
]

_DJANGO_PGBULK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_pgbulk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_PGBULK_CONSTS:
        return DJANGO_PGBULK_CONSTS[word]
    if word in DJANGO_PGBULK_FUNCS:
        return DJANGO_PGBULK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_PGBULK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_PGBULK_TOKEN.sub(_django_pgbulk_replace, text)
