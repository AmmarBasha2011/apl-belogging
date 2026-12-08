# مكتبة belogging للغة APL

مكتبة belogging للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `belogging`.

## التثبيت

```
عمار مكتبة تحميل belogging
```

أو من داخل مشروعك:

```apl
استورد belogging
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `belogging`، فلازم تكون متسطبة:

```
pip install belogging
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 12، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلوجينج_جلب_لوجير` | `belogging.getLogger` | دالة |
| `بيلوجينج_حمّل` | `belogging.load` | دالة |
| `بيلوجينج_فيلتيرس_لوجير_دوبليكاتيون_صفّي` | `belogging.filters.LoggerDuplicationFilter` | دالة |
| `بيلوجينج_فيلتيرس_لوجير_دوبليكاتيون_صفّي_صفّي` | `belogging.filters.LoggerDuplicationFilter.filter` | دالة |
| `بيلوجينج_فيلتيرس_لوجير_صفّي` | `belogging.filters.LoggerFilter` | دالة |
| `بيلوجينج_فيلتيرس_لوجير_صفّي_صفّي` | `belogging.filters.LoggerFilter.filter` | دالة |
| `بيلوجينج_لودير_بيلوجينج_لودير` | `belogging.loader.BeloggingLoader` | دالة |
| `بيلوجينج_لودير_بيلوجينج_لودير_أضف_صفّي` | `belogging.loader.BeloggingLoader.add_filter` | دالة |
| `بيلوجينج_لودير_بيلوجينج_لودير_حدّث_افتراضي_فورماتير` | `belogging.loader.BeloggingLoader.update_default_formatter` | دالة |
| `بيلوجينج_لودير_بيلوجينج_لودير_سيتوب` | `belogging.loader.BeloggingLoader.setup` | دالة |
| `بيلوجينج_لودير_بيلوجينج_لودير_ينابل_جسون_فورماتير` | `belogging.loader.BeloggingLoader.enable_json_formatter` | دالة |
| `بيلوجينج_يكسيبتيونس_كونفيجوراتيون_وارنينج` | `belogging.exceptions.ConfigurationWarning` | دالة |
| `بيلوجينج_ديفاولتس_افتراضي_JSON_فورمات` | `belogging.defaults.DEFAULT_JSON_FORMAT` | ثابت |
| `بيلوجينج_ديفاولتس_افتراضي_KVP_فورمات` | `belogging.defaults.DEFAULT_KVP_FORMAT` | ثابت |
| `بيلوجينج_لودير_افتراضي_JSON_فورمات` | `belogging.loader.DEFAULT_JSON_FORMAT` | ثابت |
| `بيلوجينج_لودير_افتراضي_KVP_فورمات` | `belogging.loader.DEFAULT_KVP_FORMAT` | ثابت |
