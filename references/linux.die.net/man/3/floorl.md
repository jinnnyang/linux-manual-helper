---
title: floorl(3) - Linux man page
source: "https://linux.die.net/man/3/floorl"
---

# floorl(3) - Linux man page

## Name

floor, floorf, floorl - largest integral value not greater than argument

## Synopsis

```
#include <math.h>

double floor(double   x  );
float floorf(float   x  );
long double floorl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**floorf** (), **floorl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BBj1io1dAkIX8VrdVSr1Kh9V2aj5WtX_v0zhNLBTFhgc5C2DyKYGpg4d7KWuTXwUjdAYSZddpVOD3AIDhjyT2ZKWeeCh3aP1rD7l4PUo1NSwUAFZ4)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssZj4pFXZeSApRIlkr_6Rq9DEeroPzOLh7lzEYIKqwKGj0khiJTU518dTKPZ90wNSEnN6pA8ROuiNisxTJ8k9T8guKHx4R6kgq0VTMgAjmNy0zDQFW-ApELfjJjoRwlhRQ-bwM_YoQton1LHFMXTde9FkWkTWK481aAFtYabWD8rcPMuPuDsY2jufdTz22tuCZkGdP99PwA4yHgzwtFJLnZUV4lZOCQ_QXY-CFgezCtw5T2QryLlk2-ybtgUm4GanFEL-bK7ZqPTWyEEnVnui5w7pbqWikg-GBE3JZYjk5-pE7kQtswI3wpCdrhQoUER7_K9xo8_XUGVeFxPmwAjRHUmx7Gl3_d9CMwre3_eQOUmgehayEJhQBC44k0coCNuS59cOGzebei5_flICDtNAvo5kNaGMpGa4LClBYCAmrQSaoO_08qN0LeeBrgJsoEmNOBya8Cg16fnk71drKl8UQTxr9urC_W-HDHvwCE3ovagnFo0-eR3y2ldmKyPi5__WY1EqRTVGBbHKa8Eu7IXAPUNREakeATwzzd2umVVlHZg82ncapV-pHkMWSpj6PlEiliVshJ2KvBGg6eRICFuYXjX0b8ZRUmGlwA884Glk-BdD0pO6U_53FrslQlnTnsNBRwwvXSOh_5iZ76Ip-RUn1_hAPNtqioFl2gMXCCotgGvDj7jlA1harQrwD4iyjJgM19oLIDz43CoLs4Z9lWP553rQMthhKOtpV9auqEe3-bQzoD9KXGEroB513sgRKtuo1EyHeVDCtb1QhueySFYqsEZQmWRsOlSvJQ64_iw5i1dgmMZoFnClTUnuQCDMAyYt1fgdM-_ETb3bKTkiL8ysjEQnSMvrurFE_vMFug5JiZSXH7jCO3yUaJo3bJMK471FUIyqZ6sbEbFrMbvYjRUCKK9jlKuylKaZ2NiiVvsbdUfDZkUMRRoPsAeuteo568y4yZ3jLr2I59kcYon_CbmQPAvV8aX5omCe7PgbEPcE_E7cThfT6631XhnahQo3sEEsgkKi5MoRSPg2tdnJdNVJ3m9PiKaYzdvbwjGSEw3p2HRk-jmSUFhgv9fcEj0uRUai6bYhF6smPaYSeDbFa2RPT6iJGgXhximAjInsN8_7gMIy1prMkg-6A7bPU3IIFYs4PEM5H0U11AK_VLdNiY7wYuQ0uU5Kh1bUd8Yu8E09DXeHNhtLrFlRcNkutqEY5Ph5RBtClxUPt5QKsJaMKnyQMAbXl5g5Ca_P642EBo1imDoL8O_I8RkjF7-8ZxeEYxxBHMjUYBVEUTUPjGeUrqQ9cxPb8EUwJSX3LF6w8HD6lifDDbJcqvLytxOQYbZS_eBwBcL99JY0XzfrVo39NmM4ZBdXch038X_8V_lVcMx7gwHNF-yWi46ttCu2vl1mRQBb88s6fNJ_i4xXV_5FDPQ6kWmB5KcUrziPO8sQWaeIU9c4EFLqN7zdiydU1XorEJ8ybMLT3L0nzpccdnyoa6Of0PCzpk2Sy5wXFXJFyPLpERUy5T3yOh07O_2_1WeWF-1nt2T6nWr10zUBR76MQyLQ9ImheypT8EhJvUy4MvNyzkUDjmgbk_Vus8bqwbeOi07BrnQf5I1dCq3TIDMpJW6HXuPgu38HZ4HqoZgxFQ-kzoN2fU_lNQbc9OnnbjXUYXvROX1ZYwCs2YFYRvKmpbuiKmcREBePjbN2tt8N8kpOLF0Tdh6vhoebZrabMa6Q&sai=AMfl-YRUaqkMrWgKRcaHCKxGLJk-TuqIEn4dlvkczeyTThV2N0NQ6HTo4klCUiCK0NcBrq6kgWZe8TdiauVvAznkfOc_4Migp-QW67CxeiS3kobS9DhmF885w9Wwwf7vU9rv4yenOMCbuJXBFkNxXmwtZao221QULkWKLeQ-yttaKJw0xTBNTqDPlE7H8b4_ODratmpG5g6VS4cuGTo8NuLcSXPIwyxKN9XH8XzRfA5d-wgVw2nbw4mFNAxyPh4A9F5EA536BqNLvCan-XtmApCTRfTp6phlXviuT3Rx8Ak6Z3KWz--kCNku99EhOwDzavPN7SP1UJatMtdx8IUszED1jVpjObE3CfKa9n1RG4RphZknM-zP779U5mIM3ztxbaffkpFIYrgg2FYJUZmqdV0jvKzM71QaO6UwO7BTDd-YOyXOQpH-WzLoHOdIqvGigxBFbZC0VkRhza2RNuQWUi2cRVpvofjW19-9NBfY5PIsWjwfgTY8x9ksxjqhEWqXo3tI4WBsg00cnOrcqkLHwAPZcmRmppdhzbkBSWW2vzuopO-sJi1myYwQbUWpispURn5LxRcoencZLu-F02_Xcaho3Ke1en-F5q63wJ1f7d2DS850ec4i2C9GBxKeMN7LmSMKYzCnQe2nRkqUaiuWn1lDrZ-v0qMvB5esyO9s2iTRCAW-uCJKeM7B1K3c2UFki7GTXY8AA3bx9_PdkVLTOe3bJwWRrFyxjctLCQHUjeRfeqRJFkJ9tYSxIzhYOcbdZQ2hC00&sig=Cg0ArKJSzCP7PI6uAtY_&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVVCJL7W0KwylhHmAxw-618x_8InS-rVD1m_u-FZ0cHeHFNCeFAg-dBhs3wj6z9a5tFGnMmp7G18jouh6aFMrr3s97u_XjumO3MJfDj2vXvqx0_MyAcgKUDXabL-uH_0gm4_SY9PBkHxDN0hy_tTtm_eP-JzdsLQpHr51qS3xHhjiFxNUsfUU5nw3eDZfjALxwwl9V-BefYi7O_bA0gC2rB_lYGag3u9LEkYaKspa-07zSs2vsjPGrxCoOrblSt-Wx0qniOSKkHxiO5wCAgxI0cd7XMc0Mx2329MDOzNVJ2dps19lnUqJ_bgSEvDFvEMD4zhdma6Ma_yAuckVPE9NVJu81sNn9KxoHBPwuJgzeyyLwraqWjFw0Bes7t0fa5SpH_2G4FbKhKHoiFQv62UdWOEGHilmGFnJEmDxZ5M-EKLX_DitfRisW6c0-WSRP_ru_PTxHy8Gag_Dnx2tFsgOWgrTluvdWGWMEtbwKSy5hrwueUxRSDFNBHwm7pG-PWkAj9Ga0WqFvsbva9rNCuzenj6w2bJkHew3d0NE2V7D-SWj1KXCVXY-053ytq_vR01xgWkaKDjV12g5QiMEz8HdDr2tVIxqFHIV2XLIzmEpHJTV7lL1rzbqXOcP5U9yn0AShup0ALLFTUXaUeAJn_Cqomb8icyWM6EeHN7FzUVDOk11kpeNSg-8tyFCUqupHAbOFC25rCqhooALfbN_Xb3jzqhOTpTAmLHR8aqugFJ7ShGzKCMyf8j9D7aYCVd1YVbAcSR0v2-PGMkfugGrhYbt5bueRG2OxHPxm9JXwvBjNeFIiDfou50xV7xCVYcZmomw635jokmRY0G44egidPxOl0l9Ak_Zjc_u1gNpV3bc1a0qq3vpIw7Zi5fTC_SrACNm1iMhY6RhFIPrVr-yBucLu_VRdG-uh6Nt9l6rElBFU_IJ81rFTn-7QE_2G4dux1RZmwyMMg1Gvyp_PJbhKmQn_WFsrEaJza6A1Le_izVhAnp68rd70DDJp9ELecUA5vhX4lG9ZWu5nz6a7RuWzLwn2uPo0hS-Tn89xUs02NHZNIzdl1YquutlPOCI20AW1qzd5jQ4swkYimiWvzu2ORVKE-gY6IjN37HCoPAEjrjAOQR2TA725uqI-FR0RJw_yJAuFLAURTe-JQYOV5vX3WLGGVP0W8ZJ77Ax8Bq1CoXoQP4XPouL4Ao-afTLMKkklR88tpr7ddhFy_QeG8A-9d98IGNNvQd-WfBI1xJWEGoaTIRRodfGfZqFt_ShAg6VVq5nnFq8udTQQQdcAvRz8I75NAPUfDCHDIPWkgLbEUSC6RPmNmdklLRqPv6SsHsuBUT-LydEvr8_oXX0H7VSm2Jvjo8SzCECSRv5xHxFJ6EGIs-wEi-tPuvB5FO_cgriJixz4LNe1SQHGF55Yu6cwAHwWPX0HnAmdkpI-uKa6IK70wgjiIm9sWPRRCA7r8Aq7uEkhtoE-ZMjeCtPrA3R0JOg1HTAPKCCuJOAn4853y8enocpAVKBx1OYB1ovSE-HcWYxM9QA8hCdhfHyKBeJb6LTNUyKLJp-kg7bvIfu1uiwy859g34UZkHStfNP_xTejFrMcsEGuyMoDAr_8Os95IZIV-hUcBLfyJ5Dpgk_mFw2OqRwnn0HlS6e4tHF3OUk3UIujW_j5aEDGMn6ofYSn_zivYJr6kXXF89tZKJF7s7m3SeaGzBYamk9-4-Efj_C7RlOd1h02EiGY9Pp7g8quRef_G7pTn0AFeynvLcwu8CyjkkAIMtX5qrXeKubomtF5n5Wf_jt3cmWDd7JarMoHBdKzpDCV2iNOahNg_khDDe4Yo7zual_nMPex9vp9WHWLol1t65FQtH5WJK7lgHnDyF2VOn4KDJD35R7i-8yq2tdEnEk5iGbTN-2AAz_Cfd18ufu9GuN_RFfoJQ2b0GAJcIKjjdCJeao52qqV5m7Rfv-9eKcugo9uYx_ClO8woIBfdl0JZcSdx4xA1EGrSmCXPkHwq6YaHt3m41ywG_7k_YJVeJMpSNetRgQlUDtp3k6vm8HhL5IonqdhJ8Flj9K9zqJ6Z6Yh0u6YvFBb5LCuVTq0thu70QI3fLoB2VJ_NdzehkExc-0YKB3jrSPVnVj90EN8NMDsqs5qXqFgIt5FJ9572ug_J5TPTpDTe954BelD8t8gzDYG-He2fsj1-963CKoJAV4g9m865J9I6n-Wfm_EuUX5RZhfO9o8SLhsbIkp5NwxHRt1uf2sf5r_jXkhAMBBoFJMkgq_vokjxQAhxNVwyoFzPv8FajrliI3W6d18MSkTiVFz0UVUIu_PImYc0vs_rhdFAbc9cYfx9VMTwxu1sLdGroPC0V_d6UCFVu5fYHLUOPaB8v4LC8fDCXw_12Xt9AEVN)

These functions return the largest integral value that is not greater than *x* .

For example, *floor(0.5)* is 0.0, and *floor(-0.5)* is -1.0.

## Return Value

These functions return the floor of *x* .

If *x* is integral, +0, -0, NaN, or an infinity, *x* itself is returned.

## Errors

No errors occur. POSIX.1-2001 documents a range error for overflows, but see NOTES.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Notes

SUSv2 and POSIX.1-2001 contain text about overflow (which might set *errno* to **ERANGE** , or raise an **FE_OVERFLOW** exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff is just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 128 (respectively, 1024), and the number of mantissa bits is 24 (respectively, 53).)

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3)