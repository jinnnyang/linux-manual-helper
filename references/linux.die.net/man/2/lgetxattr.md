---
title: "lgetxattr(2): extended attrib value - Linux man page"
source: "https://linux.die.net/man/2/lgetxattr"
---

# lgetxattr(2) - Linux man page

## Name

getxattr, lgetxattr, fgetxattr - retrieve an extended attribute value

## Synopsis

```
#include <sys/types.h>
#include <attr/xattr.h>

ssize_t getxattr(const char *  path  , const char *  name  ,
                 void *  value  , size_t   size  );
ssize_t lgetxattr(const char *  path  , const char *  name  ,
                 void *  value  , size_t   size  );
ssize_t fgetxattr(int   fd  , const char *  name  ,
                 void *  value  , size_t   size  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CGx3dj8cBaumaJLuhjeYP5KiGgA-oyt2ChwG-6pb45hUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3AFP0CyRQW2bxZejDwaah2Cej-EHRsaoKjxxIEeAImgo7fvIQBlCRa5gGwOeHlaEGu5q6xrl2g5niAH127B6md_CbUHtXqFvVQIQJIT17KRFKSMumpPtO8UbMSprwX9VDdMRRhlj-xTOvnP37AgKGdHQIsHybIh6AA1PUKo-yRUViPsQujddtrl0BaXsAy6i5EwOEOr28BTxEPOBi-efXr-3eLPKXZ4URwIOBy1hMaWVTtvdFawfn5HiH2eiCeSjm7HPJr_nch8mbiaACfj789jXONrGqSjcnaN-1zi8wASs6eaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_oa6upqxlAOxCVapuMwZBruYgAoBmAsByAsBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMIw6K7upqxlAMVu1DDBh1klAHw8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMB--UASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIqZ67upqxlAMVu1DDBh1klAHwEAEYASAAEgJNRPD_BwE&num=1&cid=CAQS0gEABaugfbJJ0qT4NnVcIhaMRR46li1NMTLSON4f2x2mCIfhzRYdlKJ-hiF-KrFaoLGFw_xSC5JCPtUdLQ74-lOAmtxpfH66NjD9CF-2bf8KoA3nhSxqg3lMWQmm51tAhX6HPtleBEFGaATze4C1LDCxuqBpwtrA_tI4R-3eqofZDlfFpha8MLMUqCQP3mvJjk58IaPiWaXG0iTHakJaL28wyWnnbEndNWGBbwudVBRw437M9aRkFPhkTx64wlioODQQFiXGfTsh6hcq3dqw1Mf27gIYAQ&sig=AOD64_068r9034QdYogC0X5zfgDRQ3M6iA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269420%26utm_campaign%3D23535535876%26utm_content%3D805129866841%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIqZ67upqxlAMVu1DDBh1klAHwEAEYASAAEgJNRPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWwiFFdL_AlHsX9alETxyLIw3uhiNQimgwRQSsycf4wnO4Nk-4VGJrApHkH-nKlHtcgTQzqwymwlZkwrWpKurhonptTrBqGT8g2nlONaKV1lb3VGQcG7da_3wYXoJmT_1gPaX5WluGv4QFNyEiLf7TPiSBTbfVFQy7yzJxV0nzd0IVOtHAkkNWCuQvJgv5vhseDEsbEM884PbkZNNnlaFjsl7vXHbYrRFxsRSoCHB8OJro8NX020U1e8peg7Ig7rPcEwRDoOz7J_Ry8t8wr_1RJILaticLuqEWp073xeRjQAnv-9BjNh3xMX2P-snkC6j8Sb6PBE31JBCNfokJUBunzOWCwiX-LgxnQI1oRKUOhPka7xg0CyW_uAKXK60hVUpj3l72t8Rpn96FS6zv-QA8yOcCel_35bM6Nm-_lQwvI2sjT5U5fouJ5Jo7xQH7w0ea0IiHgHqlLqnnqa2Uwzqswn6hTXXAMrt8mJbG4jQUlQmw6Yh_WdX_yVrLwDmst24c1fbOscFB4plauKDfDvQweUpiPqPEafg-nXyvFy5RDviG3sqsq9WkTdWCPLsxQ7Vmd1efqUM84nOuBMh8NP0CqkVuRig5dn6ZUoLoHmk7TJUrRDeqgJJcZQEw3lbBxN7nmKlWpnQQFhGrsmlcz7ScrL9wTd_KVvozrNEnQj1bDSdjZL2ARwKA9REwLo2H7QbWK7SVHt6wCer_2RdmQckdakwpnEorKwbOEfoR3y0uuEuuTQDakatGjx1QeSCVb45U-Tkiv3U96Sye3CkDkS2W0vElQLoRo7LidBTu-JCA5CWBrw3nzrW6LxaJ6Y3GalWrWuapfvEaidfkXQ0ep5Nya4d8WgFxrAs7GW_1ir4-xUMOjkhh1zNb175dAgXJ9u4Qq45-N-vHEsiAKDPtYeJ7NYcgwom6d9x6n5aTl4qRCDB45X2yxZnB884AENV3YA6r_f8-mUJc3bAigqZlu6uC9FgGXBCCrMic4kRj8axBFeSc1WlWK9LU1E_O8LoZMLM4QIGr4MV6wgJ16ZK9Z7au69lvhx7qALoHUGSPKbCc4YrNBaDC-2dzjojODWL_BRhQtRDojWL8GR0Lx6xkItY5xezfkPoUX6u7WHbvCGpvLljvq_hHJyODiGCkK-luB4mDeUXuTyk_tskBSaoO8UrYKbGpGGki4pjUUJ9swu57XB0qypOpfzrwaAO0RSRBHF-5Bi4-MY4M9qjKCZDpZDXrxmZwPaZrima2mmK3OOQoeFh3pxYiaJFKjHSrbVdvXvaufaMJLVu5QPV4S9eF8Tp6HQtiiGDerpOvheKjFiVo-9IlgLFLtxh13uOvDSDTMTcwB743sRzwyaUOo9r8ydiW7l_pdVjf_TA5HeV7wnmHXSXCgwmro5OrDMJMbOouftKK_P7_XFRTpYlHyjG0bmKFS4AX4TE9nkHcOI4ffQsWktUsNGh89zsRDdfuhTZTXXy6poUXCs08JZNnj3MxWN52Wd63jc4tiHeiHygPsD-U4n87f2UKXP1jxhMVHskG2udjhY5XppM_LMszygP-MlaxszxRfemmtPJ7i3AZZRgNYqIxfmobGRlrYeqJw2YGuSVBQd3R4O37x2GcTQQhdMkCqfzoIEOXKa63vWGKEVg4EL2XVJL2BhKgdkKHHokhKm57QqGDvv66rZukFF9SCURn6-QrWJ07FiXoH0CTFFXGEXUWOwNRhMUhYaAL94L_H3zsyhdmeJR046EZ_-nXLHDazyml9RN5uNNlRc6jr-2Nn-IcE-MRKmr9ss1RwbFY81UkxSx1BWjHOfQu1gScA_Plripj6ubmX5CyB-USLRprjIkK5BkZyYQesJvsAkLpzJPg86WG21M6Utkwb8V3uASPMZwYCmXUnAExoC01tXMNvq6aH-zV-G6STYCflsphPII25Georw1oL3Hg40RH2cKtED1CgFrcSBd57VwAed5eSPqqA7y6ihjlnVgxE40wVd3bpuUhiVUfIrzkXaZmcnyxF87i3WqZ46aAd-IBNQn5quPT7xrvss-YEOPeRUxQ27hJWXI-LmAJ_yyR_Bk-NF9CsGSBqUtCnUyj59NwUhCHUO5eWEy9NgC8X_462jZqRFDsB8dNbXQbLWzIBUoPATKbAnFUvmfBzYMzAM4tCdFwRatkxzPrTZrvyPVXbA7f_pkIhU9oQM3Po2eer27IkLL9Rrk89X1eamNi0k8YRMtzbxMb8lS84wusXrJ8q4dPo9Tqp1esRNBT6sAepYThrEaCEFGb7ues3HAtjoEplZen6MOb0cvhASKGXmJSyZyn9kLI0LGxqsVeCtoykiH12aKQ0k-YSYBDFYlLolG7w5K5-u3-rbs1YxuUBp8vk4zcRAF-xRg0X8u869pI2Z5xNBYp3Y3dGjaE&opi=122715837)

Extended attributes are *name* : *value* pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the **[stat](https://linux.die.net/man/2/stat)** (2) data). A complete overview of extended attributes concepts can be found in **[attr](https://linux.die.net/man/5/attr)** (5).

**getxattr** () retrieves the *value* of the extended attribute identified by *name* and associated with the given *path* in the file system. The length of the attribute *value* is returned.

**lgetxattr** () is identical to **getxattr** (), except in the case of a symbolic link, where the link itself is interrogated, not the file that it refers to.

**fgetxattr** () is identical to **getxattr** (), only the open file referred to by *fd* (as returned by **[open](https://linux.die.net/man/2/open)** (2)) is interrogated in place of *path* .

An extended attribute *name* is a simple null-terminated string. The name includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode. The value of an extended attribute is a chunk of arbitrary textual or binary data of specified length.

An empty buffer of *size* zero can be passed into these calls to return the current size of the named extended attribute, which can be used to estimate the size of a buffer which is sufficiently large to hold the value associated with the extended attribute.

The interface is designed to allow guessing of initial buffer sizes, and to enlarge buffers when the return value indicates that the buffer provided was too small.

## Return Value

On success, a positive number is returned indicating the size of the extended attribute value. On failure, -1 is returned and *errno* is set appropriately.

## Errors

**ENOATTR**

: The named attribute does not exist, or the process has no access to this attribute. ( **ENOATTR** is defined to be a synonym for **ENODATA** in *<attr/xattr.h>* .)

**ENOTSUP**
: Extended attributes are not supported by the file system, or are disabled.

**ERANGE**

The *size* of the *value* buffer is too small to hold the result.
In addition, the errors documented in **[stat](https://linux.die.net/man/2/stat)** (2) can also occur.

## Versions

These system calls have been available on Linux since kernel 2.4; glibc support is provided since version 2.3.

## Conforming To

These system calls are Linux-specific.

## See Also

**[getfattr](https://linux.die.net/man/1/getfattr)** (1), **[setfattr](https://linux.die.net/man/1/setfattr)** (1), **[listxattr](https://linux.die.net/man/2/listxattr)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[removexattr](https://linux.die.net/man/2/removexattr)** (2), **[setxattr](https://linux.die.net/man/2/setxattr)** (2), **[stat](https://linux.die.net/man/2/stat)** (2), **[attr](https://linux.die.net/man/5/attr)** (5), **[symlink](https://linux.die.net/man/7/symlink)** (7)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C_5Rfj8cBas_6JOu3geAPtpfzYajK3YKHAfHOxoPeFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTcAU_QKV2jFEQe26FpTsRWbEbmVbrO3IVkSGk0as6_e83zpoed68G-rlNarNqBu7LU5c5tYQtNDrlPkgovs05ZlvyIm5FihcGtNXc2--KZw51eHvKQBioadqD8JmcOaLPIy2AJ4eZLOXTdpCCeHUbGo44pY4oAPB6e8gFxzdgmUdvtODXnlby1FgYRWhYHt91pEc9Eia6fFwRhT1p0ubnIuGmw2YUJIDfFNktC_BXlJX_0z7rDhK7FPJ7roGA8rb53rSY4P4SnHIl5tIyuh4N7uuCLOHnJeB2MOYNcRD7ABKzp5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli86Lq6mrGUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwj3gby6mrGUAxXrWwAGHbbLPAzwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAAsBvzQBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIj_67upqxlAMV61sABh22yzwMEAEYASAAEgLygfD_BwE&num=1&cid=CAQS9QEABaugfTdQLlZcgY3GKD_bilzu3v8ORAr-MU_LKG7wEDXKCj_SG07H3V2ohr7Ocn5z6gPoV6ct60US8fOMK-n-6VCtTflXPegrAYVC_3MaSwjQWdXPyHw785spLpRVwglkMARz3vHiJ7zRLEJt1_taV7JdMPbKzlNZBgfUYy-RGAt1EJSIMnrC69rNephiUzqy-zpVroFCapa0LT9dJUvFHUGDtHwVYc592tiA1zM0P2ucZ566DvzC6TQNpPpn6cKLzOcxSH3z6fyMaHfVVvICyguIP4fAnJ0PLp8GFeBVYPy8Tit999ZUFJDv4uUb4aS1xgMzVhgB&sig=AOD64_00DARU8xdw9zCUi09oo5fxa8lA_w&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269420%26utm_campaign%3D23535535876%26utm_content%3D803330623665%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIj_67upqxlAMV61sABh22yzwMEAEYASAAEgLygfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX4YJmNBdSkLFOAhHu24_lcoIDI0lWOIC843323so-EarrR9JByPvwIFxUrtaA1TuBBcZJy35FRuX0C3N8SVHD6p-XAARkwzML0r-I0VRgvq70mWAb6CrmbhFGDjH9rNb84uiSYfAFnFs9jW8titHPRstSpxFm6hb3mZv9_sFan6JiANAG2qvYMspsxAaJ9gqnOvQiMlnYP1qOvk6GweZY0yCUbm4YQgYAEpe4vYfrIGQC61KBMJmI_C_0Mh_70nwFSN128hFwdlus_9INVfL9BxXw_X_kOHBV-j4_jQRVe0ZdRjBkV8rGanuOm4ojistuOQGdHffuwRWqVn_ITARyGgNW2Bq4T4OtStTVGSHwltDhzpeF0I5KSXW4vOhCLZYuEWaAmas1fhVFlCWkKEjbi4NA2FQnxEnBanL78xVJAyoCTCg5QSQ3UlVJ3N6P2whr82U2Vku3aPv-Jj8cWFIYJEvYLIZGv8BjBq502Xtq6z_xgOUwpSFfOM6baVEM3Zcs0YF4Zeanw0lFuJ0pBVkZ7PjEDxT6PN5SsExIzl2IVDTm7XIzBzcFRe8L9h0f6o9Ygy33QVCCWPMNmxnzipsm1o0XxOkg9Rcf7IfNPvXxPDoiBpBTTMQSOXo8gvXIBY94vDKgrFar9Ol1ridhecPbfPxvKtkwUyJ_xdXCLOJdKmHGtV_XPSs8F3Uxwh0qqrZA1GhuHXKJk7AjBXEfOqEyYP1VsB84lflhX753sPEkfRikjwSLf4kOxdzp5opUY3AtV1mE2B1_gGqZ2m1LkARR0mBJDeLlqe_0rP_mnu5VNdITv-Jlw8riur0gf0fUx_kFKFQ7i5PGT0WGPHg0eKQV6c4Xy0R3l8w_DsopyhcI1oORWgPwS3qaJog5qotcAGjp8IGqcnqOZZvl0Cwyz_moZndB51t4jaG_yr5IHpMk_YS6GDhSO9423p6nH1pm7hxNoOWt9vuxcTm-uiPLBmSNMqywY6YHuzVsWXqRAth5AD8yJvqBjsFAPplAfKf8DXUZH2122MEkbHPQ2Q6Yzu9nZrgbzD3aQTkjmzjU3v-YALvC5sHjbWnauoTiF5kcAlh3saDL7lRoumWqNfCniOdwlw5rf4bDArszZUb2nB96Z6ZD2Kz0fhCgp_34DKaaDqJs7XLJR6NsJ6NgJhZ02d_MQIMAfN4nLxnknMwuOb55n-GJzYj1KGu-U9Ge8Anrew_PDWw4ve1Tz8z7bXaLIHU7wAOzg-absXZsk_IE0o9vHZAAmU--jwDVUHgtbGHINUbSYVvZTOGz-Q3FyS49Tkr5941I8tQj879RH3f5Zii4hRiZT13MKUax21PeEVB28s3Oej7KImUH9WKe07gP_VmFte39Vp_MDMVRW8uXHHsFdhYvpvk66sTBWq1wzCXxdhYkPleSjocbX5fiWKkur9dldB8fBfLat_VL8l3U1KTS9sTM4XoAt9XOGNTPLzi__y-_l0UDXWWnXhI9fUkVdAy0FUAzWRjP8HqYaRd52U-gGCSMnwqKx5DcUulsSMIU3HnKRuFh2DWUNVbGYoM2Tr3CYB_AaqKdz3QJASrtDPrtjAnrb-5bOcqao7gR13Y2KeAkF6-me9jCYw5Yt59app7BIYkTYy6rSrB4YiujtTlYwcB2yZxVT0SqOyw0OjN_zJMg_EpkU7_5nNxV6Y0heFS0_Ew9QxXkZ6PFjkdNA4fRPbdsiuZfaTJkxu6zCbR4gqc6KnXUQvk29a59zNZPQj8OWkJElzc_OH_Y3lGkQ4cK-6KvaL4ruIAZOWrimmSezESHZPuslzxz4HPOu6wlkgwu0jfwKCz1u99hCPq0vBeUo7VzlxuDRNwcBahLTyZx9tjCAqMsugorWt2pNUyaPuLgBicasa0l0phakYBUG-SDhHD-wHEVZnHtVTuhVlSWi22G9QKAHXyxya-qTPddSUXciJGDo7jK8TiOdGoVhmL5gFYMzn2Og6ZUsKOhIvwd7NskuAQDfKvozheXePKFUpK9_tethA-Z_pMDrP4OAQrjhCQC1IOQ0d05EBV6A1znwS1d9r_9n8bMhPspRxM_UzJ-rqmFjSKpoheESCAfv-rYPAcpvt8Ozt-oxFIhD1mfoE4nnErhlz5uKP7g4XM8FQQFD1w0PNDYZy3gEejJZX-Efbc2GVccQJicV6cCtE4n9gZOuQfhtI2UwBFiAgCJXxDOzpbrn_laSMu0OkcwiKhSiI7P7ieMAuBNK6Xkj2GqrZyD7Op2JqFZ_M255XOyd_zWdiypfjTYTgnUyrYTR8pKgFsvWRFN5RzXCB2r5ZujJ9Rk5E9izalqKSILuEPDoWZDyliVrnxXQFdDuQX1LkxS0ieAmOnUe1TrUc3RL85GTbRufED6SlSvgupVoGpAgKEvE2bEOhSeRGpnXpzllZpaMhQdh4w9dXTu0JxYjrb39882C12Zvqchc_kko9gaUjEwea0Kt&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSchk8ej1xYQ-e-LMa0dxKL7Esh6fR8H3VtMasWc6GU56cX9IXwwgLPPuLCq-N7UYw1LYlNCqZnAiU4-nS6EmS8IW4lbw)