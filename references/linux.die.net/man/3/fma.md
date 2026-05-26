---
title: "fma(3): floating-point multiply/add - Linux man page"
source: "https://linux.die.net/man/3/fma"
---

# fma(3) - Linux man page

## Name

fma, fmaf, fmal - floating-point multiply and add

## Synopsis

```
#include <math.h>

double fma(double   x  , double   y  , double   z  );
float fmaf(float   x  , float   y  , float   z  );
long double fmal(long double   x  , long double   y  , long double   z  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fma** (), **fmaf** (), **fmal** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BVbW-7HFAEhfHuHAx8IIzFqi9grtga_nfSK-ggreAhYKY-qs9s9s3E5XCLG8dtZqmq4coXduTFH60N0PkikfbsxwZkom1GDn8HWucFVy1V1Cbhvc8)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstG2BvnWYv8Cv-GcvB4WjojDZSLgE-NOs8aLYptQ25lFEKA5TRrvo8WwSXYLW6luZk4TmzSLw4OL88nMXlCkYVY5e5SWl9CzbkWYw8RPjiG3mi9qgDSXxYQYMY9prWgFErPe1VyJ8jxnuY4fYyLL45F6UuHEc_mMh9lqXvTF-DWQbbBh6v8CvaWZQIBsnGo-jj78SieK3sczLRAs6q6qEXv0rgSzEOM1B9g6_qHFO9N8xwWEcQ71Dbsyd4qAsoiKtdT9trUnckfnB0dOWOUeRAowLRZNeethe7LQJyvW22tQ---T0qjjunp3qA95vF84E6EEKzjOFCgZDl3tOwvso3epP_1IUsgYw6GSS4y63iCbwlwn9PZTtzV7gvNNm8-qEy-VWKd3qALmriMzloqf5kDyxzOsv5qjQVCpDqpH3nivui2aQ7dFRLLW8K0fsqA-k_trylZ7-Ny93Eo2NE-9w-yksQRUkEz6ebG2m8mm3f_PP-CgPE4YJb15NH-bsgMjqXcAzbqgEwNCbdyFrShUuwWJXLhmQri9eEG-s67cm9atThlve2MXGj9YFrFY0vHHb76IVl211MYiQIplkTi6URL2LcmTAaB_-w3s63W6PKEENUddveGDKVgAAdjwXS7c6KWGvtFxwH1FNOx8SQG-b-j5lc9egfMzCMr9xIoW6iNp0VNwhAe0iNle4_FqcMvPuEy_8okRYKAJBvsocDwCZYnG8zdP-vWTKmQAehGUOtknh6jpvRn4YmgEwi8_HIamAACPjMsnK9-nW8DCO4fefZ1RYCumzQgvzbNZhuQerUmfwEwJm5kTElCvBqEFIfV6aePqMlISYsoeG-wkVx1gE_qW9V9_Pvl2fPLEPg9PZX0Pqgu_6PzsIdsk-PQSCXURVnGUTJP0sZ_s0x3bqO3-Ova8uDTk_hfWfQ7yDpxcGvuwPpPNbvbjZ3fJM0nnazju8aFVu7Ih1pBFj2F7-WFOV36ri1Pw8RpxKRCSV6KidYp9UMqkjTBxAi4fVpkuSOL_kD-ySHtBru61liMIdeAxJ9DFqEeeN6JRJ6X6aoJO9ZSbI5H5jkOM2Wj1ud2A6pBa_GSiTV9u8XxGwF1TwvCEy1Ur54J761NR5wbHWy2zYfib8DQQtlFdVhzb3KjI3A4T0X_x11YFf_T5PWW26FvXEbsdzDU6OCGyk8IkNtRePDkTvqnjOjynxXqZJVd6My8QcB0tROsmG3SfmE_XRUxVNOaCWetCPs3toOWQpLsIVj_hyVt0_Of8Nb7RVoTzQK0cMvvrippc-WhqkqNPUbi4fXnc31U-2rGVl7-4T344sf1_eLu8c_7iGwEPOwHCYjpzcsgwWJMI3wA6P6CU13jT-1sjc-_G3bim9LdpIswiADv3TjpcXcwOpmJ0f9V04BB-m8_fJycYIuhrdhv-3IwuHGaanrZfWG3i-4t9P0-LtAifJI1JHbeuAVvvFK7I8obgCRfAkP8p0-v9Haz9UxgNXhA7Kz97Zg_SHaNb1hSoWdyxONum0t2VYSXJYvr7sGkV2P4m5oIpjrQnhUeSHyaOCKd2wCRvJWwKWlbbvq0C4_4PLjFiXWiS9nUkcwbA8noKi1reSxkQzFXzZIS4C1RJ2pb6jrRWhX6Je41QdNCBQRJYipcw8tQOWouibh2P7jGYWFkCZk6JE7JFlxEjbICZHthrh_oMzMZZcJZEJEji2YSK7lKP3q-Jjc-lw2WXck&sai=AMfl-YQ0dG6q_TendetcW7NPYNXTPM-zeiV8rAiKg4Mocrq5wJQ9qdvv2d2dbRiIOkf3cZIObF-6CSOD8tUZECV5tlBbW6M04Sf6I8DWwilDVYRLkvbRV7txZymhHOa7VATfutBP0J5jZYeGI3geXlVRLrYdsgKy5yYWOkVdefWFof7pFmd-VK28LO4MoWKo-_9hchYAW6yVPPpB6yACN6VxBOndv3qTiGPWNPkYCWrzym8xoz0bRGsDwOeXVikiJMOzKnASY5U_ZapILVFoL4DU7Oj45gFRNEV2hz1I8BCeMUBnK8Lz1rbZ3yNhuwJohLCDDD-DLH3QJOdO-WvYGzfaUaiuFX7TwdrV4bizycY0NYCNmjK5ePP6fvhQDMYaxa7uBJSZyjfO9JEBdDdZR_Tl6V2GC84nGc75xJefu2pQre0c0SFz9Q7bfJFWPjkzcclcZUze9_LxXjcTEX6N5ZipATyganYJtrv7YpEl6rJIOgkoBtyMZv3LxqLMEiPLuE6oyIOAOnSMF9US-qkXPS7ROTAtgMzDaBWv-M9VaW9HP41Z4XHMOj6PTU7J23RXHRzkaYw2FqLM5hpkGuqfgn2JvMvhFWeAEdDZxnunjrKyDDA4TNsyNVl1kbVfGIBWZNPlryP--M5P9okJEFGRgm2-kZhZ_P21lX_sSVkhmGzQIo64zhPjn8LxN09Tko-GXDpRyd5wDvhDUOKZMy1m2XMrS7nYWYM0_2EXcm2zgyn0VrdMKZ7o2uMLyJeiUwzRt7tRd7RRa2Rs_DIncZ78UtRstjLpa1oOAbv77yu_Rjy2HPPggel9xZmMrX08kbcLmz9Fwl0hF_o309BmqEyT0UsiZjO_LzzuR1_P4IyFsrUDK3IOvHY&sig=Cg0ArKJSzPF9uYaPCaE1&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUt6tOeIYOjGARxyi8bjPKMIRi7C3iUuv9-rgYhd-uYPGfQGqaHaqdP4UlBXiRYN3qozAFOKcVos0FlRVyBLbCh7Baio0XwngsM5O448nLVFqHb6DrZq14SMX2NRh-44bAJzi_6pQrt32CiNmCVNunVLr1f4RGtYDh4UindyKf1IX5Wfjxlgr6v_0fD0bwDDjMUdyOE2FEV4V7mfxQ_nYDyKMj6fDsJsboqhEE1BQoXlV-Gy9WTiWgO0cf8M_COT5Um9B4ANBMqGUvNd3iCBkJ1tEr-6_7YWU0she-Uq6F4tnvLElRjphKRYc2Dyk1xyn_kRFXnDgLxgnFjmrMewnAEI6YHoy6eA7w0JYVo6MVYGBR0hf_Zwolak7HCTX2nnUOJJbqc8z3JxDJ1x1Al5pbRG1pQsOG96p90962Sih2FcrYqPGhIzu_S75kS7m4WbvSXK3ljZL-xCRSzXKhWgP5QaMqjvmMG_qUwni22XkQC0qyLKjVbp5w8zCqE7tzMSyPQ3EG1JfAPLS5wHu-HGlagk8pMfNKO0dIlbcG9j2-8YlXSX92R-PZm4nBPfOFyBHp1ob2MGXwTzPszlQQdleSZmUupfLh3ELcMvg9MQnZyhDHGCXbUu0-f3xhbpvTyrvpB8zEZvGW9Z-WwyJ511AWlWk5LHD3d11_wLtAJG4Otg-_5UUvTjy0zABe_SEUN_mYOv6xhlxdK-7_1MA18F0ITJGJtFcQpiFRG-c_PNEPCOj1XpGu4NVrstXHF39VUMmsRUVCC68tbkfbMCSR1lJp75nuaX2fAYMyuDRJPwLOOkJYWY_clNcuYDgwPU82aSM4VxrdVQcvnOO11UNSiUZT9zz1b7Knf8BW8SFmCR5rKJ4IH7QtGdeT-v5SVNI9YSWw7Dtjt8w0P7tGh5apBPsxZZh5OF_nmHvcxRb1wWXdvLv8p5aoPtqlQV9fsCLNbtzPlMAN37xTHiwmuUE3okDpyE2SqWPlIw7L8jEaPx_POKNHXotTyPaJgIzxNxylkt9ZG1QgMP4UVWWRbISlVy3OxZBO5VdOyT-hOd4LD5SL_w6VHVazPgDFEUoXZonIWKjRrrSu3vLN20pmOFtUwx3Y6txQlatYexnrB4AxNB5BiUMx9vR3Ij8EwVPIvDnytbzC1lzEsMCUdUbrdZlB5rSMxNmvmeXD1mJePIX4A9r8b7MzK5mhPYB6PT5u_eQdKLy9QQkoASDnbmlL4DM_8137qFuUQntl7lpYPCI7cLFCzpi_IsxTKumu6ntwQoCgmL-eROm_04a9_uEo-xaRE2d0engcUx8iDPCVqTz83LSB3h4TJtC7GMJcAeVUmGX-WJ8xgVEV6tEB6wVxkEF3eQ3f0EBC-Ug8mUFN6eL4L1o-3bx2-W7SHxN6yb-ocIQlUDgy2vQg2od3raaqa8jyQYmxmF1vgWcURla7cjE7VBKlIpATzpTpQW8oAJCMvCfBL5RS5X_dOYWvNTtU_Q0GtcbUHRp2JfPo_swCkViItm6uN71ZQFw8QMZXvNDZhmYjxmVGIBMq-DkoFUwyOoswHLBt2zy36oIyDPt-Pz7PXgem3BkyeC5vcMKmC9NuXIBVI_dy2ZDaJlbjh_A_0rIm1td5_LQQkI9ReaCe4-8kyDIR7epC4EtRS-iHbzjCCxuBr2NzYcRr91VKdiF3iXNYP33RRgCug-D9zo1PWXxCnpPFE0x9EpMvEtBAycgB98MA_NNobleMUXW0ge8bHxbEiAiR959nqH_YLoZChERYPlVWCRrGjREyv6DogNxcXLMvdyiLSopSUNr1xiyohiRP1tlw_IvqFpmCVivwhG9N_LbTWQZ7DKgTB1o5itoakBeewTlyXM_TTC9g9Wl9RmeIb5WT5UqAqEUql342xtzFXgxe7gtmeEh_QycJgsLe6Obu7xXcXGVAQEDyZzI8Ijj45Lu7Oa7W8ey8w3Yc66BoJwLjMwNXiEK4eTSjJdRIU3xfRoIwhXpyb_KEdlXS_u6Ovqb_iAqmlLd07QxxQizL5YssxdyVbxpatFrYwkKPznyca0DfL2cu9T3VESckAAnL3-fUNv9Lo55JWAAJTcZP0AqGziBydKDKXRj3IjarwdR-SUJrmDcDCDV07eEoeFSfjvx1XsRQj9m4vA18id7GKcd1NmLZFCvxtpnzEUtzUfV45AgprT6uAvjP8cAl1uTrHztDvNeH0anusnipk7J0F0x3OFROZPuMAyVTWHnm5vO4g9HXaXB4I0MU5LZovHL6Gvr366uU9GfJfJckL8w3NMxnJGI0Ff52CaOVHyIP33kF7uRyP70e__55QGD-L7pKE2Y8cAvArcYTq6K1Gynb58aEthAv8dRqZdM9zfolmHCDOeVSv0hSmHr0E1YnK8YZ1JHN23_5-y5vmyz9tqWnVPhfgtDENh5nJuC2qtjDM_eqfUIzrIvYOXpd0txWFMJeDzW00eJs)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTtFJf66u34H4ReZ4THwuoyV6I1WIa3ZP86t2oDa6b6iAPaTAF-pg9WR5Im-UDEdcPUiWU5akrDExqhRBf7w0cEN1ZjFw)

The **fma** () function computes *x* * *y* + *z* . The result is rounded as one ternary operation according to the current rounding mode (see **[fenv](https://linux.die.net/man/3/fenv)** (3)).

## Return Value

These functions return the value of *x* * *y* + *z* , rounded as one ternary operation.

If *x* or *y* is a NaN, a NaN is returned.

If *x* times *y* is an exact infinity, and *z* is an infinity with the opposite sign, a domain error occurs, and a NaN is returned.

If one of *x* or *y* is an infinity, the other is 0, and *z* is not a NaN, a domain error occurs, and a NaN is returned.

If one of *x* or *y* is an infinity, and the other is 0, and *z* is a NaN, a domain error occurs, and a NaN is returned.

If *x* times *y* is not an infinity times zero (or vice versa), and *z* is a NaN, a NaN is returned.

If the result overflows, a range error occurs, and an infinity with the correct sign is returned.

If the result underflows, a range error occurs, and a signed 0 is returned.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* * *y* + *z* , or *x* * *y* is invalid and *z* is not a NaN
: An invalid floating-point exception ( **FE_INVALID** ) is raised.

Range error: result overflow
: An overflow floating-point exception ( **FE_OVERFLOW** ) is raised.

Range error: result underflow
: An underflow floating-point exception ( **FE_UNDERFLOW** ) is raised.

These functions do not set *errno* .

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## See Also

**[remainder](https://linux.die.net/man/3/remainder)** (3), **[remquo](https://linux.die.net/man/3/remquo)** (3)