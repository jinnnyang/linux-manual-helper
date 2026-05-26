---
title: "d2i_x509_fp(3): X509 encode/decode functions - Linux man page"
source: "https://linux.die.net/man/3/d2i_x509_fp"
---

# d2i_x509_fp(3) - Linux man page

## Name

d2i_X509, i2d_X509, d2i_X509_bio, d2i_X509_fp, i2d_X509_bio, i2d_X509_fp - X509 encode and decode functions

## Synopsis

```
#include <openssl/x509.h>

X509 *d2i_X509(X509 **px, const unsigned char **in, int len);
int i2d_X509(X509 *x, unsigned char **out);

X509 *d2i_X509_bio(BIO *bp, X509 **x);
X509 *d2i_X509_fp(FILE *fp, X509 **x);

int i2d_X509_bio(BIO *bp, X509 *x);
int i2d_X509_fp(FILE *fp, X509 *x);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CR87KJz8CatOtGeqTjeYP-dyewAuy8af2hgG288OEwhUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE4gFP0MfbZK-qZBu9_IgZCkvae-y5-sQpIv3WCkvMNO7iZTGknqoJRVpgUozHFOJbCvMDptnujwisNfruwejq0dK807roQOVtGEXDftdHgH_5oN7xYq-ePc-L9GYoA0NlEIZEqN1DSJv_6aRYJ6GLk-gJJSMSObm6H4NV-jhL9emArDURTD5N8BGEGEeaA8nO98s5hPLqrPmt8s0GLWt7-rufjBwzxzWjnFNpbwfslfFD7h9LmlVVGZhUTBSX2S67-H2lctXg4TiPdBv669g-xkR7FupEno2o20mqVs3sWmHYsTrmwAT1vpb3xQWIBf3R-5FXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkMacwYyylAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIleGcwYyylAMV6knDBh15rge48A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAICM70ASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIk92cwYyylAMV6knDBh15rge4EAEYASAAEgIACfD_BwE&num=1&cid=CAQSiAIABaugfZihfMgEBcqKVq9H0RBPHaZM4xNr-CkGFvTl4QSA-3gJq5EVTAjyOFpkX0MMsIyJPuoAnxkZjXZ9Wy3-6e7CDeGzbqPt7jvLIVlm1BF4vV9lMCSwn01eDXB83wYUZnjC1O_yx1yot2nmJcd3exRIwhQCV0dX_arWtCejM5bSTKlWb2gnZsTGD4rh96LoDCa3PFldirr6ESc4eZHs455A99zPUCm6tMVGEumG0PJ_9CX2gsvqxJ2IUN4uHvWV9_TelBm_YbAXTwejnPccEJgO9UeevntX0HyOQR03FTaIg4f9iTWV-IrQvZzbpM0E3lOW3yGFYzoYir6Je2R4SQ5u6PUnEMIYAQ&sig=AOD64_30BwGdSL4-VwEi3ZA0m_uLoppl0g&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D190570667893%26utm_campaign%3D23391561981%26utm_content%3D805131076768%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23391561981%26gclid%3DEAIaIQobChMIk92cwYyylAMV6knDBh15rge4EAEYASAAEgIACfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU_djxPVwD8pMuu8A4li4dNa48JOl0wEPJ4qEv1mP75TJD5fHVVlUyjKSP2o9fmVE1BUKny6wKYKBxbCQKOcVOwF2-VvTfq21yi-8BhyaRJjm9nEyfIywfQmxYuk6ftlvU60jUGROqcXFGFYHS6bcyuOEDTEEWkQ8fRqIrPVV8ZxYeujC9Yn9XB4opgMP-t1KrfXUalkujUSBioor2seukB23g6O7FnB7s68x6QFuseQC0Eb1rGBX_FbkaNGDPhrmZ1BSBnmbYzWCW1bHecyMwqPvxLxEgpOQ1mQRrqypDOHO2chCU8TxVGeVcOyatfCPfmJ3wLNZ3rEb2QPJl6Ye-vwal4dNZlQGSP4rIxYIzFAlDRagsoo5HQbgS6WAguizCIqYqpEt9bLH2v5atNg_AYacLppIaiw-MfKRmNHZcGsfHOqtL506V0npzmKLyWJ73KvFz8wzkfI_2tWpUP9gFBTJVGG3e5dYu3QSqcejyaOLqUg6ZtC81ljXp6hjjQmFisgIsVS48yccorvj_y4YP_vVlqAa6d7WtyaUEHW_Vac_x6dwBS-9JvGxlUkivI0XCDrjHQXLGPomA078iJoyJMq13qpv3cpOLN5Mr_aZf3SGxM_xZYtG7ZQdniWVFlGERZl3CWmU4BHT4-aTN3faBWu4U5tgm1RZTowRlbssxgN-cE6SL__kRC5m-ATkUxFabijW9-ErfwTmDH1SyCruFnc0ygAaQRmhsA9kX49ucoOefdeHuUiSGoZJbJWcW-FDSr0vWHuCe4x8WJVp01gJYjerxtrKIplsi14-B2lceZAcfkfsy87u8DmOY0i2ZB5WK-kdTfo72YerOtymG30CbruExUmdCBNqpRjlTOKCVHh9kkOn1-J8Ql4TUITg_XRBnsmQ4thKSsS2f-2UE9ym_nvSn9W0s7x0aXHlFShMFWILorJrHVqCoteo-MIYmx7ZWM3U56JNqg0Sf2o5ZM6AnbBQwFDi2A92iMS2ye-bBkB4dUOb76RRhYeEjFJ833-oUtuDGtgFTWJZLynjO2dghaOSQKHyjsoQ04jo_Ocq6wLsOiYuzdQcmJoW9pyiDtscgiMgeQAPdLnXh5W9fR0Et_MOjiqmgmoVOmLeVD5wv-XaLIdIcH8JuqpPaLWwqhn4JACrmce3dg1U7vW8A9cUtR0bhK26QvHlIMofoS5-xKCRgQV7jMGuNzz4InTpt2ZuR2cb2_bkqt1UMclni6GF5XMhGn_KmhOxr4kpZ0GxAwO2aJIqm-QTz8cfhm3khC2bHTCsogSC4tVXjuE5y9z3KFHBb30L3EOwOxi4cS4wHxGFFX_uEKUYxsNd2XXJ0wTqVvdZ3E0r8VHUeUyMsbPjDrz6bkjIRCSxzcsY4XmkULVciNa_KbgbhWBesjM5hIoZdICjXuWu7BsfX4KEUCbG9EhclzKcOXw4bKd3ci-Jmax7M7gy70Z3Z1Y1nwxcx_n_olvGcOM-BFcEHVVK4AZwGPkCV31F_4HRQ0cJgEhO6LCSqJyArMBynmSh51Rem10683yn-NzsuTyZHOZTqDdLhWtCngC0Xj05YO80ipHYAZU0POMm7uxzjMD70uZ3rAXef2HpSnqdNCtC8r5VzK_H4G5YZ8bUjBi-kbywa2gdxGwtFnwgwEXxI2PHH-jPXG-PXZNPHChWeJRjm7AtUNlttx6Hqk2qpsBAude_n99wYs76yLtVsr9vm2Lx01aosBd8_8bjDjcJPEexLjOADuZFxDVkOUUws4K5vfS8dH7TJpEUzbti5uUsZcM-BvrhvF3cNYmRJGyLFalUOt6hog_hUbhYM6_t-CYjHXZRM5C2te_aS3xD9KReLXEBmPXrhVIQJC49uBqGQhQhbkmbYAagWF-yBXXPSPEE4Od5-175TL6wC9lgwnW1XQXKJAEZJL6A8D1PO1-7QdcDDpxocBXklX4kglIMgXYoMfeqFyV0ibW2vIDNQgN40EPPAKWowBE9kxoqREN5746q4LObWM0Ty6K3KE26uX83o7qF97_4SGjKU7R1Z1xmkMeBY3xEbdhdSzUyxQzS90_70e4GG-7FytE1hb9w0nxCDNNQLkO1542g7mIlKuasbuJHJihScgSHeY8zJ95K866sNwrH5NRZnMs97CmClXjJPQk55YQ8vF_Jw2ZWGsEN5AMFQonLgJ4_EE9IcxZ00jpCXYmCHMF0Nv4pepkdbJ075j22nn_1aJvZLWyEvzX4ppR7vyZryWBzuPajWkdoaBmkbZANi7e6SOYiNtLO2AO479Y4Ullg5YVa1Nzjzt8DpFXi_q8CeU1nDfFyD6PxyOjOIXUXFqsfI_znPX9lu-LxXr8seGoVwVLmc9etdEZbGVDAyg0IH_bLaz_zlM_jJCxoPydorcS8ea6PCClHfw0vDpjaFUsKrTkW0BE4mVohmMmy685r9udAyL9WUYVAtaTNLbGkFmMMdWhbZFVZWw3aa033ZFRA5269fhgp0f1e2MhVcR1PpdZ2qCxQCr13iAPHMnUf26JECz8UExDgLLYjUgHw8qRGL8M21WMG9_VgY-sLvJn_FqUQYlNwUS04HzTKFA7J-GrZtOGlJy_JTU0KmyVoHN2v513PlFk-TZhKvwNK9kqUUSZob11DnYXhgyI03-HDagjW5qAbvf-rPS-4HONxLuWrMq2OX7k26rnBhR4xqcoL2RMI5O5XrfWVHgLsrKtxz4KfSVWPYrRHUy1ADqQTKXY6vjg0eFutJjhM5exo4SwUPSowKPG5wWx3tSoO4-P3sSXjGgSIa7F0WrRy85-0ZjxZuyoXCiMtzSdkJrqqErn-TVwxq-MDotmN-zyNLxdvc0Sgoc1K5GqkbilcpM&opi=122715837)

The X509 encode and decode routines encode and parse an **X509** structure, which represents an X509 certificate.

*d2i_X509()* attempts to decode **len** bytes at ***in** . If successful a pointer to the **X509** structure is returned. If an error occurred then **NULL** is returned. If **px** is not **NULL** then the returned structure is written to ***px** . If ***px** is not **NULL** then it is assumed that ***px** contains a valid **X509** structure and an attempt is made to reuse it. If the call is successful ***in** is incremented to the byte following the parsed data.

*i2d_X509()* encodes the structure pointed to by **x** into DER format. If **out** is not **NULL** is writes the DER encoded data to the buffer at ***out** , and increments it to point after the data just written. If the return value is negative an error occurred, otherwise it returns the length of the encoded data.

For OpenSSL 0.9.7 and later if ***out** is **NULL** memory will be allocated for a buffer and the encoded data written to it. In this case ***out** is not incremented and it points to the start of the data just written.

*d2i_X509_bio()* is similar to *d2i_X509()* except it attempts to parse data from BIO **bp** .

*d2i_X509_fp()* is similar to *d2i_X509()* except it attempts to parse data from FILE pointer **fp** .

*i2d_X509_bio()* is similar to *i2d_X509()* except it writes the encoding of the structure **x** to BIO **bp** and it returns 1 for success and 0 for failure.

*i2d_X509_fp()* is similar to *i2d_X509()* except it writes the encoding of the structure **x** to BIO **bp** and it returns 1 for success and 0 for failure.

## Notes

The letters **i** and **d** in for example **i2d_X509** stand for "internal" (that is an internal C structure) and " DER ". So that **i2d_X509** converts from internal to DER .

The functions can also understand **BER** forms.

The actual X509 structure passed to *i2d_X509()* must be a valid populated **X509** structure it can **not** simply be fed with an empty structure such as that returned by *X509_new()* .

The encoded data is in binary form and may contain embedded zeroes. Therefore any FILE pointers or BIOs should be opened in binary mode. Functions such as ***strlen()*** will **not** return the correct length of the encoded structure.

The ways that ***in** and ***out** are incremented after the operation can trap the unwary. See the **WARNINGS** section for some common errors.

The reason for the auto increment behaviour is to reflect a typical usage of ASN1 functions: after one structure is encoded or decoded another will processed after it.

## Examples

Allocate and encode the DER encoding of an X509 structure:

```
int len;
unsigned char *buf, *p;

