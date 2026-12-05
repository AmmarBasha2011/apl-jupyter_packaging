"""مولّد تلقائياً — مكتبة jupyter_packaging لـ APL.

مكتبة jupyter_packaging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_packaging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_PACKAGING_FUNCS = {
    "جوبيتير_باكاجينج_بويلد_ابي_بويلد_سديست": "jupyter_packaging.build_api.build_sdist",
    "جوبيتير_باكاجينج_بويلد_ابي_بويلد_وهيل": "jupyter_packaging.build_api.build_wheel",
    "جوبيتير_باكاجينج_سيتوباس_أساس_كوماند": "jupyter_packaging.setupbase.BaseCommand",
    "جوبيتير_باكاجينج_سيتوباس_أساس_كوماند_جلب_اوتبوتس": "jupyter_packaging.setupbase.BaseCommand.get_outputs",
    "جوبيتير_باكاجينج_سيتوباس_أساس_كوماند_جلب_ينبوتس": "jupyter_packaging.setupbase.BaseCommand.get_inputs",
    "جوبيتير_باكاجينج_سيتوباس_أساس_كوماند_فيناليز_خيارات": "jupyter_packaging.setupbase.BaseCommand.finalize_options",
    "جوبيتير_باكاجينج_سيتوباس_أساس_كوماند_ينيتياليز_خيارات": "jupyter_packaging.setupbase.BaseCommand.initialize_options",
    "جوبيتير_باكاجينج_سيتوباس_إنشاء_كمدكلاس": "jupyter_packaging.setupbase.create_cmdclass",
    "جوبيتير_باكاجينج_سيتوباس_بديست_يج_ديسابليد": "jupyter_packaging.setupbase.bdist_egg_disabled",
    "جوبيتير_باكاجينج_سيتوباس_جد_باكاجيس": "jupyter_packaging.setupbase.find_packages",
    "جوبيتير_باكاجينج_سيتوباس_جلب_بيانات_فيليس": "jupyter_packaging.setupbase.get_data_files",
    "جوبيتير_باكاجينج_سيتوباس_جلب_فيرسيون": "jupyter_packaging.setupbase.get_version",
    "جوبيتير_باكاجينج_سيتوباس_جلب_فيرسيون_معلومات": "jupyter_packaging.setupbase.get_version_info",
    "جوبيتير_باكاجينج_سيتوباس_حدّث_باكاج_بيانات": "jupyter_packaging.setupbase.update_package_data",
    "جوبيتير_باكاجينج_سيتوباس_ريكورسيف_متيم": "jupyter_packaging.setupbase.recursive_mtime",
    "جوبيتير_باكاجينج_سيتوباس_سكيب_يف_يكسيستس": "jupyter_packaging.setupbase.skip_if_exists",
    "جوبيتير_باكاجينج_سيتوباس_شغّل": "jupyter_packaging.setupbase.run",
    "جوبيتير_باكاجينج_سيتوباس_قائمة_2_كمدلين": "jupyter_packaging.setupbase.list2cmdline",
    "جوبيتير_باكاجينج_سيتوباس_كوماند_فور_فونك": "jupyter_packaging.setupbase.command_for_func",
    "جوبيتير_باكاجينج_سيتوباس_كومبار_ريكورسيف_متيم": "jupyter_packaging.setupbase.compare_recursive_mtime",
    "جوبيتير_باكاجينج_سيتوباس_كومبين_كوماندس": "jupyter_packaging.setupbase.combine_commands",
    "جوبيتير_باكاجينج_سيتوباس_متيم": "jupyter_packaging.setupbase.mtime",
    "جوبيتير_باكاجينج_سيتوباس_نبم_بويلدير": "jupyter_packaging.setupbase.npm_builder",
    "جوبيتير_باكاجينج_سيتوباس_هل_ستال": "jupyter_packaging.setupbase.is_stale",
    "جوبيتير_باكاجينج_سيتوباس_وراب_ينستاليرس": "jupyter_packaging.setupbase.wrap_installers",
    "جوبيتير_باكاجينج_سيتوباس_ينستال_نبم": "jupyter_packaging.setupbase.install_npm",
    "جوبيتير_باكاجينج_سيتوباس_ينسور_بيثون": "jupyter_packaging.setupbase.ensure_python",
    "جوبيتير_باكاجينج_سيتوباس_ينسور_تارجيتس": "jupyter_packaging.setupbase.ensure_targets",
}

JUPYTER_PACKAGING_CONSTS = {
    "جوبيتير_باكاجينج_سيباراتورس": "jupyter_packaging.SEPARATORS",
    "جوبيتير_باكاجينج_سيتوباس_سيباراتورس": "jupyter_packaging.setupbase.SEPARATORS",
    "جوبيتير_باكاجينج_سيتوباس_فيرسيون_باتيرن": "jupyter_packaging.setupbase.VERSION_PATTERN",
    "جوبيتير_باكاجينج_فيرسيون_باتيرن": "jupyter_packaging.VERSION_PATTERN",
}

IMPORT_MODULES = ['jupyter_packaging', 'jupyter_packaging.build_api', 'jupyter_packaging.setupbase']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_packaging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_PACKAGING_HELP = [
    "# jupyter_packaging - مكتبة jupyter_packaging للغة APL",
]

_JUPYTER_PACKAGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_packaging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_PACKAGING_CONSTS:
        return JUPYTER_PACKAGING_CONSTS[word]
    if word in JUPYTER_PACKAGING_FUNCS:
        return JUPYTER_PACKAGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_PACKAGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_PACKAGING_TOKEN.sub(_jupyter_packaging_replace, text)
