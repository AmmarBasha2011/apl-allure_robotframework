"""مولّد تلقائياً — مكتبة allure_robotframework لـ APL.

مكتبة AllureLibrary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية AllureLibrary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLURE_ROBOTFRAMEWORK_FUNCS = {
    "الور_ليبراري_الور_ليبراري_اتاتش": "AllureLibrary.allure_library.attach",
    "الور_ليبراري_الور_ليبراري_اتاتش_ملف": "AllureLibrary.allure_library.attach_file",
    "الور_ليبراري_الور_ليبراري_جلوبال_اتاتش": "AllureLibrary.allure_library.global_attach",
    "الور_ليبراري_الور_ليبراري_جلوبال_اتاتش_ملف": "AllureLibrary.allure_library.global_attach_file",
    "الور_ليبراري_الور_ليبراري_جلوبال_خطأ": "AllureLibrary.allure_library.global_error",
}

ALLURE_ROBOTFRAMEWORK_CONSTS = {
}

IMPORT_MODULES = ['AllureLibrary', 'AllureLibrary.allure_library']
IMPORT_CHECK = r"(?<![\w.])(?:AllureLibrary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLURE_ROBOTFRAMEWORK_HELP = [
    "# allure_robotframework - مكتبة AllureLibrary للغة APL",
]

_ALLURE_ROBOTFRAMEWORK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _allure_robotframework_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLURE_ROBOTFRAMEWORK_CONSTS:
        return ALLURE_ROBOTFRAMEWORK_CONSTS[word]
    if word in ALLURE_ROBOTFRAMEWORK_FUNCS:
        return ALLURE_ROBOTFRAMEWORK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLURE_ROBOTFRAMEWORK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLURE_ROBOTFRAMEWORK_TOKEN.sub(_allure_robotframework_replace, text)