len = i2d_X509(x, NULL);

buf = OPENSSL_malloc(len);

if (buf == NULL)
       /* error */

p = buf;

i2d_X509(x, &p);
```

If you are using OpenSSL 0.9.7 or later then this can be simplified to:

```
int len;
unsigned char *buf;

buf = NULL;

len = i2d_X509(x, &buf);

if (len < 0)
       /* error */
```

Attempt to decode a buffer:

```
X509 *x;

unsigned char *buf, *p;

int len;

/* Something to setup buf and len */

p = buf;

x = d2i_X509(NULL, &p, len);

if (x == NULL)
   /* Some error */
```

Alternative technique:

```
X509 *x;

unsigned char *buf, *p;

int len;

/* Something to setup buf and len */

p = buf;

x = NULL;

if(!d2i_X509(&x, &p, len))
   /* Some error */
```

## Warnings

The use of temporary variable is mandatory. A common mistake is to attempt to use a buffer directly as follows:

```
int len;
unsigned char *buf;

len = i2d_X509(x, NULL);

buf = OPENSSL_malloc(len);

if (buf == NULL)
       /* error */

i2d_X509(x, &buf);

/* Other stuff ... */

OPENSSL_free(buf);
```

This code will result in **buf** apparently containing garbage because it was incremented after the call to point after the data just written. Also **buf** will no longer contain the pointer allocated by ***OPENSSL_malloc()*** and the subsequent call to ***OPENSSL_free()*** may well crash.

The auto allocation feature (setting buf to NULL ) only works on OpenSSL 0.9.7 and later. Attempts to use it on earlier versions will typically cause a segmentation violation.

Another trap to avoid is misuse of the **xp** argument to ***d2i_X509()*** :

```
X509 *x;

