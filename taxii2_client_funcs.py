"""مولّد تلقائياً — مكتبة taxii2_client لـ APL.

مكتبة taxii2client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taxii2client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAXII2_CLIENT_FUNCS = {
    "تاكسي_2_كلينت_ف_20_ابي_روت": "taxii2client.v20.ApiRoot",
    "تاكسي_2_كلينت_ف_20_ابي_روت_جلب_ستاتوس": "taxii2client.v20.ApiRoot.get_status",
    "تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش": "taxii2client.v20.ApiRoot.refresh",
    "تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش_كوليكتيونس": "taxii2client.v20.ApiRoot.refresh_collections",
    "تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش_ينفورماتيون": "taxii2client.v20.ApiRoot.refresh_information",
    "تاكسي_2_كلينت_ف_20_اس_باجيس": "taxii2client.v20.as_pages",
    "تاكسي_2_كلينت_ف_20_ستاتوس": "taxii2client.v20.Status",
    "تاكسي_2_كلينت_ف_20_ستاتوس_انتظار_ونتيل_فينال": "taxii2client.v20.Status.wait_until_final",
    "تاكسي_2_كلينت_ف_20_ستاتوس_ريفريش": "taxii2client.v20.Status.refresh",
    "تاكسي_2_كلينت_ف_20_سيرفير": "taxii2client.v20.Server",
    "تاكسي_2_كلينت_ف_20_سيرفير_ريفريش": "taxii2client.v20.Server.refresh",
    "تاكسي_2_كلينت_ف_20_كوليكتيون": "taxii2client.v20.Collection",
    "تاكسي_2_كلينت_ف_20_كوليكتيون_أضف_وبجيكتس": "taxii2client.v20.Collection.add_objects",
    "تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_مانيفيست": "taxii2client.v20.Collection.get_manifest",
    "تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_وبجيكت": "taxii2client.v20.Collection.get_object",
    "تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_وبجيكتس": "taxii2client.v20.Collection.get_objects",
    "تاكسي_2_كلينت_ف_20_كوليكتيون_ريفريش": "taxii2client.v20.Collection.refresh",
    "تاكسي_2_كلينت_ف_21_ابي_روت": "taxii2client.v21.ApiRoot",
    "تاكسي_2_كلينت_ف_21_ابي_روت_جلب_ستاتوس": "taxii2client.v21.ApiRoot.get_status",
    "تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش": "taxii2client.v21.ApiRoot.refresh",
    "تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش_كوليكتيونس": "taxii2client.v21.ApiRoot.refresh_collections",
    "تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش_ينفورماتيون": "taxii2client.v21.ApiRoot.refresh_information",
    "تاكسي_2_كلينت_ف_21_اس_باجيس": "taxii2client.v21.as_pages",
    "تاكسي_2_كلينت_ف_21_ستاتوس": "taxii2client.v21.Status",
    "تاكسي_2_كلينت_ف_21_ستاتوس_انتظار_ونتيل_فينال": "taxii2client.v21.Status.wait_until_final",
    "تاكسي_2_كلينت_ف_21_ستاتوس_ريفريش": "taxii2client.v21.Status.refresh",
    "تاكسي_2_كلينت_ف_21_سيرفير": "taxii2client.v21.Server",
    "تاكسي_2_كلينت_ف_21_سيرفير_ريفريش": "taxii2client.v21.Server.refresh",
    "تاكسي_2_كلينت_ف_21_كوليكتيون": "taxii2client.v21.Collection",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_أضف_وبجيكتس": "taxii2client.v21.Collection.add_objects",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_احذف_وبجيكت": "taxii2client.v21.Collection.delete_object",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_مانيفيست": "taxii2client.v21.Collection.get_manifest",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_وبجيكت": "taxii2client.v21.Collection.get_object",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_وبجيكتس": "taxii2client.v21.Collection.get_objects",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_ريفريش": "taxii2client.v21.Collection.refresh",
    "تاكسي_2_كلينت_ف_21_كوليكتيون_وبجيكت_فيرسيونس": "taxii2client.v21.Collection.object_versions",
    "تاكسي_2_كلينت_كومون_توكين_اوث": "taxii2client.common.TokenAuth",
    "تاكسي_2_كلينت_يكسيبتيونس_TAXII_سيرفيك_استثناء": "taxii2client.exceptions.TAXIIServiceException",
    "تاكسي_2_كلينت_يكسيبتيونس_اكسيس_خطأ": "taxii2client.exceptions.AccessError",
    "تاكسي_2_كلينت_يكسيبتيونس_فاليداتيون_خطأ": "taxii2client.exceptions.ValidationError",
    "تاكسي_2_كلينت_يكسيبتيونس_ينفاليد_JSON_خطأ": "taxii2client.exceptions.InvalidJSONError",
    "تاكسي_2_كلينت_يكسيبتيونس_ينفاليد_ارجومينتس_خطأ": "taxii2client.exceptions.InvalidArgumentsError",
}

TAXII2_CLIENT_CONSTS = {
    "تاكسي_2_كلينت_MEDIA_TYPE_STIX_V20": "taxii2client.MEDIA_TYPE_STIX_V20",
    "تاكسي_2_كلينت_MEDIA_TYPE_TAXII_V20": "taxii2client.MEDIA_TYPE_TAXII_V20",
    "تاكسي_2_كلينت_MEDIA_TYPE_TAXII_V21": "taxii2client.MEDIA_TYPE_TAXII_V21",
    "تاكسي_2_كلينت_افتراضي_USER_AGENT": "taxii2client.DEFAULT_USER_AGENT",
    "تاكسي_2_كلينت_ف_20_MEDIA_TYPE_STIX_V20": "taxii2client.v20.MEDIA_TYPE_STIX_V20",
    "تاكسي_2_كلينت_ف_20_MEDIA_TYPE_TAXII_V20": "taxii2client.v20.MEDIA_TYPE_TAXII_V20",
    "تاكسي_2_كلينت_ف_21_MEDIA_TYPE_TAXII_V21": "taxii2client.v21.MEDIA_TYPE_TAXII_V21",
    "تاكسي_2_كلينت_كومون_MEDIA_TYPE_TAXII_V20": "taxii2client.common.MEDIA_TYPE_TAXII_V20",
    "تاكسي_2_كلينت_كومون_MEDIA_TYPE_TAXII_V21": "taxii2client.common.MEDIA_TYPE_TAXII_V21",
    "تاكسي_2_كلينت_كومون_افتراضي_USER_AGENT": "taxii2client.common.DEFAULT_USER_AGENT",
}

IMPORT_MODULES = ['taxii2client', 'taxii2client.common', 'taxii2client.exceptions', 'taxii2client.v20', 'taxii2client.v21']
IMPORT_CHECK = r"(?<![\w.])(?:taxii2client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAXII2_CLIENT_HELP = [
    "# taxii2_client - مكتبة taxii2client للغة APL",
]

_TAXII2_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taxii2_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAXII2_CLIENT_CONSTS:
        return TAXII2_CLIENT_CONSTS[word]
    if word in TAXII2_CLIENT_FUNCS:
        return TAXII2_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAXII2_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAXII2_CLIENT_TOKEN.sub(_taxii2_client_replace, text)
