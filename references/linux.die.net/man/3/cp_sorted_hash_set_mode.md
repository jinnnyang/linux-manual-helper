---
title: cp_sorted_hash_set_mode(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_set_mode"
---

# cp_sorted_hash_set_mode(3) - Linux man page

## Name

cp_sorted_hash_get_mode, cp_sorted_hash_set_mode, cp_sorted_hash_unset_mode - ordered hash table collection mode

## Synopsis

#include <cprops/sorted_hash.h>

**int cp_sorted_hash_get_mode(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_set_mode(cp_sorted_hash *** *table* **, int** *mode* **);**  
**int cp_sorted_hash_unset_mode(cp_sorted_hash *** *table* **, int** *mode* **);**

## Description

The collection mode is a superposition of bit values affecting the behavior of the table. The values affecting cp_sorted_hash behavior are:

```
COLLECTION_MODE_DEEP
COLLECTION_MODE_COPY
COLLECTION_MODE_NOSYNC
COLLECTION_MODE_MULTIPLE_VALUES
```

Setting COLLECTION_MODE_DEEP causes the table to perform destructor calls on keys and items when mappings are removed. Note that a mapping may be removed before destruction time if inserting a new mapping for an existing key.

Setting COLLECTION_MODE_COPY causes the table to insert copies of the given key and value when creating a new mapping.

Setting COLLECTION_MODE_NOSYNC disables locking on table operations.

If COLLECTION_MODE_MULTIPLE_VALUES is set, inserting a mapping for an existing key adds the new value to the list for that key. The lookup function returns a cp_vector containing mappings. This may only be set at creation time with ***cp_sorted_hash_create_by_option** (3)* and may not be altered with cp_sorted_hash_set_mode or cp_sorted_hash_unset_mode.

The mode is initially assigned at creation time. Creating the table with ***cp_sorted_hash_create_by_option** (3)* allows setting key and value constructor and destructor functions.

**cp_sorted_hash_get_mode** returns the current mode indicator.

**cp_sorted_hash_set_mode** makes a logical OR of the bits on the given *mode* parameter and the current mode setting and stores this as the new mode setting. No bits are unset. This function may fail if attempting to set COLLECTION_MODE_NOSYNC while the current thread owns the collection lock.

**cp_sorted_hash_unset mode** unsets the bits given by the *mode* parameter.

## Return Value

**cp_sorted_hash_get_mode** returns the current mode settings.  
**cp_sorted_hash_set_mode** returns 0 on success, -1 if the table is synchronized and locking failed or EINVAL if attempting to set COLLECTION_MODE_NOSYNC while the current thread owns the table lock.  
**cp_sorted_hash_unset_mode** returns 0 on success or -1 if the table is synchronized and locking failed.

## See Also

***[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3)* , ***[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3)* , ***[cp_sorted_hash_insert](https://linux.die.net/man/3/cp_sorted_hash_insert)** (3)* , ***[cp_sorted_hash_callback](https://linux.die.net/man/3/cp_sorted_hash_callback)** (3)* , ***[cp_sorted_hash_lock](https://linux.die.net/man/3/cp_sorted_hash_lock)** (3)*

## Referenced By

**[cp_sorted_hash](https://linux.die.net/man/3/cp_sorted_hash)** (3), **[cp_sorted_hash_count](https://linux.die.net/man/3/cp_sorted_hash_count)** (3), **[cp_sorted_hash_destroy](https://linux.die.net/man/3/cp_sorted_hash_destroy)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWPLhvylRA8tmLsl_g8R6Oo7fCFKSDEFCRTf2uNk5z9v6MomZ2zxsyreu0c0x8Da4Hqo870mLjzhUJAk54v79lp_DlX3wbr4BRTohiCJDwdg1if1FpNBh-iOhWRuV-Czb1bq1cyoL2s5MKJQToC11zPw9kinQJcos2PJltCRSitoateQic7BErwHyYmvwEPZVcXhZ2NVyA39NSkrPSECekVbLfxO9qFgRY2ceWbQKMsHtnE8tx_lgc0XEgddgAVYM8KzUYeD7DavrPkXz22TL54Xbj19z7DEsVF3q6hPbljyoEZ0QUPzQznaml_DANyqkQqwSVX5CFGglNWCvoLYCk-GsdkrP--hvv3WMaofytKJT1-MagfXi2EUo5HuO_a1843XRkCA7xzYWDzumyOKaCKPwjp483gc6DSWtC6OuuwaDOyxOK4LW2JzBRpwiQ2V7WhzDgnFrkptIIQZdA-SsnC3Qn1hD4v7tVyF3ypMWkd6psQ0Ygupz7BEjrdnBS90S0oGlVDr0QpZKR1-c2koszDWDXiYD0UaRikJyl6OwS8QVw76-nopB6grYlCSVY_dC1uMCGr6wlmY1MPenUxfYj6myvvbQv3YFpjnxoGnq_YXv1y5s2BJGuJXh0OywaknR5gwhh4HM0F8XSkuyYZ7Szs3agXyOb1Mkjdh6Trxf00Yz5y-eKuXPIvfOawtYf_liE_a5m_1Q14U4CuEuXkEW19Qs22uIo4dZgBp6SXy4kPJqM6LzgWXZiXFgpvF2Ut5S-oKRo9vaKvw8URiuLqi7ObVwb5nV6LWGoHVtaa98eLyME91gdnLSQ0HjRrqVSLeWY57y8vU05hwDkGfLF3SuORLJlw-63fIprliUBaX3orZXdlk_L_GUE4RVcciXLeXMIM_CBi0mxFfKBS1oapecLSbEDolZ86acFJDyGLq1ycEcOyY745A6MjcxYDvqPwU-pJ9k9lLhhwY2NaX7V0VCKtlRfYl6qYkbG_-Ouk2mk29t_P3lnUaTTV1o-xajmFC5le484pAmu5r4QKJgizrZdhibtie4qE20hX4YTdnsLxdmEBGgdD8KNLdhCwPoLHqVqN6R51UqmrLRuOTwFyzMh86d79WPsyEgiPYdOYZoVOA3k30-9T0yzKGP-lfArOfOl4p7DZ-Rj3uMXrFOrH-KDkSohNH-6YXvcM5x5q7Ey9WycdfpOXvLssl_bIJO07IBJKYMV8TwygJpZWXGb7DyWhSCkX1CkvIV2UoCUmsxQXvgJDCc15QffMBOP0-5uZmS5xbiyOxMZMvZJWfJB34h3BNbrekazGgNl4mSSJs9Nlzw9wCLYlSGHvEZ2gNAQxfQmLDUDFP5EF4dmAt-qGJQtmljMF6YLnNbeijt4ybOW6JXPdBDFsImVyZdHh8zSQwGHjFoekj9VrUY9nir_njJjcuutE6iyy77-vkUOHwZopxb_vQQlRs70bfhsDj0ThAo_rYjD2CBRZvjNKyWGAAErVJGZvcQuNq84AmP_Lf-Pr6d51jCPiK-yM1D66_fjbDP7wvFT-R3dCOkpoD1EJoq9A0lOU_mD0LL-_QTvMZwAM4BezB68bfo4lXfXQCuVugPRZJAY_2HxKxcZvKEDrgnXMeeuFDrIhH8GDf0nPAlw7xi5pbc1EUdhig_waMQcuALERw2s253RlxQRFlWZ4uI72ZNV--2cr1UaLm9u9Fzs72F-oDpqt57-eZlq3iacqTYXOnudEJsOajLAmERPWx7pp_wcciw0qrx6lbp3RmGJleI3rLZ6l1aFPXRhRWANT2xyCCiW4FZVcnxPqbYeg_nBkS1bDhC6NfmHdyxaDnu6HaeX3STJ62vdR_S2jGD45QTsLliZRdsbn37uGQh5SRtVnR3exaPNP1x1amdlBJfRO-3tssdOjQhQTR331UY5REzYoGNQXEBaXNOi3nZdE8JN6irdFKt9Z-RkGZ3P3mf87nn8PCD5SHZayhcdRd_hrSmrXmvGkPit3Y4qmaC67nu2PDJ4nHGEdVpqFiEVv1vgSxn4pzGDE62k5ckA3Oz6ypVSnqz_YpxZMuV48DHRlJ8Ak6xjfKEKJetXCXCf-IOXcx3QTbROyR9UgqChMCWF2-QHcCNSZ5ZzBilb4e0SNJ0X5hfZGhluLw9tD8_YLDXSD7g_bZZLCzk4i3LFE3cUriRpcJN8THIFcZZulHq71RP5HPaY2jO_IsTX7Fue5ti1pcrcHykt-wavW1qmrqpjwzcXjGCM0sRx1iVizd1W69dbY5i5YqtQtu_17WIQmpOgpuim9NvMoP_lE2sENHwvVcmJk9k1RXV7BJcSC-ROyoOCmr79GgPHp6X5vy5Cpjw8tA6x4OQ21uL-RJikJxsIkUduK-xqOq4n9XQWE9jGlcvISz_GC_JvNB-jd9ZQvptUHtQ3Q_0uJYzrcWaRzkuyAIS1cDBklsYODkRiHC3cN6PqOG_NmCErh84uOV9i0oux2K2Ggt8yYqb1dY7wbKA5TrPrlIPkxnWF16bYuHGrPLjSD8FMoczeOAcuSLcBVDL1EFp69zLWT1WzXRWuJXN2SYhQYeDSO7gtxHA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ6Tj0YOakd_Hej63R95eOPR8dT9kioYWv3aJuIlxAVGH91N82Psig5iPijm7SYIhrx-UA6N60jdmIf5UkvtN5b9xv9Bg)