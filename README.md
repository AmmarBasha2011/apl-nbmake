Last updated: 2026-12-04

# مكتبة nbmake للغة APL

مكتبة nbmake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nbmake`.

## التثبيت

```
عمار مكتبة تحميل nbmake
```

أو من داخل مشروعك:

```apl
استورد nbmake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nbmake`، فلازم تكون متسطبة:

```
pip install nbmake
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 17، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نبماك_بيتيست_بلوجين_بيتيست_ادوبتيون` | `nbmake.pytest_plugin.pytest_addoption` | دالة |
| `نبماك_بيتيست_بلوجين_بيتيست_تيرمينال_سوماري` | `nbmake.pytest_plugin.pytest_terminal_summary` | دالة |
| `نبماك_بيتيست_بلوجين_بيتيست_كوليكت_ملف` | `nbmake.pytest_plugin.pytest_collect_file` | دالة |
| `نبماك_بيتيست_عناصر_نب_ماك_فيلور_ريبر` | `nbmake.pytest_items.NbMakeFailureRepr` | دالة |
| `نبماك_بيتيست_عناصر_نب_ماك_فيلور_ريبر_توتيرمينال` | `nbmake.pytest_items.NbMakeFailureRepr.toterminal` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_عنصر` | `nbmake.pytest_items.NotebookItem` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_عنصر_رونتيست` | `nbmake.pytest_items.NotebookItem.runtest` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_عنصر_ريبر_فيلور` | `nbmake.pytest_items.NotebookItem.repr_failure` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_عنصر_ريبورتينفو` | `nbmake.pytest_items.NotebookItem.reportinfo` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_فيليد_استثناء` | `nbmake.pytest_items.NotebookFailedException` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_ملف` | `nbmake.pytest_items.NotebookFile` | دالة |
| `نبماك_بيتيست_عناصر_نوتيبوك_ملف_كوليكت` | `nbmake.pytest_items.NotebookFile.collect` | دالة |
| `نبماك_نب_شغّل_سيل_يمبورت_خطأ` | `nbmake.nb_run.CellImportError` | دالة |
| `نبماك_نب_شغّل_نوتيبوك_شغّل` | `nbmake.nb_run.NotebookRun` | دالة |
| `نبماك_نب_شغّل_نوتيبوك_شغّل_يكسيكوت` | `nbmake.nb_run.NotebookRun.execute` | دالة |
| `نبماك_نب_نتيجة_نوتيبوك_خطأ` | `nbmake.nb_result.NotebookError` | دالة |
| `نبماك_نب_نتيجة_نوتيبوك_نتيجة` | `nbmake.nb_result.NotebookResult` | دالة |
| `نبماك_نب_شغّل_NB_فيرسيون` | `nbmake.nb_run.NB_VERSION` | ثابت |
