---
title: "fmal(3): floating-point multiply/add - Linux man page"
source: "https://linux.die.net/man/3/fmal"
---

# fmal(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C3o18G28CaoLuBv6BjeYPlPeF8ALSqLOEhwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE4QFP0FuDR6TRiMgxt3YgMPnxLjsEPbKsaKhPw8kSKCyY4WQxzUvDFNMdiTJg96rZNXlVOIOlZgYkFNKQPYL87xb-d_uOJbLvX1QaAH_IhhA8FvqJwur05HzYXNuGGkxbpsNlncD1mmHT3JouCFPIRKDAiPNOr0cTcT734fXjsGLAT1pUM8RC8LUtJep8u88ntb78Oy3Ob2s1uDGcG9rV9zAvc-qKdkEBRdpKqAfItbr6KidQ7u1Fk5zG9JCtUlORX6BBRJgPcAFnkn5uFoRfJiERsRcyRG4v2UlbKEuqWpRrhbfABPzk5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljt0N2eurKUA7EJVynMlZ205oiACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwiM7d2eurKUAxX-QMMGHZR7AS7wDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAqHMCQRIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwufdnrqylAMV_kDDBh2UewEuEAEYASAAEgK9cPD_BwE&num=1&cid=CAQS5AEABaugfXXuc9nwgMryfdrrFh-coyzi8tV8tM-r1VB1hfD4RysJHzbsC9CGxN3EtWTmSPar3iDjPRxLk-Qj2w7oABW8dwjuz_wi8hJzxFBMF-v-J7PNepChxME36JskwN4Zzm_PGTU7aDtIdp3V3-PU5NNH2qBcVc5a5x9D9WW1C1_T1yWYcovYRN92PFWdjQWjhM50vMzjQW-IVFiYIjWa8l6RAePoiGlGjv3fWt8rzTfBK6yRrz4EPeQ8NOPW7NvB5MSQhhKhqHpt9G7d-9vduOxXehW8rNjOd1IiEUQfyQx_KD0YAQ&sig=AOD64_0ld3VTiUVOfULHLqbkvGbVqR-Tow&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIwufdnrqylAMV_kDDBh2UewEuEAEYASAAEgK9cPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUxK0D5xq05ixBQ_bkCveVMTSy5DmRuLY-u4bm1jRBqMxeHJ8OWfmWUGss9ED9Uu1_oKFNGQg4erg9Y5sjfRxZaPmkhJRBj7uJ40Xm3157Aen9nGRQIhFg4RwAqkhy_Daz3sj8qjlyR7qp4vHGlUi514ROz1_VHalWkK3etN6V1IHZRyOJ-415wjwtk84UiXmS1pTkCta6cvCUQdMwAX4Ltu1-LwAVhayCvlEUQAGxztCQ5WYSDbke51PzAcffL_4FxBBulT6dUOD4i3H4I51qtjOSk8O0nk05kZbJeDsHrLt42vbsW2YbCOTYSzpVVEtBlQbuaqlPS66XFq7768_IVhQ3iqWdrLKcJcOq1-UFxnLAgfMNvgKA7L1ZgrKlIZgD0-ZTK1DPrvxjpUOOR35RZAp-sUbtp62ZTcLohigfi5aQFr1K1aPj7yYtSZhmP1xRMqUXxXA9Qo8X4E6ldHatmsVqFvDlzALIhYJOcztoc-8CGAq3_1Rx-O_FuHFhxF72b6_nSgm8lQKEZN7fkKUtZzhgFX6iu9dOHaSl5s3sN402UgFi9BB_dYIOnUQEO1OXHiPV6_P5v9YWVC8_IhydnD7ODDF74xaqpjtpJmW_Aujy2R5nZt9KbW-GBxz802_rRJF2RHxKhrxHO00-0iQOrVY6CMd3qlYUHPy_fyHu15URFtf6ARlQy5v0iMXAwgsweFNKINSZdXOzuRg5ZD0s22weejDfvK95hE3WZM9g5b5EcDjnFtZc80tLxICB8YG-RdJeUTE3SM7WVEpGZDpF9pPTYcrvwLl77-SPgdmJ2MNPr7gJOE7G0nVnXegutfQFgFTx1fue7dkz_N_44i7bfoyfvjB3HxHS8LWfX2FRkFC-rmI6a3L1y-lEJvIxycSgEY_4TK4pM0FZXk-VrtIHNhI0S_gh5fog8rOw6k76tplVqpBuys8TWY5h0QnurcpWi6nWB5V1cdsQb9YELVu6ivnt1mx6XQ_UaS-8_fJ4fpKllInKSxUdDNJUAC8K42KqlcQ6vCP-sOHv3M-wZpuT8dya4OBeAXcg7keBiBNPaoBC-BI7HI47DJwANVNBwdouJ8T8Js9b2c26LQ2PKet3eSTtx4zDeV-2mUcUMEqCbXtOz0f_2K9nUstqgt24q4ao7aynYRLQ_3uLnZS0TS8mm0I8l6FrpKHVG_Lh1z5DrttOVRqDVkb3QnhJbPALte-RPhYmzW5DhomjliQtRpxyKw1MTXEHaYM4_PpJ8GoVzR2HWDq_CKH68vEtaLmB76L1WkCOdcsgN6XLthMyRHpxiu6PlYMqyb0F3CBSqBvoPknr6GlLZfL2h4P35oM_A0sb3tpKwKneXzXc0o_gjGUber4Pwd5WGm7aaf8Pts9PTtQpew4Wx6sUljzv4fszvvdbMyomm-OuL1tDEVigViGYfHQ0AEnq90SL3Ffn8QKfdVd0ro1K5eTbgkGpbSajl8zImYqrhW0fDm62Zke5eK7mlCdp1kuAB9yfmDnzEa5_mTbLSScr_76JwPPjfb--CGodJaLRGw__i45l1Pv6tAgoOSQSnB5rhDomELhHvm6W_gEtbK-7zjLwDRuYHgoaGV8BCB2Jk-ypOCZ38yxS1QIml7rUv7VZlj7tVwBBvZqfF3OtFGViAQlZojQY410fFK3dv_nyT4WdgFbk9A0y0xgisb5YDi3p9UnnMZGZqvQxKSQCTjoawTFRUIqp9Hg9LOzzEhYxdTw1AlsFCcDE-DAB8aKX7qSaIu3rF-ze-aFsuOw3el-z9ckWCITTua4Tl3nCPS_7ejIRMmSQCQ_tImqLDeSw-Hh-N9m1UTHcdK9vwhIkAQPDHUBYCKhEdnyKal2xhD5n-esJLqVzG51Z_CYqAL0KSOwMu6ki-X-SlPHBr_idayTyaHoxs6Ple-k2UG49Qxoqf8rU0y1Bd93h3023DvBzG_QUDFaohNgPKb9_AWS4xwIsHlV7s7f6RrvoxuC6iGBjtxHS_ReYOHEsdMfN_GMPRJwJdPGTd_XqKrtX_HDAeLW6Kmt_jOz5iK2OZqIDj2_Tobcrr7ZWR6KsNiCa9nC7sO7kS3PczMg7voPPDJTN4IOqhPWLP3tzpbJ0ue3iWq8z-k7-iGZ14fJp0P0b0eDnjSuGUnNSudIL6q1hdGXZR9VOj2H9biw74a2HuZkpRQYf8EWsglyu0KUYXlaG0c2aTOXzQYZCNQTq9Q83w0k_X2XpIvKsj_LsIc2QITzYvEfvF--p4UTP5KgDcOF0On5a5Lmge4BZbBN3VZTsHyEJncXCpbrU2iJRByRyGr1_nNV5UUdDad5ULkWCZOytAzVVvvUP3RSEt3EYwIWabWkadUX6oVaowDD1-8NBxfSR7MHAWIvVWIeG0Rk4Wrc5SudzYfTJxzu7XBt70c9SZKoBQbjeg0pHM9TOeOni_OWLs9o9om8zYL7sOkgULvdnd5IGU3J0VDL5P6iSbgtl8KkauDpBj_dp7yId9zQGaonXX_pPCSMOtCeJd8Uku8yURsP6ozg4dCY98UH2evg10eve8RfHS0l2Im85X1qqXhSV_0Fcz-jvMjZ5EDRr0wcI9Pzs0B81Y-urebdtWt7c4se_llaNzK4by8K0_d6GMDFMG1qFEKVLb5DLdBCy2ilHfmNw0-ZocoJ44Gj4t865Q9_RP_QuDACTwVKIooDHGYrV_ok9Ot-U3ZauEYWCDCZf0UhOtviXf_NFx8ozNN__p7nQU7EyhGWs5e3j1xFT66wurHMBn&opi=122715837)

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