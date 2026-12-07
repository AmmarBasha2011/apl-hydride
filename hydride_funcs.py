"""مولّد تلقائياً — مكتبة hydride لـ APL.

مكتبة hydride للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hydride، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYDRIDE_FUNCS = {
    "هيدريد_أضف_هيدروجين": "hydride.add_hydrogen",
    "هيدريد_اتوم_اسم_ليبراري": "hydride.AtomNameLibrary",
    "هيدريد_اتوم_اسم_ليبراري_أضف_موليكول": "hydride.AtomNameLibrary.add_molecule",
    "هيدريد_اتوم_اسم_ليبراري_جينيرات_هيدروجين_ناميس": "hydride.AtomNameLibrary.generate_hydrogen_names",
    "هيدريد_اتوم_اسم_ليبراري_ستاندارد_ليبراري": "hydride.AtomNameLibrary.standard_library",
    "هيدريد_فراجمينت_ليبراري": "hydride.FragmentLibrary",
    "هيدريد_فراجمينت_ليبراري_أضف_موليكول": "hydride.FragmentLibrary.add_molecule",
    "هيدريد_فراجمينت_ليبراري_ستاندارد_ليبراري": "hydride.FragmentLibrary.standard_library",
    "هيدريد_فراجمينت_ليبراري_كالكولات_هيدروجين_كورد": "hydride.FragmentLibrary.calculate_hydrogen_coord",
    "هيدريد_يستيمات_امينو_اسيد_تشارجيس": "hydride.estimate_amino_acid_charges",
}

HYDRIDE_CONSTS = {
}

IMPORT_MODULES = ['hydride']
IMPORT_CHECK = r"(?<![\w.])(?:hydride)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYDRIDE_HELP = [
    "# hydride - مكتبة hydride للغة APL",
]

_HYDRIDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hydride_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYDRIDE_CONSTS:
        return HYDRIDE_CONSTS[word]
    if word in HYDRIDE_FUNCS:
        return HYDRIDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYDRIDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYDRIDE_TOKEN.sub(_hydride_replace, text)
