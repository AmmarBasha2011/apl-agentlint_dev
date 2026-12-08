"""مولّد تلقائياً — مكتبة agentlint_dev لـ APL.

مكتبة agentlint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentlint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTLINT_DEV_FUNCS = {
    "اجينتلينت_اوتبوت_برينت_ديف": "agentlint.output.print_diff",
    "اجينتلينت_اوتبوت_برينت_سكان_ريسولتس": "agentlint.output.print_scan_results",
    "اجينتلينت_اوتبوت_برينت_سكور": "agentlint.output.print_score",
    "اجينتلينت_اوتبوت_برينت_سوماري": "agentlint.output.print_summary",
    "اجينتلينت_اوتبوت_برينت_هيدير": "agentlint.output.print_header",
    "اجينتلينت_اوتبوت_برينت_يسويس": "agentlint.output.print_issues",
    "اجينتلينت_روليس_رول_ديفينيتيون": "agentlint.rules.RuleDefinition",
    "اجينتلينت_روليس_سيفيريتي": "agentlint.rules.Severity",
    "اجينتلينت_روليس_لينت_يسوي": "agentlint.rules.LintIssue",
    "اجينتلينت_سكورير_سكور": "agentlint.scorer.score",
    "اجينتلينت_سكورير_سكور_بريكدون": "agentlint.scorer.ScoreBreakdown",
    "اجينتلينت_سكورير_سكور_ملف": "agentlint.scorer.score_file",
    "اجينتلينت_لينتير_لينت": "agentlint.linter.lint",
    "اجينتلينت_لينتير_لينت_ملف": "agentlint.linter.lint_file",
    "اجينتلينت_وبتيميزير_وبتيميز": "agentlint.optimizer.optimize",
    "اجينتلينت_وبتيميزير_وبتيميز_ملف": "agentlint.optimizer.optimize_file",
}

AGENTLINT_DEV_CONSTS = {
    "اجينتلينت_روليس_سيفيريتي_ERROR": "agentlint.rules.Severity.ERROR",
    "اجينتلينت_روليس_سيفيريتي_INFO": "agentlint.rules.Severity.INFO",
    "اجينتلينت_روليس_سيفيريتي_وارنينج": "agentlint.rules.Severity.WARNING",
    "اجينتلينت_وبتيميزير_NEVER_تيمبلات": "agentlint.optimizer.NEVER_TEMPLATE",
    "اجينتلينت_وبتيميزير_STACK_تيمبلات": "agentlint.optimizer.STACK_TEMPLATE",
    "اجينتلينت_وبتيميزير_فيريفي_تيمبلات": "agentlint.optimizer.VERIFY_TEMPLATE",
    "اجينتلينت_وبتيميزير_كوماندس_تيمبلات": "agentlint.optimizer.COMMANDS_TEMPLATE",
}

IMPORT_MODULES = ['agentlint', 'agentlint.linter', 'agentlint.optimizer', 'agentlint.output', 'agentlint.rules', 'agentlint.scorer']
IMPORT_CHECK = r"(?<![\w.])(?:agentlint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTLINT_DEV_HELP = [
    "# agentlint_dev - مكتبة agentlint للغة APL",
]

_AGENTLINT_DEV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentlint_dev_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTLINT_DEV_CONSTS:
        return AGENTLINT_DEV_CONSTS[word]
    if word in AGENTLINT_DEV_FUNCS:
        return AGENTLINT_DEV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTLINT_DEV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTLINT_DEV_TOKEN.sub(_agentlint_dev_replace, text)
