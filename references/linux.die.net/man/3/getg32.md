---
title: getg32(3) - Linux man page
source: "https://linux.die.net/man/3/getg32"
---

# getg32(3) - Linux man page

## Name

getr8, getg8, getb8, getr15, getg15, getb15, getr16, getg16, getb16, getr24, getg24, getb24, getr32, getg32, getb32 - Extract a color component from the specified pixel format. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int getr8(int c);**

**int getg8(int c);**

**int getb8(int c);**

**int getr15(int c);**

**int getg15(int c);**

**int getb15(int c);**

**int getr16(int c);**

**int getg16(int c);**

**int getb16(int c);**

**int getr24(int c);**

**int getg24(int c);**

**int getb24(int c);**

**int getr32(int c);**

**int getg32(int c);**

**int getb32(int c);**

## Description

Given a color in a display dependent format, these functions extract one of the red, green, or blue components (ranging 0-255). Example:

```
int r, g, b, color_value;

color_value = _getpixel15(screen, 100, 100);
r = getr15(color_value);
g = getg15(color_value);
b = getb15(color_value);
```

## See Also

***[geta32](https://linux.die.net/man/3/geta32)** (3)* , ***[getr](https://linux.die.net/man/3/getr)** (3)* , ***[getr_depth](https://linux.die.net/man/3/getr_depth)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Utah: Homeowners Are Mouse-Proofing Like Never Before](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ed69af5d1321d8b3f483c553413dd7f5&acid=23582&data=bAEWAcfuDCDtWge0INUeJ_u4MUlVPa5RhhiuFgCaTbgDZVR8R2RDYFDYONX9CJn_Ca8NVzWSqmRpnEIRKI-Ko1WeJW9_FCsGdRHDn7DVfmE58JZky9dmqRcMYTERQwsB6etXz69QlIwNEF53tCn5AIhsGPIF1JQ4X3-uWjvyf6BUeNLQgjDKQ9E6qLn3XrblPvwPzt3VIMxDZsayRpGLqt_yHAPk_zTm9hUtcGEzjpUzxZ6fzMj6VzpOnnnKR_9licGk4zJ-rh0w1z4AKavE5JPSMk59hpQgb4Wb-xB5pfP3y7d1NX3rh7XSkcym1g0Wo19qg_AO9ROjOgC2U8Pvu43Yw2mGQ_uDTuoppMjWgZCb3-yZ1k3h9Hi6xKgPkywdDj7R13yqO3CHrvAxWt8XrOJcMaDTqGyCijJPQDnLUEV7tr33gu8RrtEsi-9yjH0MLJIO5XAOz701RWKAgALW22slcGOCnNnhheD8ND64oSp9BNxqXEySyndJ5aWg80nqwl4Nc0vbeI6MoC_oHXR05LweJp2fMaJZOebAr0UIBP6BSpSJPWyQb4WZgTg2a4gWD8TVrQS4WwJ-r_6zx-ICXzA339qPkKEMyoUgd7U7HNU6UbqXj5Ix0CTq6cLm20KMh3gKKe1Vvpshsi5RSLnO8PLWCXIGK7BN6NKieqMpKMvHn6Totlno0aSEyC1jyeTVxsQVs3QsrR7OPC33pfCUz-fKdAYgOF_Zv-kBb0a5rmoMNePn0rENBx1BKF6ogO1B9X7szaiY6XrYAPIYdFWTd_blKKd4zOna5RK5SUtuzQf8n6Y4L9N6-JbpfSBvudM4rbHL3XAFdv8pDrbspFRnHM2QJ2JIlXBeQNOIEqFjfZW0ORDE_0JMGF5WeQwf43YLA5EnVlXRJVIUSDCMNFVdf-dUYp8z-rRZ7SpK90O-vtokT-FA8JVCHT6rjNN93THGHs-ccb8jdkVJIRXcEj3ujgO8gFBrHLkZy-4VrqIYh64wT99kTPRVY9JrUjp0SmaGYzlNkFyaAk8A_q6I8rl5eYz0oy2CDYXJDhHhdii6UzH8ecEBaibIItn_7zefvhoUCte7lIHirC00bScRgr3TjxAJ5_gT9E5I939pdicR-D-DI5tw-2dV2MKk6aQ_I-U9IvkaBl3XknJQiuqQ-u-EHB4AwMNNxtVfrQFr_CPJUZBeuDFOGgBxvOwbPMSPzrU31jh5-cKEAGWqgPNdY9zu_6FPv1WSwJvD1sBWfXsNBpWL5xv4BgVbHvxQ7mPmdSZdkXYb-Bj1Qop1piMnAqlbCLYAcbJkHQBUTxiZchj-InqMIDKIfQKW6Na3w6G5hUmHLroxlSgKqR3Qik5Aui7-TmbV-GOP68jO6KOmbm_5uEF7jMM8U9vz5QioRqMrfqJABtLkVT8AguyBW3Rf-jT67QUvAM4pYNsv-VYNlxelBcNXhp4Z6BSA-eyTqdXIxyd73pBzxKj77VtrgCncBnKj1oaRFWWAvF3l3QjXYYltf5XjGlbniwNMY_OoDlawv8MKZOPCbk6JN-HeILw2sV45EIfG2tHFEk9Yq0_PgawuMsHti0FyXBdJAxhCtcXM-PWPrFd-otEyBWRTWH5PYL95OAIR4U9TSFVm1L9yxmRwYWbLJeEmUinEoOqDWyiVVVhZc7B_fCLU7EWyN-V8kBVgCqaM43BvJZEPJFe5Ptu2MwkxFUEZlWLdSxQJxooi7Ri1FNSlQqjWFr_QhjLc94zhEE_n_etegVjL-lhEtwuM3Y8NJM5I2Yo0463GGPlhe63KjaPqNIXE_SG_u8QMBQf_CTYo_haobWOKAIJQ_L_d5G2Y1I9mTIQtt2lCNpC7wfItz4-CMuRNIFBGeqqq6K2pCB4COFuFfTjS8HeBn1tEH-6goqnBShjphNpKcdlkES83BK8X-bhleI9snWYqSzrs89E1Vrely7YBlYFpDFvd5jslrgB1H9Je-5ajdmEYbD1oTEdQjclXA65Aoqs7Si4Ixtq3X-DJYYUWDIZXK8QL2Cw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.026825&tid=102&gprice=fttAG8frYKyeESiuY4b67Kq87qX_6Eb_UQo5YTyPxKE&campaignid=5091587&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC6sew4HsCar70O4KFkPIP-sTg4QaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSCAk_QqiL6IhY1Hfh5qkPZimmu9iAyc_rOEUFUid8f_6P1mNx8jy0pok81pNe6xH1kNyLc8Er590DJf61kvNPZ6C-zaH-GZVwMdE86uR0LwI-U9dj0sQO610viUKqO25ALf05puUVdiiKQ2sBtxJdrp96jOFb96tIQ7_n7GH5y2pxa2ZErg2jFaV1sFeQZNz4b-7DK6QIGLQnmmhLE6eX8BKupH8LsnLgMW-Jbgp25IZPa-j8xsIIAURum548L5ciF5JYCGQ-ECG4ltm9okqyieRJn9-KofpTuDrqFSEDy9riPWnlvTv5DO3dgk7Bhe_j0qbxvMd_1Xtuzh23bqJZUrpEdGoAGm6maz_Kmq5nsAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WKa_9rXGspQD-gsCCAGADAGqDQJVU-oNEwie7va1xrKUAxWCAkQIHXoiOGyIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCUe28_0EUNRAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_3BckD9z0T1clof5SxzaD6WyL-7Fw%26client%3Dca-pub-5823754184406795%26adurl%3D "Utah: Homeowners Are Mouse-Proofing Like Never Before")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ed69af5d1321d8b3f483c553413dd7f5&acid=23582&data=Dl6RoswY7smuaaW8iis2eveVeG4ics1TXAu7A21BTO6T55yA-pIpV8HMKGm-qn9Yj1Xw1Ng8e7ZgtaUYiNI8awnmvXeKLylPfIF7XZyHdil2r-mY_yVmim6QEeQ47Xtq99NFA-eibKLty15Z4Gug2MSeKaSo5A3kDtym7NJ7RexNHD9JtJmDPyWV1ols-9gQ3R5lUb0YnLdfr6C-spyiK2bvWKdM0Q9sYDzx7RCE7n7FxRrq0m20q8yST3EGIoCH0lC9P6flXb3deq-P3MY2adybF-f8fFiFIwVGOrUzysg7eqJ_vVba3L-vU-_1t_v7nGaki2JA7YVFhTj52Zjy5soyn4llwv6PNtRYzpKlrqLos3GtLto16EGjesFhHygLwc2QCM4pn3vw9lMwVGPgTkvsoRLyHRM4kHzRTVRCq5hUg6UHpib6V6eQHBSxBfADSsXzYLMelenZds3zkEOjfg-7jVs0oPnAnNPeqyRsWrguk8-iaqAkyEnpAH9fuY8RIASfu_eDpcUPNqdNagcMxCQU-gOsWMcuIGgUfuku_2kcGqHCO6i_1i5bMgh0TNKfSDNwqn7mWXPr7EBhd55Rsfg-dcmLNV-ZINU_c86nQ2CJzTo6OAFbbIAaVKmyH6HC6P7eCdIqrZgjUqg21OBfDZDRSKNhzGLSD3mIqPLRhPoCpAYlOhagd5YEuIg5VqCIgrrtA49nIOnrlmabwBSEC7ayblrQgO-WbKb8ohZjtMf0qNvrhuR3mIqPfwED7QcySLs5EslDpGYTxE0osmySdqjPpuRKksi_O2oNcN7v3gthcYf7G0iV-1CJUFD_gbMporo5BV2S5cP9Zxrcy9VjfSTDsIzRm4Jxr6P0-2v-MQwnQrewebYdMYcNHd63TyyB7BeQ5M7NiDVjl-vcLARtgB25-l8A8NeFS6VyKO_uaxOFDioA_AaKv9NiRgPfj0nWj_uiWWwrU9sFqRPk47mvlvzOvFpav2trkOHllgt2qUvM6TYgLF9hnPHfGrVpYQzwufqLgC9yGbEUMzwPn0zhpFHNA0rgxmdSkJb5HahyYCTpjgf4LGDolOMUYPzn2oFPGKDhaL5yCgqFcaknuFZrEvr12cq8q1-VNn2bjDqpVr0jtxadldoi2cIseNXP3gQocYsdEXGLy0E73qYx_6bLTl5Wx-IDsEVf41kz4wJpn0s2Pu4dphr9XMAXhA_gfkC7j6tw7-kgid2e4B_9dVLyQFGJWM79d0P3D_cd5jEGFEV3t4dAXD03uaRc4m_bU4UQzDsmVR-r4qyV8vQmbsymRrABjnFN5h0yZwAx9IIHzQ5YBvg1iFZVyLE-TzztXC3vWcTQqrPCSmTPiCpH-P7Ik9kNiZfUF5aeqW4zQsNFi6sGnyUHpCNwGCRX07rsJGBysWflApqwWrHY7uTNEtgiT1rG_Xa-qXRzoua1-itcVy2L3IhM5zm7FyMbUx9vgJleeswnTEIfo_JaVIizpngAiDWfyn1rUU5dPSOXxlS5xA3jKr62_LQ-6CtT9POiGHHd&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.026825&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ1kAcnq3CCdtpHof2ybXhyVwjxu2rYfgWduRlDjjhydrZyr4iwKoGZ_Q3tuk8_mSfRUXjCkG3aBlhVxA-F9_hjON9OoQ)