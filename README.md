# مكتبة taxii2_client للغة APL

مكتبة taxii2client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `taxii2client`.

## التثبيت

```
عمار مكتبة تحميل taxii2_client
```

أو من داخل مشروعك:

```apl
استورد taxii2client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `taxii2client`، فلازم تكون متسطبة:

```
pip install taxii2-client
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 42، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاكسي_2_كلينت_ف_20_ابي_روت` | `taxii2client.v20.ApiRoot` | دالة |
| `تاكسي_2_كلينت_ف_20_ابي_روت_جلب_ستاتوس` | `taxii2client.v20.ApiRoot.get_status` | دالة |
| `تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش` | `taxii2client.v20.ApiRoot.refresh` | دالة |
| `تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش_كوليكتيونس` | `taxii2client.v20.ApiRoot.refresh_collections` | دالة |
| `تاكسي_2_كلينت_ف_20_ابي_روت_ريفريش_ينفورماتيون` | `taxii2client.v20.ApiRoot.refresh_information` | دالة |
| `تاكسي_2_كلينت_ف_20_اس_باجيس` | `taxii2client.v20.as_pages` | دالة |
| `تاكسي_2_كلينت_ف_20_ستاتوس` | `taxii2client.v20.Status` | دالة |
| `تاكسي_2_كلينت_ف_20_ستاتوس_انتظار_ونتيل_فينال` | `taxii2client.v20.Status.wait_until_final` | دالة |
| `تاكسي_2_كلينت_ف_20_ستاتوس_ريفريش` | `taxii2client.v20.Status.refresh` | دالة |
| `تاكسي_2_كلينت_ف_20_سيرفير` | `taxii2client.v20.Server` | دالة |
| `تاكسي_2_كلينت_ف_20_سيرفير_ريفريش` | `taxii2client.v20.Server.refresh` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون` | `taxii2client.v20.Collection` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون_أضف_وبجيكتس` | `taxii2client.v20.Collection.add_objects` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_مانيفيست` | `taxii2client.v20.Collection.get_manifest` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_وبجيكت` | `taxii2client.v20.Collection.get_object` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون_جلب_وبجيكتس` | `taxii2client.v20.Collection.get_objects` | دالة |
| `تاكسي_2_كلينت_ف_20_كوليكتيون_ريفريش` | `taxii2client.v20.Collection.refresh` | دالة |
| `تاكسي_2_كلينت_ف_21_ابي_روت` | `taxii2client.v21.ApiRoot` | دالة |
| `تاكسي_2_كلينت_ف_21_ابي_روت_جلب_ستاتوس` | `taxii2client.v21.ApiRoot.get_status` | دالة |
| `تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش` | `taxii2client.v21.ApiRoot.refresh` | دالة |
| `تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش_كوليكتيونس` | `taxii2client.v21.ApiRoot.refresh_collections` | دالة |
| `تاكسي_2_كلينت_ف_21_ابي_روت_ريفريش_ينفورماتيون` | `taxii2client.v21.ApiRoot.refresh_information` | دالة |
| `تاكسي_2_كلينت_ف_21_اس_باجيس` | `taxii2client.v21.as_pages` | دالة |
| `تاكسي_2_كلينت_ف_21_ستاتوس` | `taxii2client.v21.Status` | دالة |
| `تاكسي_2_كلينت_ف_21_ستاتوس_انتظار_ونتيل_فينال` | `taxii2client.v21.Status.wait_until_final` | دالة |
| `تاكسي_2_كلينت_ف_21_ستاتوس_ريفريش` | `taxii2client.v21.Status.refresh` | دالة |
| `تاكسي_2_كلينت_ف_21_سيرفير` | `taxii2client.v21.Server` | دالة |
| `تاكسي_2_كلينت_ف_21_سيرفير_ريفريش` | `taxii2client.v21.Server.refresh` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون` | `taxii2client.v21.Collection` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_أضف_وبجيكتس` | `taxii2client.v21.Collection.add_objects` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_احذف_وبجيكت` | `taxii2client.v21.Collection.delete_object` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_مانيفيست` | `taxii2client.v21.Collection.get_manifest` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_وبجيكت` | `taxii2client.v21.Collection.get_object` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_جلب_وبجيكتس` | `taxii2client.v21.Collection.get_objects` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_ريفريش` | `taxii2client.v21.Collection.refresh` | دالة |
| `تاكسي_2_كلينت_ف_21_كوليكتيون_وبجيكت_فيرسيونس` | `taxii2client.v21.Collection.object_versions` | دالة |
| `تاكسي_2_كلينت_كومون_توكين_اوث` | `taxii2client.common.TokenAuth` | دالة |
| `تاكسي_2_كلينت_يكسيبتيونس_TAXII_سيرفيك_استثناء` | `taxii2client.exceptions.TAXIIServiceException` | دالة |
| `تاكسي_2_كلينت_يكسيبتيونس_اكسيس_خطأ` | `taxii2client.exceptions.AccessError` | دالة |
| `تاكسي_2_كلينت_يكسيبتيونس_فاليداتيون_خطأ` | `taxii2client.exceptions.ValidationError` | دالة |
| `تاكسي_2_كلينت_يكسيبتيونس_ينفاليد_JSON_خطأ` | `taxii2client.exceptions.InvalidJSONError` | دالة |
| `تاكسي_2_كلينت_يكسيبتيونس_ينفاليد_ارجومينتس_خطأ` | `taxii2client.exceptions.InvalidArgumentsError` | دالة |
| `تاكسي_2_كلينت_MEDIA_TYPE_STIX_V20` | `taxii2client.MEDIA_TYPE_STIX_V20` | ثابت |
| `تاكسي_2_كلينت_MEDIA_TYPE_TAXII_V20` | `taxii2client.MEDIA_TYPE_TAXII_V20` | ثابت |
| `تاكسي_2_كلينت_MEDIA_TYPE_TAXII_V21` | `taxii2client.MEDIA_TYPE_TAXII_V21` | ثابت |
| `تاكسي_2_كلينت_افتراضي_USER_AGENT` | `taxii2client.DEFAULT_USER_AGENT` | ثابت |
| `تاكسي_2_كلينت_ف_20_MEDIA_TYPE_STIX_V20` | `taxii2client.v20.MEDIA_TYPE_STIX_V20` | ثابت |
| `تاكسي_2_كلينت_ف_20_MEDIA_TYPE_TAXII_V20` | `taxii2client.v20.MEDIA_TYPE_TAXII_V20` | ثابت |
| `تاكسي_2_كلينت_ف_21_MEDIA_TYPE_TAXII_V21` | `taxii2client.v21.MEDIA_TYPE_TAXII_V21` | ثابت |
| `تاكسي_2_كلينت_كومون_MEDIA_TYPE_TAXII_V20` | `taxii2client.common.MEDIA_TYPE_TAXII_V20` | ثابت |
| `تاكسي_2_كلينت_كومون_MEDIA_TYPE_TAXII_V21` | `taxii2client.common.MEDIA_TYPE_TAXII_V21` | ثابت |
| `تاكسي_2_كلينت_كومون_افتراضي_USER_AGENT` | `taxii2client.common.DEFAULT_USER_AGENT` | ثابت |
