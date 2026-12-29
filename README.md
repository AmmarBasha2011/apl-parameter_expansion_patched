Last updated: 2026-12-07

# مكتبة parameter_expansion_patched للغة APL

مكتبة parameter_expansion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `parameter_expansion`.

## التثبيت

```
عمار مكتبة تحميل parameter_expansion_patched
```

أو من داخل مشروعك:

```apl
استورد parameter_expansion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `parameter_expansion`، فلازم تكون متسطبة:

```
pip install parameter-expansion-patched
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 14، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باراميتير_يكسبانسيون_بي_احذف_افيكس` | `parameter_expansion.pe.remove_affix` | دالة |
| `باراميتير_يكسبانسيون_بي_احذف_بريفيكس` | `parameter_expansion.pe.remove_prefix` | دالة |
| `باراميتير_يكسبانسيون_بي_احذف_سوفيكس` | `parameter_expansion.pe.remove_suffix` | دالة |
| `باراميتير_يكسبانسيون_بي_باراميتير_يكسبانسيون_بارس_خطأ` | `parameter_expansion.pe.ParameterExpansionParseError` | دالة |
| `باراميتير_يكسبانسيون_بي_باراميتير_يكسبانسيون_نول_خطأ` | `parameter_expansion.pe.ParameterExpansionNullError` | دالة |
| `باراميتير_يكسبانسيون_بي_توكينيز` | `parameter_expansion.pe.tokenize` | دالة |
| `باراميتير_يكسبانسيون_بي_جلب_بلين_يكسبريسيونس` | `parameter_expansion.pe.get_plain_expressions` | دالة |
| `باراميتير_يكسبانسيون_بي_فولو_براك` | `parameter_expansion.pe.follow_brace` | دالة |
| `باراميتير_يكسبانسيون_بي_فولو_سيجيل` | `parameter_expansion.pe.follow_sigil` | دالة |
| `باراميتير_يكسبانسيون_بي_لوجير_ديبوج` | `parameter_expansion.pe.logger_debug` | دالة |
| `باراميتير_يكسبانسيون_بي_هل_وهيتيسباك` | `parameter_expansion.pe.is_whitespace` | دالة |
| `باراميتير_يكسبانسيون_بي_يكسباند` | `parameter_expansion.pe.expand` | دالة |
| `باراميتير_يكسبانسيون_بي_يكسباند_توكينس` | `parameter_expansion.pe.expand_tokens` | دالة |
| `باراميتير_يكسبانسيون_بي_يكسباند_سيمبل` | `parameter_expansion.pe.expand_simple` | دالة |
| `باراميتير_يكسبانسيون_بي_TRACE` | `parameter_expansion.pe.TRACE` | ثابت |
