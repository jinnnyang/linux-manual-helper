---
title: roundf(3) - Linux man page
source: "https://linux.die.net/man/3/roundf"
---

# roundf(3) - Linux man page

## Name

round, roundf, roundl - round to nearest integer, away from zero

## Synopsis

```
#include <math.h>

double round(double   x  );
float roundf(float   x  );
long double roundl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**round** (), **roundf** (), **roundl** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BeQveqoFLeD2iW9vMadaBJnIkqtoTIxWxvJP3FYe9Hywy7zFBTHZIf1wmLeqI8xYbRg9YoBXC7h8OeEdIgL9FbGjiMtjIVCpnQcJm_4PXdTMsq-3M)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstAvpNkqmQK6nEBXN8RLzSxf-2jDLsYW887W_IPdINYhz5bC8Dr_BLHzjtlouKeNfWTebF6pd5JN0GKsOwl8ikvO8bUuUhgqjA9VQKtWMaI_4pC7_HJX2kza-T0gVGPdUDSDID-wf4agRRupBp_5ERJhJIhcGesoUC8DQk135N5M0H4Db3fSHfeZ-xU1ePzZANKf4gVKuYReVDD4wTygYWbAzHJ-lsJmmECdbgKsLYoZpyRcop-m1jeR-3bkHcpsa9CDoAyNXHT5nc6p-2XCNBXp-g6kvUy4QCqBiWY-3hqAFgw2FjMwPK6EwjzOxNL6qpwuI34EoAMj-XLulyNd0F2aIKcSQwBhsJvJE0zsy7E1aZhkxbFmeoSkUfX8Qs3LtI9_7JggWf4AT-fvLno2s9GMK7_X0smTXWop1iCPDWiy_fuBQaxo3fci415v4BpUZPoCdqZdzKjRyfVwUJoS-y7ndsQa6vDYD-gXJyYHDjZ32Ui2IGV4gurYMGOF6xYL7KGYMnVQq--RcOStRQFvpQfZh0PGUmRB_t_vNj8ckkUXJeZv9jXMnf6yXiZPdRm9Ut2UD1eM07tdAn3flccuYlrZoEZlSnV8gugveVDUy1qB65rBwHSDIl24f8vxfoXia8aTM84tSbIBsaRq6GRoFBxE5Bp-VcGhqbZs-vGeman1_xhn9AN2aZl0LW4GWEQrd9OgfgNxYq-NnTtJGB5aU1zHXFbrJSBZzami3iVZdrLt6AyhH6VnRfPlk9KIbFnErc1B1E11Umh6L3nV9k_L9JxLhKk5OqTNFm8QBl7UwnBjftOZoqayG-_a61nv2ZCVmiOqKMiElWFW06zI-mglEs2h6L30fhEeINBvtbI0acBT6dKMSnvXkc-EO7j377DX4uWGkFXDRqUkjzbOaajwCVg0obCUdtdG93dftpt50CMCyMJEIJW3tDDwb-iJ4-MxXj0x5CNZp5PwlU8p5Dbm9NuQvwLhycQaC5UCgBEnfozcallgDwY0PjuSDkTZ03HuebA_Kp4ETH6CuyPq9Y_ahZOpU02kJ5GzqMB5dJ5LmzwaDHJjy1VMYI0FiMapz60mEi7LSqZCz8eQqqqRrZfoWyYg_PLUg-NBl-SigptRZWCMTsNFytmf_zd12f59IEQK0r65tnd_dkruRU_c8zOcMntMTvr8EZESpY6LkyRPXh8OpTxvkwY9l_o1pUYSoNSbBqgUZyVMF3M1D8VvZWVX0tai5NwKyFOEuNDoLwfzfO-dyOv-XAm87-P9V9MWDzvzOivGUfxJuuX3C2OVWOxtZhwNuOuGXUkwZIKhjkhWhmj4YMPbiYDA0cUKoBVIz5qCOcVemCXTmLPUB074wKfUNBgwphh4qz9Z-aaNNBfhyH6_qRZIZ6IJgoLUF0_nltE8aozfYRl7AP454jXcXo4pidw9NKgnBcyhWuDXs0qdAHx5mKJSiyP9IghUIhOy44hJbqJO7jSfm05KHWYHvuiH3iczkCOGbSvlNHg4BggKY0NMtSf4Kii_hClJN0EbMxu8mQQnpJqtnxmgli90TP_jmj-5KoEtHeqXRzOHogqkZLm2HIEXnNI1HDV64mwxf36XOzDT3SRujUGKuLRFw8Pw49COgR_5_ExXJCRn2f_XJYgLz-5CqcO5AzMhFV3BpyiNhMG&sai=AMfl-YTsrZOhqFhDBgkZwwQvM9cdiAFtdrGH8rO_zhGeaka4A16CJIEihbs0OA7xs-NfjpxCpQy4W6o-0Gv7zRxHtsu1b9MF3dRsIiaV_iy0OJCrg43ss8w9SLW4t-cm0AnJswE_66xKp7-xwWchwYJoG3D0howg9ApookFzW32ImaWzxCRlLTvs47QYRbvNdlW8KS7pE8sBZcOh3i_tItu2Md5_Ol9oNyVop9N1sxHTGcxfvXVf6sV8LC8MZ5sWln3Da4O7fjRbj4xqj2Eg5_NmRck1VJUZ-rqMnjhG-YL3vw7uf55UJv-Fo-2toNgespyA9WgX4yLGiCaLcdxCqJ2L8Kf1eEa_vWXwL0JtVWblbysyVCWaELd8Qi4jj-mkRzT6mpqR7eIJYgpwkLt4m7bTQFsSPo2Xs19ToULVADI8XNm587OZnIghpo3bS41M6svZCQ2MPVyuxwCsI9bEV6XAOOgeAnS8kw9-MkcxqiFiImafu5FwdZqth21V9RwsX3OjJPJ7n-KfzAX4R75ppxjakuoDu3AbW5pM2CbID4UUkjxLhH6GYxbFbKjYpS8vBphRZc6P1vF54E3YprNm_ZWrpy4HvKdA2bRbUmfdUi5BqAfM3B4kAWBSIPE_IkrrvPHTyuGg-yao_dfb-K3OBXKyrFinAMKEAK16cd9U-R8RPm3orxEYQLZ29McSrAGXpWvAmfWu-cvGFOcGsFyffxRAFnNySiWfIbjk7CGoJpb8L20aAY2atjrygNsyrNaR-Ig&sig=Cg0ArKJSzGbhZDLBBZTf&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXnyzEWDbNjESQpXgq-bmKiIo12xFUKJWul4zwxy4L888SXDFx0wH-Yd1N-adeJHVX5F2ElxsS4jqwbm6zaEnASoJ0t8Ik8mOSuwZ70TbDwwnXOOYl0TxVwJL7xDSE1ipvpPl8hdZ5qDQ8QFYURboJHxyGSUGlSmBwDjfGdw86VMWAUNTJ9cjdJY5X0PlzRZhf6HN7sJwX9BZByUGt5-r_qvLDpWKNJaJbRYS4-Rn5Bk5kpGc5IopO42SxxIQdaoiljP5WUnV1P09uCc4BXQ8hOfaLreEwIAj90_1eR8SQT9RNQqsVal4Z2ye9r7M-s8emYx-cys_5MNrEHkSrDQDYSNSe64t0QcSrIYLgBgudx1pdQoo2AFW9N0jBMKoi7VtlBn7CoeekogyjZEBhxQIupdjmjNyS5VnCJr3kmmSYndfDvJUQYwc3745Nr46mFdGxgtP5yONbOvaseMdo6yB-T3rTMa6nDiXJ5qzAUu84pZWtVUbuElGe1BsVIFYBLanPWkwpX1K32lhDssizGWvqFQANwOirh3eWUIMnSPQcNlOtddgD4LQQ_a1OhqX0kT-yxCkwbGcdoIDRFJXlbYeTVVRUeMiOdOyvw_0drPjdob0u-xbPCfapNSsJ7x9jKagki7CIIbtGZviXnI_adrKfzyQSPj2BeKN_tzNHS7I2yAovsUVsGYBEjD4nAre0cEHubjY6gJlV7DK7_GzeGMgEZgaLfL83zwJSQNx8dtPa9Ob5QXFBiENXd56GP9GcFCjhgC6OeJJu0GZakojPLNWEWYwoHqOTOJ14clN8gP1ZShkgKxifOYtvXPmH2HroL9F5j0mwVv90hFObV111fhH1jYlt5BP9Mcm0vBGtcH61B1x58jMgXpWe88LQKANi5GjlEkZxN7cTgUlgjr0Xc-8Xz5HdWKZBWtnorNYB2HhErqUsrcFn4kJ4fWL3fKovINx39U90Sd7h8qwZ9Kw79z10yT81eXfiJGJTb9jkWRvzlrUFvwtP2Uv3rBmtpfgeSMyQ4b1Y-qk5xwN_4yNwEFK2nzQ3YpCR-UZPGY5eOEfDlMJaydjMIOMpEwgNVtXlaXNCV2ipEP1hNnhoFNOiIa7IzmXXUCy7b-UeNlX-ZlI_VQmeiFctlhFZom3gJGafESjg4FOrNjZB_MlSX_Y4rrkTC243eoVWW1ttgyG3QMOwU9ht1MlnWxwIHxEXmC1XB-GHKzqCm9CLU8OQNzYe-BDJb4KCzW0tYcY2MBIltl7czChoZhsLeZGKh4VYBalsXk3VWxr-h5WjMfLGprWQoHMbAylcag2tAvv-LryuPEgm6YxRGx_r1tevXBhdu4ONABP7nrNm2e99PKa6ADc7JfB1ww8fvANVTjRGq2vm1nkzzO_as1AlHtXefozI3Mv38C2DemdmZz9i2eFXcZAYkQg64NDXwrqx0fM_g_2zsIZiKHmr1ah4ITrEtc4kMsFPPEwjhUtx0nqBj_O4ZN0YZwg4EC817Jm9nZUvwZQJCWJVarMmN9JwLIbugJpWiK5uA352J9d8Mg12AFXuk2BmPMwk6ZdIDAv023Foi4KXE3ctqIfxD9MqjfaKi_ZXVc4E8cE-3anQkh30iJqWD7XHPEabwQ8431p4-kEEWwCmLwLi0Nu5EshSoahXVqkZKrFA1fLIVh6A9uy-z9dP949Vil7ZjFJ2uS_jf3YBghCFplZyjn2GQjLXgg561G2trlR6E2NmBsItluztuJifOv2WwLsZ4krlFajgi8Zh6rF3AwPNxyT4hwcCYUU2kIv6YHabXa6DQTCdoyHjB36aaDC4-E1oSrt-VXu0M4TB-tpLCb93kFuROpO4ysKhk2pnVUkPAWiDHmM37394192AApuJCgBJ_UAHpSBuCPkYpz-39Pe17M7BBaFiIEmnMZiQq6Ogumbe75a33DjckEI45CaZ0TeeEDykLaS0ZDvJP6sExVTJrbmdqkO4DfT5A21BtP9ZkTo7mR9MafAJHE_pKzdKGPPcd7aWaxi-_4TCIgZs8ggaObb-jkavmCKXZz44vbIYw6ZkALhUXIqxZmG1bvv5I-F85aUXIrp4ZB-OeUFmK6WEQE8RCISDzDcAtrOWLWgYrYthJZw0WQhdKtW83abtAQ5xK2GCJYZqfc-hqF6NTZfvVSeDknmpdfVjlK-ZSDy0FSnlTEomN_vfpsYQj-Yfk-Jo8Id_JPAu1Ik97NGUPHLWjwuSL3-KyyZ8w9QHdOhDRBxYTJfhuMGBCEXe_PJpXMGMGeJEpcRcQFH2m4fuUAQ3Ae_k3v7wNxm7IttoutV21WcnR6ToDXLKtE8Eees0YyLEpxIQ1eg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwwrwef4sB9t9FuzYPLAnnQ7qFcQIue-GfRG-EhXrEfDTw_PMwN-uV3ES_Gg7hztGaAbA-LGo8X9o88e1_Qoa6kRq_9w)

These functions round *x* to the nearest integer, but round halfway cases away from zero (regardless of the current rounding direction, see **[fenv](https://linux.die.net/man/3/fenv)** (3)), instead of to the nearest even integer like **[rint](https://linux.die.net/man/3/rint)** (3).

For example, *round(0.5)* is 1.0, and *round(-0.5)* is -1.0.

## Return Value

These functions return the rounded integer value.

If *x* is integral, +0, -0, NaN, or infinite, *x* itself is returned.

## Errors

No errors occur. POSIX.1-2001 documents a range error for overflows, but see NOTES.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## Notes

POSIX.1-2001 contains text about overflow (which might set *errno* to **ERANGE** , or raise an **FE_OVERFLOW** exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff is just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 128 (respectively, 1024), and the number of mantissa bits is 24 (respectively, 53).)

If you want to store the rounded value in an integer type, you probably want to use one of the functions described in **[lround](https://linux.die.net/man/3/lround)** (3) instead.

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[lround](https://linux.die.net/man/3/lround)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3)