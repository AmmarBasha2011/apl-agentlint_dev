Last updated: 2026-12-08

# مكتبة agentlint_dev للغة APL

مكتبة agentlint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentlint`.

## التثبيت

```
عمار مكتبة تحميل agentlint_dev
```

أو من داخل مشروعك:

```apl
استورد agentlint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentlint`، فلازم تكون متسطبة:

```
pip install agentlint-dev
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 16، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتلينت_اوتبوت_برينت_ديف` | `agentlint.output.print_diff` | دالة |
| `اجينتلينت_اوتبوت_برينت_سكان_ريسولتس` | `agentlint.output.print_scan_results` | دالة |
| `اجينتلينت_اوتبوت_برينت_سكور` | `agentlint.output.print_score` | دالة |
| `اجينتلينت_اوتبوت_برينت_سوماري` | `agentlint.output.print_summary` | دالة |
| `اجينتلينت_اوتبوت_برينت_هيدير` | `agentlint.output.print_header` | دالة |
| `اجينتلينت_اوتبوت_برينت_يسويس` | `agentlint.output.print_issues` | دالة |
| `اجينتلينت_روليس_رول_ديفينيتيون` | `agentlint.rules.RuleDefinition` | دالة |
| `اجينتلينت_روليس_سيفيريتي` | `agentlint.rules.Severity` | دالة |
| `اجينتلينت_روليس_لينت_يسوي` | `agentlint.rules.LintIssue` | دالة |
| `اجينتلينت_سكورير_سكور` | `agentlint.scorer.score` | دالة |
| `اجينتلينت_سكورير_سكور_بريكدون` | `agentlint.scorer.ScoreBreakdown` | دالة |
| `اجينتلينت_سكورير_سكور_ملف` | `agentlint.scorer.score_file` | دالة |
| `اجينتلينت_لينتير_لينت` | `agentlint.linter.lint` | دالة |
| `اجينتلينت_لينتير_لينت_ملف` | `agentlint.linter.lint_file` | دالة |
| `اجينتلينت_وبتيميزير_وبتيميز` | `agentlint.optimizer.optimize` | دالة |
| `اجينتلينت_وبتيميزير_وبتيميز_ملف` | `agentlint.optimizer.optimize_file` | دالة |
| `اجينتلينت_روليس_سيفيريتي_ERROR` | `agentlint.rules.Severity.ERROR` | ثابت |
| `اجينتلينت_روليس_سيفيريتي_INFO` | `agentlint.rules.Severity.INFO` | ثابت |
| `اجينتلينت_روليس_سيفيريتي_وارنينج` | `agentlint.rules.Severity.WARNING` | ثابت |
| `اجينتلينت_وبتيميزير_NEVER_تيمبلات` | `agentlint.optimizer.NEVER_TEMPLATE` | ثابت |
| `اجينتلينت_وبتيميزير_STACK_تيمبلات` | `agentlint.optimizer.STACK_TEMPLATE` | ثابت |
| `اجينتلينت_وبتيميزير_فيريفي_تيمبلات` | `agentlint.optimizer.VERIFY_TEMPLATE` | ثابت |
| `اجينتلينت_وبتيميزير_كوماندس_تيمبلات` | `agentlint.optimizer.COMMANDS_TEMPLATE` | ثابت |
