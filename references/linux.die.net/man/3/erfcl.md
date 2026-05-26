---
title: "erfcl(3): complementary error function - Linux man page"
source: "https://linux.die.net/man/3/erfcl"
---

# erfcl(3) - Linux man page

## Name

erfc, erfcf, erfcl - complementary error function

## Synopsis

```
#include <math.h>

double erfc(double   x  );
float erfcf(float   x  );
long double erfcl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**erfc** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

**erfcf** (), **erfcl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600|| _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DoNRr06v7ZvOrKBe7sjkLtiE-NhwrDVzOgKDMtB1Bx7VIr5g23HxI2MJnwMXGDptuPZXcPzTR2qGIzWUut0dBs7aNTnAbX-JaW9Ze2mHKx4za4OgI)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvDlnQWPEB6ZA-VidrIA2AeBAkhXX0mL_WCBzPgY5elC9uaAIu-2Kz1AUr3gC-Ui889Z7fh5Xo0NoL0ZnS6ssBRnGoJki3JmmzWmiw207ZTz5hnQPwbMEK3A3vYjzg-dBnTZLfYcc7hssc4wAwfNe-HWjlncRCz2x1sHC9qED7ymD5wDwFJLLOvWFSh7S1ZnZyRYEVni6vi4kn7XurYmu4F-1JtanA-TkGnS5i-C6zbI_V7zuX7c1TvOcpCJDcOlnuMAjgF-hwAI4HaFIgdJc4qpOiDVNNz9Q4-_2WgBJN3P317ETr3uMwIqT1sr5ZvfPgiMXovIljuMsvpzehVDVF05JRxRW0k8Y-MRbdZTvyqkS5F2M7fV0yPVw_GsPtzUUN1X8f4Xae_LXW0N9lqKySKo9kq6I7Sk1ELbFfx7RVFO9PV89ztASNG6ecMAHFT55IhVJEiACE0KMjlWQOnCpkzR54dcwFjPj8rTGga4TUvlysZLL2eZTySNJc1uLodnyV4_ho6jC-P08iDYuAbZNTsKCn4RNU6T6GAVLip5HjeZfFX0w0E2V1evI-KF5Gd2ocmIqgJgnLrh61IICzMgUNOk2XNVwswWAqa3DYyH5EV-q2D0ew7XIy8VAV-uqonyfym2f_dT_Quo-fF7MhIgiQSiti9F4b_D1PEQsDwmw_rbZ3-WeKJpyBlvc0Sa3_rhnCgNquzQXXPlM8GGA09wam5hWxyZM1Tsur6tbBSNUYcLQ10zovF_QB4Dn2tzAi01EDpQoPBE7z92UB3hc2vRz2yjLjClwgtkr07QYeYpUkjONBoqVTQN1hWIUyTBJZs8viE_SraAQxEKtbygcw5jAqLGKHRZzI8oWgT2TwUjrQvU-BWqrd4xQoNrWZyoNk-v-ZYjxlNIqkNy7svdVtc4mC3MKxbuNJjf3w3T9GPz9hpJa368xUXmghErSDQyQoT7akgnwvjVvyCeuf_2v_8gyfa5NLndAKtglYpnSna_kvcpCKr5pUPL5Ig0cFS4hT0oqGcOE9N9h-WFWqMGoCTwcBM-0Cvibj5AQNbv-mLNc-m-WDA4-menqQOGteq5lisgNHxWZF_LekivU6FfItIMpq-wagiGV-I_18Q7yFEduu-5woRiH5Oqi5RgDzVCmg1lhBGBwv321UfTRzRFuAuWitYwp_fi595TnimnAIvKb5J6TASuK9_3Aq-RRUzuTNivY6Id0fyryKoJSHIYxpW_MDeoaEAETQkR5B41CI2-IBJdxHo8bFOThtw8AqQ5W7cTJfxdYai0h09qDKsvLJStRONuvBxX-0A1b5LtrHl8Tvl2zsGoiUd_TRJTLImfDnuC-kE2kpoXck9IJ8R3gM65b_bWn8f9A-8ShKOZ7e6zvBh25NxhTTqq-Y-qE0T5TcMoz9jRwFMn1sggUj-S_Ahkfof_PKDnJHUbHjSy0CEcAkBqHczuVmmPE9OA68qPECyzyy7CpykoyCp0dnozwDEKSbEmwULF3lBaK6wcXrvoC_Ea6N8fIeqqhO-6tHP0mv-TiRspgyjW_NSFecxiE0CI3LccwFbNojskuzwFeXoBtpgTeUPByGw_ntSh1s8xVpaY9hNHZjsZn1ZMhrLcnvJIbq9tx7ki00Pees3Bth5UAij-x_8JlkS_8AgWsRggFfpNJP1jyP02deQ0PKEpNdu9GW_bp2GJ-oYzwNkaOYZhWqcP4C3JPJIjzXF8-DePaM&sai=AMfl-YRb2_3y_NjviTAB5IZlYnjYRXeHCCLC2-_B-eNlHNSjOZ6HgKtTTk9YlJ_6aDhsE45n0409DhhMBpHA7QTybccY3fCgSlSQuoEcWom53FwFYMDlAuPfwcO8O5yA7ge0NCqMiSJ6UT7Ni3e4mntpqKJrVt4hkatp8opRgW8Cny69GIspZN_iXr49Ca2WmQf5Xaflj-n1lW5NdIuQ5NDKPKXHfmNJvw1wh2WNRKZaxOkBSR3ItuXdirh2Dy8lveuULAAmvnhbA8qb6mXM4lXoiaSKp8dW1U9BhS_eiJRWLMv3WGvAhd2PSieSdn2NuZk-8W34Umx16rCpbpyglQfDMguxBHd8vzZfcPM3jK2nhsKmFwODs9cWhxntw2FYwKj9LnqJgEKVb_xTrS1PPxBPW5EpdYQKjacQ4Rru5PrqFFgb7i9VDyIKwHV8AgYQ-7Vw2OZQCUeMm4haT-26vr7phnZMiss8GI4IFosDHyBBVwo6XQNPGdLcSHKvWVLtsTYGhFwEoKn-sDOpH9acf0btgLPtEIR-XF6Ni-Yebpqf2MI5bPFo3QSoQzbJKWP0J6fDnxXuJT4ArKB55M-NLtRrSAl-L8ur0Pn-3xSFsbOCEplo86PFYKya9MhLQ8YRs0tOwCRE55FdQ8Khy-HSkO47BOBZDcmZ5XByjYGCBiem7gakIUBYLvsH3Zqqvt4ZES9bq6wVXeobJe58fmxpliNlxUl5AfnyUTM1w0NgWG-j6qAcxe77vzuOvy6wkPh8xDcjbsAOfXWEwsZootImEIszWKVtfYzfWdbYLDAjHxYiv1uY0nlIR3ohwxT0VGU&sig=Cg0ArKJSzOoBYsOi_GS1&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVz6up_iEY8gqAlbpLuIIZj4z9vhf4vz0oSJG-0F3eHL4QA-YXFVTtm0mykWf8twRiDszFz9HZ1v1l1-5Pmh4_eIBuBTHm3FKCuPiNKtISaEV7THoHBniqs1EsY1Mv9Iy2jRwRvzZc2eiDLXr3RoEUU5xjAt3SCvDhA2AekawS-HVsUrXIbQ_aW6-52f8zkSxUw_5r8eL3RQTOK0Bj_0fzNzFlLTlh8ZxDxbG56wbPgbm39vOqmwrHA8gGS_C1w47HwtF76xDbqKMx8ad3z-AapENSaISKo2nbX45Z8PwF-_asnVkWc0Dzu0q0EImTRmthFZMc6lB7vv5FgKlpxSTJVaFETFGfBVcSi5-P2XH3ecEK4OdGmAeRNsdFZ3ih0d44Ei8qispxnLmR-D4DGFTS87tYCusNVZ4W_fe-Kyy8QyJ-GZPNa_Bw12YPVHNyLSFgpLnQYFeLpgehuBn1qDDr20xD7K93auMmeJRh2_X40UygbzOOsV5FdAcYmWxI2im76WX5ocTd9ZdzAr-DjyLGpvtCv67JnTzEpd2r7X-QtY36ysVmy-4gnVyXA_hqLDyKGtQdQm_V3eUHNvzhuYbemnKF3txywxQJCK74qa4n0MHcVnjII-VhYO9d_G7z_uc7Ot-714nPHfwlX88uYxO3T9iut-PYXJH9ZmEPtyvZkk_zQ5AqPD6TTABrnRq0dKXncntAmPeBjR7bTuC2kTiE6JwZ_7IwA5KWNzxdOtiyvufhdzuzMhjU52dXaJn1dtkWOIdyXvwUfcxfbPXr24OXQKJE8b4QNll_PESCtm1-Ou2gSdAse4mf2HCmQSmHrVfI2tgzt5cSDE0zhiYpm-Sxmtb3iO0imFXlSp7IKGBGv2feDRN4K1l-fPqgBXYTjm4E5NksO4Q9sj-hBCb3xUkelgHpA9QVTsYVdjSEaKCJyz6fD3EfpXJPKiXlU4uUNKK09zMiNWJ-LAlluWplPl3PY4rItriFq3veoJCpuGu1MOkQfZZkD6eILz8l_EGkxJrcs0acvBFVmwT7UW_3dGflVoRKQovHmD6XSKG-Gr0cGnI6vMyEEsaSJ3C0RtCh6yWaCHOJ5-K-i43FNLgP7nM2nZZr_s-rmaOuI8CO_FoTYegmdhWVCEDD_f7XsgbR8UlgFq0Qj2fxk0tRQ4N-Fcd9pZKnrjDWUREuvEXXZ0E7jajC7z8C06nDaMDn96yJ0_V1vp2UWTmg13NU29hpNdOzaffW-6KA_hIEJG6QqFU1AF4eLGQkW-xCfyDcjuuZbHeq8jwsCAoUlaisr_aFsad8od_LljF8J24ExW2NNm06VCNzsUHOwDQ8HQ5JXNZi7pwzmVCkudlDCYypXugGLOUuwPolc9fVn8lWxjCIPYtNXeWBowjtoBziWGPv_4Ng-p6i9xHpL_JrNLEg0y_MGdCMsMSJkwM6Jn_k6BnyJK0GS9PMon-RvKE_-_QmYNcXT7UotcwEPP34p7G8pDxwLKqYddAZFDus2LlBnvK4gnzslcrJK16NEpNmRBgyWnjrBvwqDBkwQ49d5EtiwJBB4VU7Hak-a-57i8VbTdgy81Yl4FpkPh5kTTPrrBriKYcG0qmkPJ7h1JnVFfQhXoTdPM0pDe0gUnPS8n7Ok9U70sTUcpva42QJG150lG1-9EDlEMCRptg5cGdufVJYJeDD_bvIMSpJc6_4lG4utfi2S6boOd8b18Pp8FL8CsydPyLpSCdbIgpFv4ubnwebAUBEpx1tHiKrLNaewRrkHw89ZKk4_0w7qhujppNl7zDnLel65JRNrcVu0tGwwcyiPP5jdGezjOHZ4dhEN1Nxa6sDXQKblK3yfumb4tt8Dg7LlrgX5SrpfYMV7kixWDksk9RGrtqeOxuGVEIPZl290DiPv12R89wcDu5sb5iPjpvwZcmfSkdAPiHzumiIq_zHGD9X1p7yY9ivWJiPB4fKW5zt044GMoTxHkra8L25wXgCpGt_5S98rOeBi_To6YjciUFIB75oRl3BobgWjWmAsi5ZpiendTMX2uTpmiLXqJgrJNqNX_OBkSY69WAIv_Wtz6xVj8XXsmWEoLDNI-tyauEwxpWbAToowLsdDoLcs5Mt7J7qpx1acGP_K4CXJNfvX7YQtAXkiHuSlPPaU-Bk9Gc7f_epr88x10z8fPjquDM8c8Y2xFcOW97Ek8iPFZKvka6NsdKiOovyOvqLCemqOvYPa1srXA4fGBBgdTp30qdkk1WVydDCSZKGEy8TitkZEy4ouGGgnc7_rZir8cvrRHhwc5vR2Z1wugBo-T0_dPOKbUDWFEnFyOOXKNifC8nNguCygc1Z0QcJCWzTCQBxEUUsSHBkSFFgpuATm0gbkOCkbjVCqceoclPfLIwtKCurR9kcAbTc0evQcNTXEgF0LXy0bWupCmUvGJ5YVyWWyM8Q)

The **erfc** () function returns the complementary error function of *x* , that is, 1.0 - **erf** (x).

## Return Value

On success, these functions return the complementary error function of *x* , a value in the range [0,2].

If *x* is a NaN, a NaN is returned.

If *x* is +0 or -0, 1 is returned.

If *x* is positive infinity, +0 is returned.

If *x* is negative infinity, +2 is returned.

If the function result underflows and produces an unrepresentable value, the return value is 0.0.

If the function result underflows but produces a representable (i.e., subnormal) value, that value is returned, and a range error occurs.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Range error: result underflow (result is subnormal)
: An underflow floating-point exception ( **FE_UNDERFLOW** ) is raised.

These functions do not set *errno* .

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD.

## Notes

The **erfc** () functions are provided to avoid the loss accuracy that would occur for the calculation **1-erf** (x) for large values of *x* (for which the value of **erf** (x) approaches 1).

## See Also

**[cerf](https://linux.die.net/man/3/cerf)** (3), **[erf](https://linux.die.net/man/3/erf)** (3), **[exp](https://linux.die.net/man/3/exp)** (3)