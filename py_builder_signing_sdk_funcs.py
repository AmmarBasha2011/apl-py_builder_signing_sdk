"""مولّد تلقائياً — مكتبة py_builder_signing_sdk لـ APL.

مكتبة py_builder_signing_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_builder_signing_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_BUILDER_SIGNING_SDK_FUNCS = {
    "بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد": "py_builder_signing_sdk.config.BuilderConfig",
    "بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_جلب_بويلدير_نوع": "py_builder_signing_sdk.config.BuilderConfig.get_builder_type",
    "بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_جينيرات_بويلدير_هيديرس": "py_builder_signing_sdk.config.BuilderConfig.generate_builder_headers",
    "بي_بويلدير_سيجنينج_سدك_إعداد_بويلدير_إعداد_هل_فاليد": "py_builder_signing_sdk.config.BuilderConfig.is_valid",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_ابي_مفتاح_كريدس": "py_builder_signing_sdk.sdk_types.BuilderApiKeyCreds",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_نوع": "py_builder_signing_sdk.sdk_types.BuilderType",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_هيدير_بيلود": "py_builder_signing_sdk.sdk_types.BuilderHeaderPayload",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_بويلدير_هيدير_بيلود_إلى_قاموس": "py_builder_signing_sdk.sdk_types.BuilderHeaderPayload.to_dict",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_ريموت_بويلدير_إعداد": "py_builder_signing_sdk.sdk_types.RemoteBuilderConfig",
    "بي_بويلدير_سيجنينج_سدك_سدك_أنواع_ريموت_سيجنير_بيلود": "py_builder_signing_sdk.sdk_types.RemoteSignerPayload",
    "بي_بويلدير_سيجنينج_سدك_سيجنير_بويلدير_سيجنير": "py_builder_signing_sdk.signer.BuilderSigner",
    "بي_بويلدير_سيجنينج_سدك_سيجنير_بويلدير_سيجنير_إنشاء_بويلدير_هيدير_بيلود": "py_builder_signing_sdk.signer.BuilderSigner.create_builder_header_payload",
    "بي_بويلدير_سيجنينج_سدك_سيجنينج_هماك_بويلد_هماك_سيجناتور": "py_builder_signing_sdk.signing.hmac.build_hmac_signature",
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_بوست": "py_builder_signing_sdk.http_helpers.helpers.post",
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_ريكويست": "py_builder_signing_sdk.http_helpers.helpers.request",
}

PY_BUILDER_SIGNING_SDK_CONSTS = {
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_GET": "py_builder_signing_sdk.http_helpers.helpers.GET",
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_POST": "py_builder_signing_sdk.http_helpers.helpers.POST",
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_PUT": "py_builder_signing_sdk.http_helpers.helpers.PUT",
    "بي_بويلدير_سيجنينج_سدك_هتب_هيلبيرس_هيلبيرس_احذف": "py_builder_signing_sdk.http_helpers.helpers.DELETE",
}

IMPORT_MODULES = ['py_builder_signing_sdk', 'py_builder_signing_sdk.config', 'py_builder_signing_sdk.http_helpers.helpers', 'py_builder_signing_sdk.sdk_types', 'py_builder_signing_sdk.signer', 'py_builder_signing_sdk.signing.hmac']
IMPORT_CHECK = r"(?<![\w.])(?:py_builder_signing_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_BUILDER_SIGNING_SDK_HELP = [
    "# py_builder_signing_sdk - مكتبة py_builder_signing_sdk للغة APL",
]

_PY_BUILDER_SIGNING_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_builder_signing_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_BUILDER_SIGNING_SDK_CONSTS:
        return PY_BUILDER_SIGNING_SDK_CONSTS[word]
    if word in PY_BUILDER_SIGNING_SDK_FUNCS:
        return PY_BUILDER_SIGNING_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_BUILDER_SIGNING_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_BUILDER_SIGNING_SDK_TOKEN.sub(_py_builder_signing_sdk_replace, text)
