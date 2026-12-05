# مكتبة py_builder_signing_sdk للغة APL

مكتبة py_builder_signing_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_builder_signing_sdk`.

## التثبيت

```
عمار مكتبة تحميل py_builder_signing_sdk
```

أو من داخل مشروعك:

```apl
استورد py_builder_signing_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py_builder_signing_sdk`، فلازم تكون متسطبة:

```
pip install py_builder_signing_sdk
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 15، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد` | `py_builder_signing_sdk.config.BuilderConfig` | دالة |
| `بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_جلب_بويلدير_نوع` | `py_builder_signing_sdk.config.BuilderConfig.get_builder_type` | دالة |
| `بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_جينيرات_بويلدير_هيديرس` | `py_builder_signing_sdk.config.BuilderConfig.generate_builder_headers` | دالة |
| `بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_هل_فاليد` | `py_builder_signing_sdk.config.BuilderConfig.is_valid` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_ابي_مفتاح_كريدس` | `py_builder_signing_sdk.sdk_types.BuilderApiKeyCreds` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_نوع` | `py_builder_signing_sdk.sdk_types.BuilderType` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_هيدير_بيلود` | `py_builder_signing_sdk.sdk_types.BuilderHeaderPayload` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_هيدير_بيلود_إلى_قاموس` | `py_builder_signing_sdk.sdk_types.BuilderHeaderPayload.to_dict` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_ريموت_بويلدير_إعداد` | `py_builder_signing_sdk.sdk_types.RemoteBuilderConfig` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سدك_أنواع_ريموت_سيجنير_بيلود` | `py_builder_signing_sdk.sdk_types.RemoteSignerPayload` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سيجنير_بويلدير_سيجنير` | `py_builder_signing_sdk.signer.BuilderSigner` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سيجنير_بويلدير_سيجنير_إنشاء_بويلدير_هيدير_بيلود` | `py_builder_signing_sdk.signer.BuilderSigner.create_builder_header_payload` | دالة |
| `بي_بويلدير_سيجنينج_سدك_سيجنينج_هماك_بويلد_هماك_سيجناتور` | `py_builder_signing_sdk.signing.hmac.build_hmac_signature` | دالة |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_بوست` | `py_builder_signing_sdk.http_helpers.helpers.post` | دالة |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_ريكويست` | `py_builder_signing_sdk.http_helpers.helpers.request` | دالة |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_GET` | `py_builder_signing_sdk.http_helpers.helpers.GET` | ثابت |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_POST` | `py_builder_signing_sdk.http_helpers.helpers.POST` | ثابت |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_PUT` | `py_builder_signing_sdk.http_helpers.helpers.PUT` | ثابت |
| `بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_احذف` | `py_builder_signing_sdk.http_helpers.helpers.DELETE` | ثابت |
