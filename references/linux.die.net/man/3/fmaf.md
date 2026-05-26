---
title: "fmaf(3): floating-point multiply/add - Linux man page"
source: "https://linux.die.net/man/3/fmaf"
---

# fmaf(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CsWx-J8u4I9Q26z-al2L6N1K6Upz2yQWb05Fi4HzThqWTNjcfqthzSgnWKrdH-DK7KBLVLj1j6uVCtQBRlK3Uzq6_rpYyIP5v2hIvJUChvCm5Q7yU)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvzwd7VZwuTcHFElr1L-KUUFSJ3tGwKF97ojKjWVyILyefbhnIEZvPToPGy3t3Nwdj9xxnEToOc2Q-MMqotwhLyvgJg_rkyZRGPgGhZ17ZA7Z-nU_WxDfXf8j9IO2Uq3-r48suEaZUd7ahYfrmZcadQm__WvqBFwu1C_Ux2cEXQezIDygPu9P3YTbZ-ak86dwDoCaulHMlUna3CE6iwH0F9ayWZ08uDpjqm-0_P4v7C5WlVM-kAmJqOnCBIkXja_V0GC1NoLQOKKLA6-RZ3dswl69EyCs77wcgx57jdENa7ve-Ns4rcE5N2u9a-NRkSsIg_Sz2rxF3EFsnZX_BY6nJy-SqbSXRwU0zNAyXzexbkCeV7tznTToGEdQ6xYMSFA3sTxNKO85RlpGQIVvCJelaSZTu6JqfwXga8l2RMlJsx44RTj13vGpQg7iJZ3c74F1IRhGOg_3R_XdEgGYaWqdRlJuS3zWHJnJptig0r3KiE8y8wOlol1N_JDTfRuMsM6RU1V9YNOAOZGIPpRt-ZltCAhp7zgyt56XjyIEeVHTOY2bVM9KdWZLaTVKdusUzA7HAvljC2HBZxyvRNIpGBj_3QhpnqV2zxPNnSQvDk8yv8xtgxJXvLdVamC2ejHJMJCwfQkvg9WazsXdm8mLaublV-2pTsq4H8mTJuAEzSKUpDsXO0rM1G1u4jrQQlGL26DmKh62E8YtoZos2eiUB2yPAjPI8y0IWR_xga4yHz124z71ScDb4LoYpx58AAg60hrIBLlpVKFV3defQ7j0MsSTi-EPIdNlX-yv67zQryRzbwr161ax2nUFeGVIDqTlIxTwkb9xFAMWWtuBzYyVNrnlSMGbGJFbZI4NzKxY_7j9T-1mwszkt_czQgrBeqvsc3kXErCUuyrCJosbMmPxgkaxqrTfpFIbel_qs-xnbQPLvD9NpfyElr-V_0OSkWJpJ43ClNWEePGYm0a6mQLl1KZ8kXZV70oEbyQEGr5UdTJXJvDaBF44LVynXhvIJkAx_xrdpxGUb1wGkloJdh4mNB3YUv3R_eJVa1u9eKq8Q8PvTnmmaCaDhcUHaAItcsJ-KMCt4qfKKRDuXrT3tSYJydpLYpxMzYotKkqC-Vc8eJIXOMrdA4RzRsOv_tDBD5n1yQSo9a8HqOHkq0jWE8heGSADeptdxkURh0_pLGRvC6lbDRJjBcG_i9ce1sQcoCWptmrSMeMmv6NEm5ra-RdKxmSzTweEVKTnbgCPJpcmEKGS-y51CFDRHYjIM7Odjrqrmcp_nKn9bNoqQr3laxFrRNcp463fPBg4ldugtKB5-BV6VwWjjAjUQtlRDtJKX46WO5rbtqDGwP_V-QBukkL1CFakJrnZPRBz60aZ_m3FEqUcG-hF5zMkUGMSbHeYusSgN9DAfr0E-EU5UZO5vDfbpJkjYaDhtjATgXlXZbhJ_0ZkwIEsr63N4hFBeLz2m2jPTFFsdwbBnKmfUFYx8s-UsEuePCoRh9uHJ61SPDXotcSmPyNspoLCXp5NMUhzqyDlqOfm9ZehC0Ax9A-IOxnB6g8I9L8Fvvlr_NXsWAoicLCc9nMRCIAubqNxD4JzFp-vdFF7dmA6ynDN510xM6_5JcVV7rL28hXnNhV4AizJqkgdOW6q04uxUAXnwH9gaxbIcX7GQLe2Nd6BYnrvJhO7JinpbQYsHT7KCN2CkJ7h4vbw5dHM6tSswzoHgj5Ag0erU&sai=AMfl-YQvL_6X50PPEUKTjcF_-zBQAx8c_smOBkKuqDiRp4BmvhfrAnlPMCGn5vZOY4KokTj-oNexjzZZGz0ucQNMh14wj92oG1PUqdvWdmshMwHMkk1ou7Pdt2Gik3rhY98cUKrzc5IXRNmT4CSSj1taMqeqU-bENOkT-sAD_8CM7SqUt5CIB2mj2v4A0lN2epo1GSiBTTnDmJ8bGK9A7rlBKt6jJ5i-LPz79vjV8HXo9wx0k1UehxULDsRHp1qmY3kQmyqhunfarp81Sx6y8xVODF81sSnwUcPvZIkkcziosln5GZwUHwlJGpi_fC7TN73lsEKg7UpYK3sYDgcPDlksB4Hw64mDFSzTI8kIQEyDpG2SeeFN2eSv4CLQ9vtlGyV6-IOUrYWG5VV2eo5FyC-ugZxZfaB2WyupZ7aMHBI3OhF_QfGMoew8cNJAGBIXVqUZYxNeTTPaqmLur8cidHCVmnKjo6BBuStynJkmgU3lYwMBvwYsQnVEAj7MDLG0AGPmL5JwW-KiTaBToDa5B5kVy8zpuUrj7jqNanp525miJDtM6fYoHMGpB1ZiDYiZplhpusBOlQIR3nxPD2FHsU6iHFuzLALfvIqEBwjlNroJopgNMjjRE9Do_RlXP-OGnJbSKa6uHhRLL6ZpHF2ksgjv9761UqX3_wxfOB4TyCnUmGTKkAP1_AJX2hWIydVkcNERDI4yVNnNGaNyH2nEMK6vDjyJdLVG-xpebByfjPteXjJibZoa0_e6_ccX8iRplFD3X2w&sig=Cg0ArKJSzBRMOhpqdQ68&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXVWOsrbZaXBz5j7rF2ss3kS92XI-UQFZwTwmLe3BE-6dkywiHBdw8jAA-kGKhfX-vXRjIZ8KprixmElFStY_lO-apZkllUmJX_4kDHM9kudWX3JLPzt4oEWqemR78atT8xK6Jd-TH9nrZbwMKisB28w_mBtFTRYHRCoI-xhBaBkuw7AFL9h7hrtu0tTDah155pIfWyfr2fUfwrV2zDLuTZH-fDJMnus9BenrSyS8qQLXvGWD9dWRNhS62nmtI-IDIIhTwQ3hheFnZAM94CJ68ao0kDaViCjPekMdjGz1oocoxgYMuFoDI0FTBaNZMdAqz3ALnYlhuLKrgpdaP6UpMWcUyH1Dj63o5SmrBq3Wrrs0QymEKmkSVTPUxL16L-_WZT_jTEJa9KTwc3SurSNBrEIWEwZ8Gk40mnxH8U4tp1GFuqQhqGS2tHqxESEUyzJRZTYcNChSxxHXUS58Z9AwcKb70ogj-ulfMxg8yQIMT1xi0Adotcqs4LBD72G_l7edDc7tSug2eFKiwECBoBq9gIO5dXSwPekBBJ2cscxs6p3Pz8fpwtN-bF0xZND1MV3wtW3F-R3bw2ysTsMZr319TH1m6WBZlQ3lukPCeIoTL5iR6Zsou94cJLmRoF7Sj953EZ3IxpYfwiSHq9ek10w2ZtTmCsDhJlC6_UgyenQLak5IEEORdKWRMCRnEkFxWQp3uhFzR-RvSNm52r9KSrYQSZAKDuFARZhF8Zau_AaxYjR4UgJElK4RcXVcRE71vOdENZ1ikGfTbwFL__4gunea2SQLCuEBCI-PCpNGt0TqWYWd100Ic8UzTXE8TauHJU3yjNhvO-8mPjJSeJyjoEoPogEhVkfZ2wRIjSHsCP98HYSidllV_gRn6g_u5o7DvGRxtCVyMVATeKwehREXTw18cwEtW0ke5HJ8idm6i3TuMwq0nk3II3Fjjt7uCV_uzCD3-MbcCNJ5HdKzrwRwBTzl3KRH-ewAToOMx0Vp1TMdBgujWtANlYV5vO9PIvJzPYM5m8XOpP7zyhhxuPwjezzPy8kyfKVTESYNxNgfHFGnsmqWxXvUc3f1KsqU9CoZjVRyikghiOOHcBX3V4HwiQD7A_MnXqyotdzx6c1dMxuxmBkXwsfQpmVH4rTPk-oaPBU7zGiuF9ZKjN_O5ulURk5ASCpdawaRFvoWjn1nRJTy2YEU4_R0A2C1mhG-s23pDqrvUtJh7N1dZzLhu0vh1nB0_BIqRbXS8-v1dHuhhAmAFk-Vvl8VipZGLc5eS_4nCI07PxCQxU48pIiuC-7_LpAKXmCU4oRIP2SNzzE5yUTqZHSVbv87Q0awXXQLKGCYKcYOC6jVTdAppmVlbZ6g2yVrsjXYtdOb5Z24s8SWXr91S7LBHpOazugZhfE3IuUgFNp2Lble2VLn40J9jy6sm_VRM-67X4I7FOogSb74N2RiHBWsJKcWt56B2OXkbiDv-gtkI2xf1VSXPnlt6MZM_oeY6SECCIQ4n-CTvSH-5WvXo_N54c4mQ2KRYki8LOmPPNUf4sN2PxDyCm--Z7SAkE35xO_AtVm5igkRjaMzxE70DSYED4daJRtlOXQTPu7yEj4vI1PLW0BmUTlcPIhna4qxymhvBzTDvAdblqDWtaaHMLshXzGkV9cDIpdVprgzfPKGgQwaJYx-Ffg-kq8bkrDyFk6wV0br6oMBqTJC76h3JkGY7yuCMURBZBPE02oIdog-YT-sneuNqb3OjSOGaI60TvIb4dknZrXiYExXHMBjwNhLlEQim820x_YMGrw0rUjq7ijuz-407m-wwcmTeQNDcLSBayUzdiO6fgx3oJLLJUuvLZaD7odt42RkYEaWoS9StXp8kY0-F0Dc79x_k6wCr-9mFEDB875nEdtvq_6c8y5eXpIgKM_OVUl1Y8iy59S_YkodH7fhYKYhWVAQ-SWLt95nEb4-snNPSATSkljmwMFWAhhAjS41gKO4MKeZEcTnhrS_qT_fv2WSqooTqVYgfvmT0Nx3sYYVVPHyioBhJs9Al-9sgjibZVUVoatitzsyHsRkiww46jhH3EbAS02Of1QlXGePtngU32ddhg338gqJFPt33KJBFvfLZXBTL5gZEGhAJAyeIBJeHsY8UprPTyf2PJRGTRtB11sj9_4jOISYAyPU7kYzcf23jHxCJuaupzKg6hezq0zuP6H_2o07pUZq1B80_lL0VpIFA8By-rGQ1rqN4tTYNSSghcODB_H_uc6rRL28UMc806tfNK3EAOG9NT-LvZP5UiNM0Efv3Wqp6g6Jd1GdQ-TQ0gBSIc_j2QQw-Cv71yftb7iHdQmLhDrAWT5zhbLDELEbAd_15RHvgb_AvB_qRtdZB7p2zPGBSAB7ixgfzKMZVLNi0Kz6BbhqQ)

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