---
title: "gettext(3): translate message - Linux man page"
source: "https://linux.die.net/man/3/gettext"
---

# gettext(3) - Linux man page

## Name

gettext, dgettext, dcgettext - translate message

## Synopsis

```
#include <libintl.h>
char * gettext (const char * msgid);char * dgettext (const char * domainname,
const char * msgid);char * dcgettext (const char * domainname, const char
* msgid,                  int category);
```

## Description

The **gettext** , **dgettext** and **dcgettext** functions attempt to translate a text string into the user's native language, by looking up the translation in a message catalog.

The *msgid* argument identifies the message to be translated. By convention, it is the English version of the message, with non-ASCII characters replaced by ASCII approximations. This choice allows the translators to work with message catalogs, called PO files, that contain both the English and the translated versions of each message, and can be installed using the **msgfmt** utility.

A message domain is a set of translatable *msgid* messages. Usually, every software package has its own message domain. The domain name is used to determine the message catalog where the translation is looked up; it must be a non-empty string. For the **gettext** function, it is specified through a preceding **textdomain** call. For the **dgettext** and **dcgettext** functions, it is passed as the *domainname* argument; if this argument is NULL, the domain name specified through a preceding **textdomain** call is used instead.

Translation lookup operates in the context of the current locale. For the **gettext** and **dgettext** functions, the **LC_MESSAGES** locale facet is used. It is determined by a preceding call to the **setlocale** function. **setlocale(LC_ALL,"")** initializes the **LC_MESSAGES** locale based on the first nonempty value of the three environment variables **LC_ALL** , **LC_MESSAGES** , **LANG** ; see ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* . For the **dcgettext** function, the locale facet is determined by the *category* argument, which should be one of the **LC_xxx** constants defined in the <[locale.h](https://linux.die.net/include/locale.h)> header, excluding **LC_ALL** . In both cases, the functions also use the **LC_CTYPE** locale facet in order to convert the translated message from the translator's codeset to the current locale's codeset, unless overridden by a prior call to the **bind_textdomain_codeset** function.

The message catalog used by the functions is at the pathname *dirname* / *locale* / *category* / *domainname* .mo. Here *dirname* is the directory specified through **bindtextdomain** . Its default is system and configuration dependent; typically it is *prefix* /share/locale, where *prefix* is the installation prefix of the package. *locale* is the name of the current locale facet; the GNU implementation also tries generalizations, such as the language name without the territory name. *category* is **LC_MESSAGES** for the **gettext** and **dgettext** functions, or the argument passed to the **dcgettext** function.

If the **LANGUAGE** environment variable is set to a nonempty value, and the locale is not the "C" locale, the value of **LANGUAGE** is assumed to contain a colon separated list of locale names. The functions will attempt to look up a translation of *msgid* in each of the locales in turn. This is a GNU extension.

In the "C" locale, or if none of the used catalogs contain a translation for *msgid* , the **gettext** , **dgettext** and **dcgettext** functions return *msgid* .

## Return Value

If a translation was found in one of the specified catalogs, it is converted to the locale's codeset and returned. The resulting string is statically allocated and must not be modified or freed. Otherwise *msgid* is returned.

## Errors

**errno** is not modified.

## Bugs

The return type ought to be **const char *** , but is **char *** to avoid warnings in C code predating ANSI C.

When an empty string is used for *msgid* , the functions may return a nonempty string.

## See Also

***[ngettext](https://linux.die.net/man/3/ngettext)** (3)* , ***[dngettext](https://linux.die.net/man/3/dngettext)** (3)* , ***[dcngettext](https://linux.die.net/man/3/dcngettext)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* , ***[textdomain](https://linux.die.net/man/3/textdomain)** (3)* , ***[bindtextdomain](https://linux.die.net/man/3/bindtextdomain)** (3)* , ***[bind_textdomain_codeset](https://linux.die.net/man/3/bind_textdomain_codeset)** (3)* , ***[msgfmt](https://linux.die.net/man/1/msgfmt)** (1)*

## Referenced By

**[fwprintf](https://linux.die.net/man/3/fwprintf)** (3), **[locale](https://linux.die.net/man/7/locale)** (7) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=f84f791c51db99ea9c5ef8f3388e052c&acid=35131&data=F1gSHMA11OmPEvQA53oCG0LWp_Z622U4Yp-ykKDSMPBEP4UVbBRCI9ZOghVFkFv2pagGVHK886PqTMPP2iSm750WWiBLPzu8XH8Tpj_AnCPxBQwL1NsfwNbf7ui4cowrGHkBu8O7dLASCj7-AEOrHgGDQvagoSHChptUjfFlVBf7KR-EuzeWuawIdZKjw2G5OxPXmjiRN6Vq3g7RMIqIv5T8pCjXHgvHNQwPPIFu0btLMPkit9KtJSzwG3UHK0Zc_OXi6n5Nrs1BhiTQxdBmyZxEMzZxw1KDY5VyQMNrF3QtmiKhnsdj9n39gYQlIivSAZByhcj7ylqrba9q8KE9TI5RTCDz24AazWttGv42lBeNuMJ0Mw4E7XGUQH5uacllrKwdOJdWW3-6jBDhF1fvAM4ZWbAyz46pq2zw_JhxJjuYMPtox73TXkk-hGvTKodYbUEjiv8QU_yXQocRFyNqoDoQmNSLo9J8-WkNaaZwcns6vmeCHOCbG9jJdfb9xKPfQx9JHY80X0TPKKRSHVU5w18UxAfB3q0ZeHJXQKu1Qt0vs7CZis97wAoPo-hhdzq9IHVSTgMjTV_Kkd-A8b-MKTRisdSFdc3BhsdG6UnaaizKj6jYBkmPrxqOYjsG2b9Q7NbIY7OIWG5bQd8D2PXG4Oxyqk99xf3UcAYqJrT1N_AxuMNPAcbXnxdGxG17VRhq589OxVZ6Xj8ZXSryXu0c5hTvgjZXzokCdkZWAeFTUW2s483Fg04ilLzO9iE9nIhFXngOs05pZ7qt865_c8h-aWiPZwnh7yY9kPbBn1u1vPvoPyCikx9oE8P23OWgJjRC5GXilvvyGq7ZdM5GQEadjyBngBv0lSv3TpOMvscHgItHlNL3-9_TEaH0hWTZTz8f0cHhc1qb6zbe7C6fBJ5O54a-xX-yHcuJdiY9vnMU0QwChAsSOFDFyVvWr--M1yJbzP81PvOeSbI2e45wQu4ot-ryAOcInmFVN1k95l9Wr9J_0DP6GTPg1EKkpglrGiih8P1N8q6resENKzkJ7X4bJXqYSJ0bIaNA1GbWPq9vD1ROqIT-79jGj_MjG7sTnyUkDhXKcmD_yeauZrVbRD3O8KIm8AzXI3PWglIifRZbvKCMyi5wGqEvUGmLW2uFYaT0scjfM5f8bOZGSoFdFgVh2FoxMaKG6hHDPkVaCRcvaXeMXsUuUrFjEGFug8rN8f0efaUs3LGBNesZQgh3e6Hud7fCXS8YAZV1WP_lHt95ohs25Wz3pimVaobHs6YFVbyteeWdD-oOl6liVzaN3DvDuxRXgx8TeD1_Waer94HS1BNsggwernDdGSaxRDVOeBUBTYCOXaitUfZm8T1W2Nq7t-Bbz_24C4J6yBhrAV-S3b4qmgZ1XXkUc-smIGUc_caeXntB4ppNmSPcn23vQAdxVljj6dpT9tcKW7retpf3a8LUy5PqMY-rrPLxQabWTLQakKXL8WatSwA7ce4Wt729O3sR_0PpUuhfy6WqF2RZK9vIqJAo-kMlJWC1Rg1OYjQ7HtlGBkhPlrECBUAhHXNFiKUzT2GOK_yG4t-hFrlCk-ua3kPP57d0i5gTUCISbFFuCHXovDzXxx7Uucbn-SaZkkQ0xgX5YlfrUtTE4J9sTB3YeCj3ZolrBlLtQWb3CFYQtCt6Fabg459iOfzdN5M0USTJIsShDseWnjFJmo7Mfj176Qgzmna4AYJKmsfh8WHcpZ_X8kYqNq3E0oSHdWI-1GSA0UTAFkiDm_B8qBy6PJSQqAC3DodCVHy3NYvH9WkBGpn9myIKnLMgutddrnQOYF6XaA9a0jHKoVKte6sKH8c_o8GAKUdwmWObo6A6L6nRacU0yAfHJSrZ5t6-owDyOwWgxDGMde7sf7N9sviEKSeUJ6lmIQnkEWJlAd0Nx9ijhQj9G1NFE8fAinzJwBTATmzFd2_v7HvaWNVEleRJTq5agY8HZ7qZUo5-8MEzzt2Xr92Faunb_FfUpFVYeqk-cN9hgr88ncniJiRdkhod6REM4F-KNq5Dkxej55MmpRjC-Tnz02FCoTF4e0grNVtkzhh2JeiGX1_UR0Qa920P55n9tHBB6sb-ST9kqGDdClBq9pNOv4Yd6gBLfbOzBmsQBVjyACEW1L2boQWHV_t1RwVn44zVAQHmT4xiQk6kPQTShPma2-iWSd43w2Ri9LnMNuK8zZZNmdFlYB49oslOBBN9IMEtww2u1eBPnI_r53bIyXI6MIiqjWEmhJRKiQP6oQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010986&tid=102&gprice=gODycLm-lx-BTDoFnYqf_wkqswBeIzUOFoIMebgrhiw&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCqnrOiH4CasLUMt6ckPIP44Kf8AmltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTTAU_QWSQsst7NoNHeYw3TGzhkfpFcjybzlPabWf36op30rAdE7Ep5hLDDkBWERamO-MzjatMIyGSuv_Cuf80nf5KikGjJ5mlBZ34bO4oTL2MpKtPldZw2bXNNMD7_OglQmlNv-RsHHvfenviOx0hkrXPM8QvzRyn_XJbCKsKUdTSKu5zm2VqAb2gaEzQwEcKb5tzi1iBuB7JH04Ij8SCkD_lzkWu_O2ZjbWg6k0xvjnU0uVRuLAKyLDVqRRbm4lgkbrqQgenzgupSmpOs42Zz9z7PldaABtTqmpKQze2Z3QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOliLoI36yLKUA_oLAggBgAwBqg0CVVPqDRMIjr-N-siylAMVXg5ECB1jwQeeiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnjehSuB0C_QBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_3MhjYU6apYSaf6Nrd9opgjMgr7Lw%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=f84f791c51db99ea9c5ef8f3388e052c&acid=35131&data=3XprMY64UXLlGrzAIrd6YCgQ_5YvwajQpeEDzYRg1jfNEX8skWd6gBP9RvFu19TJ990HHRXXwoOX52jMKeeHWVbLzc9Oa9MnvX2AZkg9r_RFQinFVUVF8T86FToQ8HTwe5T9ufkyWytCN6Xl6DLSiMHN_ZRj87FlSneajgww5yvvziAxVuysG5Om_Ee6YC5ifDlGFj6mY9PWpCNuW5K22lOgiJbsODieEgj4zh_8TaDzTvPy_dHjxM3gWeWCkMumNOKvutznhKUDIWKeptyG3PQUv6qe9Z7blMjtqS0HX73Yn8OeNoZPIC_Cs647gQLvc6x1wO2d8BkCgLUlBbLo8gmDKeO3OSJBaSwgXpOqBJ_-yWJzN-LSO7VILyrnXoKFtyjwSjsf0Xr6AOgQWTscaEzC7iZXc4R7Roud0-CIOj6jAPD3EaNBbr-gcDLVf-lTtWxzQu2Tl6yGKdoMa07h138FiF24xi7l3RiwBgBu9usmLPHKhRXI7Eg4JkLasHtzj8lxykACQy37c2VKFfgs0ftHn4vDVSIKBeeJoxNE-apNCoPUnIEiAU4xgsMF5rHfHFUyVBFF9jQVd5zM00brklwitr7Nho97llerXH9Mt6u-3-l8f158l1zkKvgkRoU0F-0LmA8OH_nWEuJcrf3Jbb5RvaNUv2hxnOMWedIhj5eEEjtDWFtaXMuM-y5VDFrx3eUFIYn0wTsWdSJyPffv8tKMRcfQZThL9lTRwpJkotFFPRkMW1RJw7PjCLwlAz5-6JVou70hmezK6YsX6wdrzQOc-QgJW_CL27YcgaHnV-G04fwJAuy21iyNmapWWLUnUlzOt2NpeqmUjtTBpIh6eCseoMxm5NMwTIveS_8-GdsEYhKiZ2c2vET5Zhxp7l9_qyTKiRfVvkFSOIy9FbT6EnJkeLuti4JqiS3wNzuputJV15C4LTLirpa-H_gF1eEW8cs9nmg8LlTgT6TQaTKd_lRdCpHCcsIvm1FDK9ppXFeHcLqtwVpDwgvYLOJkHGLok2WDBs_u0zUSjqnD25suKafs4SSVCyJFtOE9uFPETBxjOpzKrp_7peqJ2zKb_3L58Simcq_UJUFOAhgaJnX-xOH-KsXg7MAqb2z8sUqRwnaEgQLEtUd2krFJijhBPH8GDC-0VFsKJKx6vn2TZvq5ZliXQC9xU5RhfRIj45YOZFJmRt7TlQu-9egcyxQEAOOIBya9oh_VlF4HDuSB_0jUUemAN4d_WUaIesiRiKNQPhezOuq_aABvZCIkAEjotB9M3Iu4fAlPs1pyA0S2YzCWmBfSVSGp63iIrLCyzHNDIqjcp9_apZoJHlBpb1kG-Nln6YbCZM0m7LnKIp2zVAug6IlgdlQDuFsLgYGtuL4yReTQmLP0aVIF5BB1QrqSEslih-OjT_3Sz43kzkpwQghOuwM83ZoWQw3pfbLHexuW_5hUGcZjYwU4o1UrrxrTPyFuMvUCN1H5pDQaKkJLGc7njuIGCAjdG5CrRJ9Tgub9Jf3Rpah2wkcnkBBvf4O5Cqkkd7KGR6yYUMmM7Mq_QXDeWWeJ-NdfjZH76DHCB0dNFWTFho9LdOVQPta_HWsg2FKusbP-w4EwNCrWVH8iiVKEjalURK4d9Y8bvMGDA7uebWLxAwjA5alCI4s4NeUDQiwYYYFlyUzwDq9Jjuo5UZcwL8Sl1jtqpxXraHENQiiKnCyJqC5O2sShIHeq74QNRwglx6mK4Ar2CeKGLO0IAGM6SQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010986&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS0G-mP3nOh0YuwbqS7u52TIj5UlcJeamd8JPnsPfgGcaEUCr_B9XHzFLDWvArwUaOnSV6EMMSXpraCnZ8P-r8URA_CtA)