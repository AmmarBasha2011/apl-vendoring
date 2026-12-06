"""مولّد تلقائياً — مكتبة vendoring لـ APL.

مكتبة vendoring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vendoring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VENDORING_FUNCS = {
    "فيندورينج_تاسكس_حدّث_بارس_بينيد_باكاجيس": "vendoring.tasks.update.parse_pinned_packages",
    "فيندورينج_تاسكس_حدّث_بينيد_باكاج_معلومات": "vendoring.tasks.update.PinnedPackageInfo",
    "فيندورينج_تاسكس_حدّث_حدّث_ريكويريمينتس": "vendoring.tasks.update.update_requirements",
    "فيندورينج_تاسكس_حدّث_ديتيرمين_لاتيست_ريليس": "vendoring.tasks.update.determine_latest_release",
    "فيندورينج_تاسكس_ستوبس_اكتب_ستوب": "vendoring.tasks.stubs.write_stub",
    "فيندورينج_تاسكس_ستوبس_جينيرات_ستوبس": "vendoring.tasks.stubs.generate_stubs",
    "فيندورينج_تاسكس_ستوبس_ديتيرمين_ستوب_فيليس": "vendoring.tasks.stubs.determine_stub_files",
    "فيندورينج_تاسكس_فيندور_ابلي_باتشيس": "vendoring.tasks.vendor.apply_patches",
    "فيندورينج_تاسكس_فيندور_احذف_ونيسيساري_عناصر": "vendoring.tasks.vendor.remove_unnecessary_items",
    "فيندورينج_تاسكس_فيندور_دونلود_ليبراريس": "vendoring.tasks.vendor.download_libraries",
    "فيندورينج_تاسكس_فيندور_ديتيكت_فيندوريد_ليبس": "vendoring.tasks.vendor.detect_vendored_libs",
    "فيندورينج_تاسكس_فيندور_ريوريت_ملف_يمبورتس": "vendoring.tasks.vendor.rewrite_file_imports",
    "فيندورينج_تاسكس_فيندور_ريوريت_يمبورتس": "vendoring.tasks.vendor.rewrite_imports",
    "فيندورينج_تاسكس_فيندور_فيندور_ليبراريس": "vendoring.tasks.vendor.vendor_libraries",
    "فيندورينج_تاسكس_كلينوب_ديتيرمين_عناصر_إلى_احذف": "vendoring.tasks.cleanup.determine_items_to_remove",
    "فيندورينج_تاسكس_كلينوب_كلينوب_يكسيستينج_فيندوريد": "vendoring.tasks.cleanup.cleanup_existing_vendored",
    "فيندورينج_تاسكس_ليسينس_دونلود_ديستريبوتيونس": "vendoring.tasks.license.download_distributions",
    "فيندورينج_تاسكس_ليسينس_فيتش_ليسينسيس": "vendoring.tasks.license.fetch_licenses",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور": "vendoring.tasks.license.LicenseExtractor",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_جد_ليسينسيس": "vendoring.tasks.license.LicenseExtractor.find_licenses",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_جلب_ليسينس_ديستيناتيون": "vendoring.tasks.license.LicenseExtractor.get_license_destination",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_دونلود_فروم_ورل": "vendoring.tasks.license.LicenseExtractor.download_from_url",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_وس_ليسينس_فالباك": "vendoring.tasks.license.LicenseExtractor.use_license_fallback",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_يكستراكت_ليسينس_فروم_ارتيفاكت": "vendoring.tasks.license.LicenseExtractor.extract_license_from_artifact",
    "فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_يكستراكت_ليسينس_ميمبير": "vendoring.tasks.license.LicenseExtractor.extract_license_member",
    "فيندورينج_تزامن_شغّل_تزامن": "vendoring.sync.run_sync",
    "فيندورينج_سبوم_إنشاء_سبوم_ملف": "vendoring.sbom.create_sbom_file",
    "فيندورينج_كونفيجوراتيون_حمّل_كونفيجوراتيون": "vendoring.configuration.load_configuration",
    "فيندورينج_كونفيجوراتيون_كونفيجوراتيون": "vendoring.configuration.Configuration",
    "فيندورينج_كونفيجوراتيون_كونفيجوراتيون_حمّل_فروم_قاموس": "vendoring.configuration.Configuration.load_from_dict",
    "فيندورينج_وتيلس_احذف_كل": "vendoring.utils.remove_all",
    "فيندورينج_وتيلس_احذف_ماتشينج_ريجيكس": "vendoring.utils.remove_matching_regex",
    "فيندورينج_وتيلس_شغّل": "vendoring.utils.run",
    "فيندورينج_يرورس_ريكويريمينتس_خطأ": "vendoring.errors.RequirementsError",
    "فيندورينج_يرورس_فيندورينج_خطأ": "vendoring.errors.VendoringError",
    "فيندورينج_يرورس_كونفيجوراتيون_خطأ": "vendoring.errors.ConfigurationError",
    "فيندورينج_ينتيراكتيف_جيت": "vendoring.interactive.git",
    "فيندورينج_ينتيراكتيف_دو_واحد_حدّث": "vendoring.interactive.do_one_update",
    "فيندورينج_ينتيراكتيف_ديتيرمين_باكاجيس": "vendoring.interactive.determine_packages",
    "فيندورينج_ينتيراكتيف_ينتيراكتيف_وبداتيس": "vendoring.interactive.interactive_updates",
    "فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة": "vendoring.interactive.InteractionState",
    "فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_جلب_معلومات": "vendoring.interactive.InteractionState.get_info",
    "فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_حدّث": "vendoring.interactive.InteractionState.update",
    "فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_كلينوب": "vendoring.interactive.InteractionState.cleanup",
}

VENDORING_CONSTS = {
    "فيندورينج_تاسكس_حدّث_فيرسيون_باتيرن": "vendoring.tasks.update.VERSION_PATTERN",
}

IMPORT_MODULES = ['vendoring', 'vendoring.configuration', 'vendoring.errors', 'vendoring.interactive', 'vendoring.sbom', 'vendoring.sync', 'vendoring.tasks.cleanup', 'vendoring.tasks.license', 'vendoring.tasks.stubs', 'vendoring.tasks.update', 'vendoring.tasks.vendor', 'vendoring.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vendoring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VENDORING_HELP = [
    "# vendoring - مكتبة vendoring للغة APL",
]

_VENDORING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vendoring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VENDORING_CONSTS:
        return VENDORING_CONSTS[word]
    if word in VENDORING_FUNCS:
        return VENDORING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VENDORING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VENDORING_TOKEN.sub(_vendoring_replace, text)