if (!d2i_X509(&x, &p, len))
       /* Some error */
```

This will probably crash somewhere in ***d2i_X509()*** . The reason for this is that the variable **x** is uninitialized and an attempt will be made to interpret its (invalid) value as an **X509** structure, typically causing a segmentation violation. If **x** is set to NULL first then this will not happen.

## Bugs

In some versions of OpenSSL the "reuse" behaviour of *d2i_X509()* when ***px** is valid is broken and some parts of the reused structure may persist if they are not present in the new one. As a result the use of this "reuse" behaviour is strongly discouraged.

*i2d_X509()* will not return an error in many versions of OpenSSL, if mandatory fields are not initialized due to a programming error then the encoded structure may contain invalid data or omit the fields entirely and will not be parsed by *d2i_X509()* . This may be fixed in future so code should not assume that *i2d_X509()* will always succeed.

## Return Values

*d2i_X509()* , *d2i_X509_bio()* and *d2i_X509_fp()* return a valid **X509** structure or **NULL** if an error occurs. The error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

*i2d_X509()* returns the number of bytes successfully encoded or a negative value if an error occurs. The error code can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

*i2d_X509_bio()* and *i2d_X509_fp()* return 1 for success and 0 if an error occurs The error code can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## History

d2i_X509, i2d_X509, d2i_X509_bio, d2i_X509_fp, i2d_X509_bio and i2d_X509_fp are available in all versions of SSLeay and OpenSSL.