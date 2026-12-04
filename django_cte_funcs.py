"""مولّد تلقائياً — مكتبة django_cte لـ APL.

مكتبة django_cte للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_cte، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CTE_FUNCS = {
    "دجانجو_كت_اربط_Q_اربط": "django_cte.join.QJoin",
    "دجانجو_كت_اربط_Q_اربط_اس_سقل": "django_cte.join.QJoin.as_sql",
    "دجانجو_كت_اربط_Q_اربط_ريلابيليد_كلون": "django_cte.join.QJoin.relabeled_clone",
    "دجانجو_كت_اربط_Q_اربط_يكوالس": "django_cte.join.QJoin.equals",
    "دجانجو_كت_جيتميكسين_JIT_ميكسين": "django_cte.jitmixin.JITMixin",
    "دجانجو_كت_جيتميكسين_جيت_ميكسين": "django_cte.jitmixin.jit_mixin",
    "دجانجو_كت_جيتميكسين_جيت_ميكسين_نوع": "django_cte.jitmixin.jit_mixin_type",
    "دجانجو_كت_راو_راو_كت_سقل": "django_cte.raw.raw_cte_sql",
    "دجانجو_كت_كت_CTE": "django_cte.cte.CTE",
    "دجانجو_كت_كت_CTE_اربط": "django_cte.cte.CTE.join",
    "دجانجو_كت_كت_CTE_ريسولف_يكسبريسيون": "django_cte.cte.CTE.resolve_expression",
    "دجانجو_كت_كت_CTE_ريكورسيف": "django_cte.cte.CTE.recursive",
    "دجانجو_كت_كت_CTE_كويري_ضبط": "django_cte.cte.CTEQuerySet",
    "دجانجو_كت_كت_CTE_كويري_ضبط_اس_ماناجير": "django_cte.cte.CTEQuerySet.as_manager",
    "دجانجو_كت_كت_CTE_كويري_ضبط_ويث_كت": "django_cte.cte.CTEQuerySet.with_cte",
    "دجانجو_كت_كت_CTE_كويريسيت": "django_cte.cte.CTE.queryset",
    "دجانجو_كت_كت_CTE_ماناجير": "django_cte.cte.CTEManager",
    "دجانجو_كت_كت_CTE_ماناجير_فروم_كويريسيت": "django_cte.cte.CTEManager.from_queryset",
    "دجانجو_كت_كت_ويث": "django_cte.cte.With",
    "دجانجو_كت_كت_ويث_ريكورسيف": "django_cte.cte.With.recursive",
    "دجانجو_كت_كت_ويث_كت": "django_cte.cte.with_cte",
    "دجانجو_كت_كويري_CTE_كومبيلير": "django_cte.query.CTECompiler",
    "دجانجو_كت_كويري_CTE_كومبيلير_اس_سقل": "django_cte.query.CTECompiler.as_sql",
    "دجانجو_كت_كويري_CTE_كويري": "django_cte.query.CTEQuery",
    "دجانجو_كت_كويري_CTE_كويري_جلب_كومبيلير": "django_cte.query.CTEQuery.get_compiler",
    "دجانجو_كت_كويري_CTE_كويري_ريسولف_يكسبريسيون": "django_cte.query.CTEQuery.resolve_expression",
    "دجانجو_كت_كويري_CTE_كويري_سلسلة": "django_cte.query.CTEQuery.chain",
    "دجانجو_كت_كويري_جلب_كت_كويري_تيمبلات": "django_cte.query.get_cte_query_template",
    "دجانجو_كت_كويري_جينيرات_كت_سقل": "django_cte.query.generate_cte_sql",
    "دجانجو_كت_كويري_نو_الياس_كومبيلير": "django_cte.query.NoAliasCompiler",
    "دجانجو_كت_كويري_نو_الياس_كومبيلير_جلب_سيليكت": "django_cte.query.NoAliasCompiler.get_select",
    "دجانجو_كت_كويري_نو_الياس_كويري": "django_cte.query.NoAliasQuery",
    "دجانجو_كت_كويري_نو_الياس_كويري_جلب_كومبيلير": "django_cte.query.NoAliasQuery.get_compiler",
    "دجانجو_كت_ميتا_CTE_كولومن": "django_cte.meta.CTEColumn",
    "دجانجو_كت_ميتا_CTE_كولومن_اس_سقل": "django_cte.meta.CTEColumn.as_sql",
    "دجانجو_كت_ميتا_CTE_كولومن_ريف": "django_cte.meta.CTEColumnRef",
    "دجانجو_كت_ميتا_CTE_كولومن_ريف_اس_سقل": "django_cte.meta.CTEColumnRef.as_sql",
    "دجانجو_كت_ميتا_CTE_كولومن_ريف_ريسولف_يكسبريسيون": "django_cte.meta.CTEColumnRef.resolve_expression",
    "دجانجو_كت_ميتا_CTE_كولومن_ريف_ريلابيليد_كلون": "django_cte.meta.CTEColumnRef.relabeled_clone",
    "دجانجو_كت_ميتا_CTE_كولومن_ريلابيليد_كلون": "django_cte.meta.CTEColumn.relabeled_clone",
    "دجانجو_كت_ميتا_CTE_كولومنس": "django_cte.meta.CTEColumns",
}

DJANGO_CTE_CONSTS = {
    "دجانجو_كت_اربط_INNER": "django_cte.join.INNER",
    "دجانجو_كت_كت_INNER": "django_cte.cte.INNER",
    "دجانجو_كت_كويري_لاوتير": "django_cte.query.LOUTER",
}

IMPORT_MODULES = ['django_cte', 'django_cte.cte', 'django_cte.jitmixin', 'django_cte.join', 'django_cte.meta', 'django_cte.query', 'django_cte.raw']
IMPORT_CHECK = r"(?<![\w.])(?:django_cte)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CTE_HELP = [
    "# django_cte - مكتبة django_cte للغة APL",
]

_DJANGO_CTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_cte_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CTE_CONSTS:
        return DJANGO_CTE_CONSTS[word]
    if word in DJANGO_CTE_FUNCS:
        return DJANGO_CTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CTE_TOKEN.sub(_django_cte_replace, text)
