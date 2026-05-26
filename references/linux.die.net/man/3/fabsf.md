---
title: fabsf(3) - Linux man page
source: "https://linux.die.net/man/3/fabsf"
---

# fabsf(3) - Linux man page

## Name

fabs, fabsf, fabsl - absolute value of floating-point number

## Synopsis

```
#include <math.h>

double fabs(double   x  );
float fabsf(float   x  );
long double fabsl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fabsf** (), **fabsl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **fabs** () functions return the absolute value of the floating-point number *x* .

## Return Value

These functions return the absolute value of *x* .

If *x* is a NaN, a NaN is returned.

If *x* is -0, +0 is returned.

If *x* is negative infinity or positive infinity, positive infinity is returned.

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## See Also

**[abs](https://linux.die.net/man/3/abs)** (3), **[cabs](https://linux.die.net/man/3/cabs)** (3), **[ceil](https://linux.die.net/man/3/ceil)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[labs](https://linux.die.net/man/3/labs)** (3), **[rint](https://linux.die.net/man/3/rint)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cm7MAM2kCarCEDMTK7OsP6L67sATq-9uEhwGx0oj1qRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3AFP0GIBumKTeoGEoT0kjQ4omyNDyd_lJM7jmVjk0lwOct5zAIhM4sK6_WhqUAehhq_dzWcTPoEP6rFWFI96nU2a6OM69U7XpMaSTUpz7CyBNlus7FRZRlNetN6X-xJWPkEysiDJ2iIoZ67eccXX7eQ9CvKtL_eDA5hJJq1lPJKh7kav8yenjqxTG269mFPpysVsB4AbXBlkvLKYqZQTf7Am-UQTxZY5emYiKqGRfneZq6nGuR-R1U0dX_B-eJWjepVi0x72-aXHgZtWizLBR3hRkXmMxPl1dNI2jGoLwATr15zZyAWIBZqD3ZNXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYudHkzbSylAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIm-7lzbSylAMVRCV7Bx1o3w5G8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAGB-8EASCjkyNDY0NDU2NDQYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI8OnlzbSylAMVRCV7Bx1o3w5GEAEYASAAEgKWm_D_BwE&num=1&cid=CAQS5AEABaugfRRT13uR-c4b6mPWXy4Nw4344MlFrLlLhK2kpcRw3Py6xYcXge8pk7Cx4giyH1Y1B6Or2d-_XF6BS-e56IyWROTagkOftT_2dAbk-cqmTN30PC67bmZ3errP8VAGTukzdeRgppLl_0hQFQpHl1ZwjkvagKAjYWpuJwjeTXBc6Px9W8s-aER-w99B3S4H_1UHzvS4eaB-knB1gejOUy-y3zj3ZZIxoa_1IDF8l_cRcOxNPjn45nwtRlOrIZm-ZkQjCmZzUWLS0K1rQQ_wc5gPgk7PgaSYyxtchpHLF6pexiIYAQ&sig=AOD64_2dRsk1VKq7N3gB6LkIkGVCq_Vu5A&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313161195%26utm_campaign%3D23395254682%26utm_content%3D789432421839%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMI8OnlzbSylAMVRCV7Bx1o3w5GEAEYASAAEgKWm_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX5_XrA0OScWbdJee86KhsFrW7V8yOrHMt8aByTtjMXwPY9N9B1b-XlCC3rAJsf5mJ9aOdj7DPHf43ue08ggJVQWJYhAuHjP1ntMWoVbwehQDpDzZbcJcvxDw7iCYXTLDhaEzxh-SPT_ra9MEvZHrKI1xybxfRxrQUOAQJSEmekfIVGdV6f3yBFrN9MqDt_mhEfMhHjO9PO4VAAv8rFvJkj-Mfy_i8ejwJemQHMF2aLQ_9LDko3lPXjFM6XtD6-T6o7iGUNmvTJ-6BsoJrtcKHSqHoB5yssxxyGO1HToZYdPxhWcynxG-RBoPCx58kVqsnX90n9NuCbnIyWzF2mKdHfSpw5_trFfk6FMpnzykvVY15JDc1ktSKAdXOvLyShB_A8IOcTD0tNF005AhQA1KgscTfWeNmmhzsaLXHOiJWKSbRwBkTr-W10t5n-6dpUIvSXeXqbOw4PkESmR1AqR7G_FMs4hSe92zsHLfpnE6RLNkYvHS-CgzRQ8Dli-W3e6TfGws7l6yebE_RRKkrwvFrGDwpKCEz4jYo-z8zy0xkCR7HBHzyoz7upDSlr69h9Rm7a8STRluAtAmqbXh12YRkIyZz1tRC66g1KsfQdF3Sqs-X2Pdnej9PrU2Zho3EC_yYbRiWMXWhLs5mWSSsZ-fCO9DNAQLFnlHpVABH2XCAP2CPJItxrHPiBNmC05Lk1Kqo2LKuzeeMjHWFAm9ONEuV4gvwf5DDTXKE2e5cdULi7Jtt6JHlPyTINEA4RgL1PQJ-csSSEOFhYCyICpjdxrVkMvXQSCdANy3AKhgEMt7InBrZ0WIwHqyBNQWNrCdPBzoj6Zds96YjTIzFe1IO9uGig8BhqIHm5H-AF3T2K2QanWMjEzQHwVumOLzuHXOOt43zHesToDsqpCuNlZEaxAyknXV-bIzqM-n_Yw7jr3rOsfEVXVxaPGWj_EN09Cq1vohBNiCfQCiuaJvInMgEnkSTh5j9XnRCeZrpNCNk0D6rn_0RSjoUOxufWVLNLSVzILWx2qYotBJ97l57d59XpxcvFIq5RLUaG0fLgvxujFdkRs75RYrXzyfHMmHvN0TX7JEqjDxTW4LAMWZfq6pSH4P0sbJpm-Eg4B-hcs3CLSWGC784Ht5o1R1hOjOB9yI2sQ7cGKzU_bpF9uwleCCoAFXkgRjIgtqDUNRA30dThR2OpWKpfl7exvFIP4-40I_BKn_KGb_E6-nBXoW7g1yxaasS15FvKcAg0oH2siZpRte2Qrq1jno0Pzd0mZ2w9XtIv9X5Est3gAa6pcOkLOr9oeEvOFebtPV2JmDj3qWH6IWFKYp_jxwjaVLq2K5CDAtnOdB6iZZnl3LPpr5B0o77QVHbgpAlZwsyELPN-JXDai5WAs95mt2mwKs_bi4ZAlytTswETHTBUad3zYX3ukVYZcHlQU2zSsV9AyUXO4JDEofHFQG9LnrjwFmfLWk-ntq0vOK1WhT6hl7LvSGiJyXfJRjymYUNFcc9fYnjljR0kpO6T5Z2FlG8XMKclR_5iPSryuKnIPx1oXhjxfIUSLkw5cmBCrxeKRxUH_xWdsRvUSpSqsmfHSgwhjXPeABNrSi1SsRbe3BeXtTGfhixeWy3v7rm3fv3Vnp4sHKb74swrfAG1bOp8CcN9eyL3jRkhRpUUBoruGHgj0bdsFSU4yRYOp86wI512Zs6GUtXXs5OpDJbu4qNcfoUrhGC0NSX9dCvbNKPmIvY8ODyGYeGblhQx7HQVebXnGQJkJAuL2CJqbm1YzJLGuHAhE82aboxK0QwK94J2CHF5xMqcUYtclpFidpDvfzwAf4nCNXhPKZlLGF7RAOncx4cZrQN2o48vk8JUAV2XXOYBI8lAIHz_UyMCqHrpE9RhxlSY4QL2-VSI-pJFHueVQxsAyvT_8-1sAKTy1yxK_gTJthw_lO6IsCWae2dRGzw4YYcpjvfSn0savhV_ovTUjszn4Eh5WwZq8UkDQnegpVlOopjw6VoozTJ3gTPe-Ko3qzJSVCh2337_2zdrLTJABsc1Bmmz_X9j_Ub9SEOPFHXyqtlOcvloHbMQZr2Wzb1ly17_XL3YzByGlJ3fwzQF0-grxjqzq1WWonnyY33vHEGiQzejHhqI66NdtYFeppsQaBdknI7Hc0rw9xwMhe3kIo7itBXx_31WUb3S3HhAPuz_UbZHJbBR8_u_5mi6T-EiSjH8qyLktL7M5tGhpUOaswHfIFejpk3HZUJoL66OdWGX4tvTD9iiPh6qPDitANb3qnF9OsoHCe90myopnswoLsj3JkIWdZTJHLvrojnY1VEMzW5NmV6jLaANZW0otwRcgQJx2rfx2iOSHPRBy6ZuY9FzTJmRh2Xj7bKkG9ZW1sJgQKFXIQPYo9lz1LUZCvGZFAVYtdncBRhSxonr4lgyyzVS8lANzZKzPVaJaJGG15O6tkmwJO5brk8x3ltVtmHr4u8tid1h0QjK2gaU0F2R-vKX35CdchtJj-3bhjuC-If_s2fj1MuColGrunOJ6qITAS7HkAhO2nXNjP6Nqb_3u6qupqiLnQRsIwP3c806XirEW6y1Pp6ILIkHMD7HRkCBkZK5IR_DvEhUFksfoDF2dqrw4r-WPVhT_aPIIfr2vigRnTns5L3o1UwOSICKsMtz85xn5Z8POpPqMxR-02La1rux_V9-vFNwsqfYGAj_OFeU5wq0TttBFZGubE8L7o94weM8MRRI-4spgA&opi=122715837)