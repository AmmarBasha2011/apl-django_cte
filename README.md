Last updated: 2026-12-04

# مكتبة django_cte للغة APL

مكتبة django_cte للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_cte`.

## التثبيت

```
عمار مكتبة تحميل django_cte
```

أو من داخل مشروعك:

```apl
استورد django_cte
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_cte`، فلازم تكون متسطبة:

```
pip install django-cte
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 41، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_كت_اربط_Q_اربط` | `django_cte.join.QJoin` | دالة |
| `دجانجو_كت_اربط_Q_اربط_اس_سقل` | `django_cte.join.QJoin.as_sql` | دالة |
| `دجانجو_كت_اربط_Q_اربط_ريلابيليد_كلون` | `django_cte.join.QJoin.relabeled_clone` | دالة |
| `دجانجو_كت_اربط_Q_اربط_يكوالس` | `django_cte.join.QJoin.equals` | دالة |
| `دجانجو_كت_جيتميكسين_JIT_ميكسين` | `django_cte.jitmixin.JITMixin` | دالة |
| `دجانجو_كت_جيتميكسين_جيت_ميكسين` | `django_cte.jitmixin.jit_mixin` | دالة |
| `دجانجو_كت_جيتميكسين_جيت_ميكسين_نوع` | `django_cte.jitmixin.jit_mixin_type` | دالة |
| `دجانجو_كت_راو_راو_كت_سقل` | `django_cte.raw.raw_cte_sql` | دالة |
| `دجانجو_كت_كت_CTE` | `django_cte.cte.CTE` | دالة |
| `دجانجو_كت_كت_CTE_اربط` | `django_cte.cte.CTE.join` | دالة |
| `دجانجو_كت_كت_CTE_ريسولف_يكسبريسيون` | `django_cte.cte.CTE.resolve_expression` | دالة |
| `دجانجو_كت_كت_CTE_ريكورسيف` | `django_cte.cte.CTE.recursive` | دالة |
| `دجانجو_كت_كت_CTE_كويري_ضبط` | `django_cte.cte.CTEQuerySet` | دالة |
| `دجانجو_كت_كت_CTE_كويري_ضبط_اس_ماناجير` | `django_cte.cte.CTEQuerySet.as_manager` | دالة |
| `دجانجو_كت_كت_CTE_كويري_ضبط_ويث_كت` | `django_cte.cte.CTEQuerySet.with_cte` | دالة |
| `دجانجو_كت_كت_CTE_كويريسيت` | `django_cte.cte.CTE.queryset` | دالة |
| `دجانجو_كت_كت_CTE_ماناجير` | `django_cte.cte.CTEManager` | دالة |
| `دجانجو_كت_كت_CTE_ماناجير_فروم_كويريسيت` | `django_cte.cte.CTEManager.from_queryset` | دالة |
| `دجانجو_كت_كت_ويث` | `django_cte.cte.With` | دالة |
| `دجانجو_كت_كت_ويث_ريكورسيف` | `django_cte.cte.With.recursive` | دالة |
| `دجانجو_كت_كت_ويث_كت` | `django_cte.cte.with_cte` | دالة |
| `دجانجو_كت_كويري_CTE_كومبيلير` | `django_cte.query.CTECompiler` | دالة |
| `دجانجو_كت_كويري_CTE_كومبيلير_اس_سقل` | `django_cte.query.CTECompiler.as_sql` | دالة |
| `دجانجو_كت_كويري_CTE_كويري` | `django_cte.query.CTEQuery` | دالة |
| `دجانجو_كت_كويري_CTE_كويري_جلب_كومبيلير` | `django_cte.query.CTEQuery.get_compiler` | دالة |
| `دجانجو_كت_كويري_CTE_كويري_ريسولف_يكسبريسيون` | `django_cte.query.CTEQuery.resolve_expression` | دالة |
| `دجانجو_كت_كويري_CTE_كويري_سلسلة` | `django_cte.query.CTEQuery.chain` | دالة |
| `دجانجو_كت_كويري_جلب_كت_كويري_تيمبلات` | `django_cte.query.get_cte_query_template` | دالة |
| `دجانجو_كت_كويري_جينيرات_كت_سقل` | `django_cte.query.generate_cte_sql` | دالة |
| `دجانجو_كت_كويري_نو_الياس_كومبيلير` | `django_cte.query.NoAliasCompiler` | دالة |
| `دجانجو_كت_كويري_نو_الياس_كومبيلير_جلب_سيليكت` | `django_cte.query.NoAliasCompiler.get_select` | دالة |
| `دجانجو_كت_كويري_نو_الياس_كويري` | `django_cte.query.NoAliasQuery` | دالة |
| `دجانجو_كت_كويري_نو_الياس_كويري_جلب_كومبيلير` | `django_cte.query.NoAliasQuery.get_compiler` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن` | `django_cte.meta.CTEColumn` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_اس_سقل` | `django_cte.meta.CTEColumn.as_sql` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_ريف` | `django_cte.meta.CTEColumnRef` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_ريف_اس_سقل` | `django_cte.meta.CTEColumnRef.as_sql` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_ريف_ريسولف_يكسبريسيون` | `django_cte.meta.CTEColumnRef.resolve_expression` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_ريف_ريلابيليد_كلون` | `django_cte.meta.CTEColumnRef.relabeled_clone` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومن_ريلابيليد_كلون` | `django_cte.meta.CTEColumn.relabeled_clone` | دالة |
| `دجانجو_كت_ميتا_CTE_كولومنس` | `django_cte.meta.CTEColumns` | دالة |
| `دجانجو_كت_اربط_INNER` | `django_cte.join.INNER` | ثابت |
| `دجانجو_كت_كت_INNER` | `django_cte.cte.INNER` | ثابت |
| `دجانجو_كت_كويري_لاوتير` | `django_cte.query.LOUTER` | ثابت |
