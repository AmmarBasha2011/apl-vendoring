# مكتبة vendoring للغة APL

مكتبة vendoring للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vendoring`.

## التثبيت

```
عمار مكتبة تحميل vendoring
```

أو من داخل مشروعك:

```apl
استورد vendoring
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vendoring`، فلازم تكون متسطبة:

```
pip install vendoring
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 44، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيندورينج_تاسكس_حدّث_بارس_بينيد_باكاجيس` | `vendoring.tasks.update.parse_pinned_packages` | دالة |
| `فيندورينج_تاسكس_حدّث_بينيد_باكاج_معلومات` | `vendoring.tasks.update.PinnedPackageInfo` | دالة |
| `فيندورينج_تاسكس_حدّث_حدّث_ريكويريمينتس` | `vendoring.tasks.update.update_requirements` | دالة |
| `فيندورينج_تاسكس_حدّث_ديتيرمين_لاتيست_ريليس` | `vendoring.tasks.update.determine_latest_release` | دالة |
| `فيندورينج_تاسكس_ستوبس_اكتب_ستوب` | `vendoring.tasks.stubs.write_stub` | دالة |
| `فيندورينج_تاسكس_ستوبس_جينيرات_ستوبس` | `vendoring.tasks.stubs.generate_stubs` | دالة |
| `فيندورينج_تاسكس_ستوبس_ديتيرمين_ستوب_فيليس` | `vendoring.tasks.stubs.determine_stub_files` | دالة |
| `فيندورينج_تاسكس_فيندور_ابلي_باتشيس` | `vendoring.tasks.vendor.apply_patches` | دالة |
| `فيندورينج_تاسكس_فيندور_احذف_ونيسيساري_عناصر` | `vendoring.tasks.vendor.remove_unnecessary_items` | دالة |
| `فيندورينج_تاسكس_فيندور_دونلود_ليبراريس` | `vendoring.tasks.vendor.download_libraries` | دالة |
| `فيندورينج_تاسكس_فيندور_ديتيكت_فيندوريد_ليبس` | `vendoring.tasks.vendor.detect_vendored_libs` | دالة |
| `فيندورينج_تاسكس_فيندور_ريوريت_ملف_يمبورتس` | `vendoring.tasks.vendor.rewrite_file_imports` | دالة |
| `فيندورينج_تاسكس_فيندور_ريوريت_يمبورتس` | `vendoring.tasks.vendor.rewrite_imports` | دالة |
| `فيندورينج_تاسكس_فيندور_فيندور_ليبراريس` | `vendoring.tasks.vendor.vendor_libraries` | دالة |
| `فيندورينج_تاسكس_كلينوب_ديتيرمين_عناصر_إلى_احذف` | `vendoring.tasks.cleanup.determine_items_to_remove` | دالة |
| `فيندورينج_تاسكس_كلينوب_كلينوب_يكسيستينج_فيندوريد` | `vendoring.tasks.cleanup.cleanup_existing_vendored` | دالة |
| `فيندورينج_تاسكس_ليسينس_دونلود_ديستريبوتيونس` | `vendoring.tasks.license.download_distributions` | دالة |
| `فيندورينج_تاسكس_ليسينس_فيتش_ليسينسيس` | `vendoring.tasks.license.fetch_licenses` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور` | `vendoring.tasks.license.LicenseExtractor` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_جد_ليسينسيس` | `vendoring.tasks.license.LicenseExtractor.find_licenses` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_جلب_ليسينس_ديستيناتيون` | `vendoring.tasks.license.LicenseExtractor.get_license_destination` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_دونلود_فروم_ورل` | `vendoring.tasks.license.LicenseExtractor.download_from_url` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_وس_ليسينس_فالباك` | `vendoring.tasks.license.LicenseExtractor.use_license_fallback` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_يكستراكت_ليسينس_فروم_ارتيفاكت` | `vendoring.tasks.license.LicenseExtractor.extract_license_from_artifact` | دالة |
| `فيندورينج_تاسكس_ليسينس_ليسينس_يكستراكتور_يكستراكت_ليسينس_ميمبير` | `vendoring.tasks.license.LicenseExtractor.extract_license_member` | دالة |
| `فيندورينج_تزامن_شغّل_تزامن` | `vendoring.sync.run_sync` | دالة |
| `فيندورينج_سبوم_إنشاء_سبوم_ملف` | `vendoring.sbom.create_sbom_file` | دالة |
| `فيندورينج_كونفيجوراتيون_حمّل_كونفيجوراتيون` | `vendoring.configuration.load_configuration` | دالة |
| `فيندورينج_كونفيجوراتيون_كونفيجوراتيون` | `vendoring.configuration.Configuration` | دالة |
| `فيندورينج_كونفيجوراتيون_كونفيجوراتيون_حمّل_فروم_قاموس` | `vendoring.configuration.Configuration.load_from_dict` | دالة |
| `فيندورينج_وتيلس_احذف_كل` | `vendoring.utils.remove_all` | دالة |
| `فيندورينج_وتيلس_احذف_ماتشينج_ريجيكس` | `vendoring.utils.remove_matching_regex` | دالة |
| `فيندورينج_وتيلس_شغّل` | `vendoring.utils.run` | دالة |
| `فيندورينج_يرورس_ريكويريمينتس_خطأ` | `vendoring.errors.RequirementsError` | دالة |
| `فيندورينج_يرورس_فيندورينج_خطأ` | `vendoring.errors.VendoringError` | دالة |
| `فيندورينج_يرورس_كونفيجوراتيون_خطأ` | `vendoring.errors.ConfigurationError` | دالة |
| `فيندورينج_ينتيراكتيف_جيت` | `vendoring.interactive.git` | دالة |
| `فيندورينج_ينتيراكتيف_دو_واحد_حدّث` | `vendoring.interactive.do_one_update` | دالة |
| `فيندورينج_ينتيراكتيف_ديتيرمين_باكاجيس` | `vendoring.interactive.determine_packages` | دالة |
| `فيندورينج_ينتيراكتيف_ينتيراكتيف_وبداتيس` | `vendoring.interactive.interactive_updates` | دالة |
| `فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة` | `vendoring.interactive.InteractionState` | دالة |
| `فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_جلب_معلومات` | `vendoring.interactive.InteractionState.get_info` | دالة |
| `فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_حدّث` | `vendoring.interactive.InteractionState.update` | دالة |
| `فيندورينج_ينتيراكتيف_ينتيراكتيون_حالة_كلينوب` | `vendoring.interactive.InteractionState.cleanup` | دالة |
| `فيندورينج_تاسكس_حدّث_فيرسيون_باتيرن` | `vendoring.tasks.update.VERSION_PATTERN` | ثابت |
