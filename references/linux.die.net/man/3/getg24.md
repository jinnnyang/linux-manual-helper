---
title: getg24(3) - Linux man page
source: "https://linux.die.net/man/3/getg24"
---

# getg24(3) - Linux man page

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

***[geta32](https://linux.die.net/man/3/geta32)** (3)* , ***[getr](https://linux.die.net/man/3/getr)** (3)* , ***[getr_depth](https://linux.die.net/man/3/getr_depth)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b11b227001e951bd45e9a90f4bcfa2ec&acid=35131&data=l17_lgFuT7oE3IYTlbvwUh9Dr8N2ZOcvh29tQduZVJ0-v6pUhAWWfp6AceUhWqwtnojbUUYfYIchj6Yag6r5ri6gRGEWXn578bHuu4otvvD3_k5oy5t63bvbE6-AJ49zAgKb7ALFdG8DX7WprQP-LDHEz8BvpDwYEAdOLWHy-jC2V83_bgzdic0xf6SqwW-bTxN-G9d2u0se9vG7Eg2i_krjWXdQV8bDWD2a9-meW8Z2h23GCMzKDzzal_-X0JlgBk-HGZ789BAHgM5upy97ttjXf0JQs7HkGxP3t95FVG-Cfwn2H4BoXl2WRFfHWwcQBS9oEPSm12x-9C175BDi3GC4qtbwvKHlafn0eKeFoLCO_EYklnlypHYaZLmH4luLwuPwzuJ1pjsZoov1B6HlVNFPiUOUrVGSPiXSL8ccc3ECjfQEdttippQ6gYZ2UM5-QmEnxJxpeZKFyG352ZR33zx9pY6YeT6EV0b4I1yK1glfZyZRKqSmeZ5pwI3Olj1hkDczprjNQLFJmmCo0MKq2SUZGbL5oc02qY_l4FO1YEkVEUH_JRI9bMX-v-aW0F0PbrEYSueW6_jG0dWeo2yhhRcQ0HoeTY6aybzwYjda-If5zX7zSwDB1mLBET7Oerfl6p7oWP4B9NFWkE8fjUc9iNk0QAVqX-8JxgP2a55yLwbc1BegDWJt3rFwpWzyySaehtXap-VWdE7SNOkX9VYJA8UBkHySQPSEo9bpFGE8d8r1FVow22-3C1s-gttHHxvUErl0X96d4lurCiov4uvQjX7VO_421B85IR83dqbcsBXaJuNyutkI5v_4zDiTi8ByoM_ss3vavE3wKzIUeTqOvki3WHcWxRcjpJS5yddFNja732E2pEX0XamrIzyPq_IaRV6fmw-2kcdpRk6oTphwrsDCYKhEvLrD4vOu8mklOoZ5pmQHZe2_T2fQbTpsywLKk9ePgOsZ9kPVR5NMJo_0o1D0cppNGvVCH78vrfd7IWpnjN25F6dKhsV3LJWOcmDOUkAJgVyIq3MAoTWzdTmnzw6aEB77sW5FqRMtC-HB-xju1j7SsohedNyeQpYtvGhmSPVTT6vGd2__Bcqn-r7eG0Pqa1gkM2OmzQZ7Fz3VQhBddJQo0WUWop2cW7uRcEsu91fT2S4Vec8AJmOHri8Va_qbbt1JTG_SucP1JQC3L3CD79FeR_EDbu7q7szxuiZRLixLcGnmYeMLV7OlAec-GwQRidcVrCQDaOj0gCv-TyGqWXJsQF13hHUjgcQH6hNL2kRCxrYVbMD7fYtwtac9ygDJCMqTkXuiSopznbh63feHuxOd8vgazsiKCgAEXyIKUPAzg9X_cM6JbaqHMHaOodG-wicXB-ZCeiQDqJPYzZ8guF6CV-25d0dBky9hj9UxrCr7CpeL8HwAL09nV0aHKvqD11ZZzCOYlEiBjPMM3XhH3vZiLRDLhjaEYfnYhrKGZ3GB5YGGiwstrRgA823WOqAf_2jLBudSiI_urfB6lUa1isVmAXCNhi_0SOAtL4fFo_QX8SDRJUe_R0ABTSMG6_zQiC0ZMxa10nziUZXmzvsYOT-KP8RRqhX5uO4ma8LKNeKjgCO9vLHDv38oGIKPHiLaHUlGoi1WXTnzBODSEvWnO6OTcX5wHwKBuqINm9gXUL0EwojHdundp0zCsJLd3BZ4BmflZU34aTxw4nBaYayAIyM-1mmed3Ii8eldQlqhn9fW3fLpdVFrMzp0xqNn55QGHvMk6LdvXICZpjBGJifLTHY52SPQA9q3B9LKPHydWndj9KO6IYXeG0Rz2PHLi-l9P6dzwWfuilZr9VVjlhUTCXfn63N4hjaYqw8Kvty_r5oUDf7ztFl4rUV67N-Y8SZTJ9Crs0rppwj5QQPqrkpN48a6dFEdabw4HX6E5lOYR4JiCciJbf8tWSe1vij9NGcpdCNngq4vIW5N9sU0uZnA8R0kIjBAjMWgXb7NOQ5fYWOtox-JVbFHv1V6ddxkKV3qJMNyBUsoTnW41tSjit49uKrZ7AIBnsWCDtOFBKl91YKhVwBRTkvDBj2Z-Qt6v5v3Rj1l3tK77AVlK5m3sLWcgkoEC33q4wMFMnG-YP3CVoKBRBRkK9kDV0gEfuXD31Ob2Xlgm5P6pKyqNZJ2XNXQcUtIjzfvsTDz5gnGMJsQoxBTGmT40af9_IhYK7yoITazeBdkX2xyihCbyANjciFjxzjZ_k1KyMlHCapA8PQtGAhrJSHO81CoNSCp4fTWrA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032405&tid=102&gprice=JpN6HJpgvsTcNr9oIBnAEOHV3RNKhfhPi1RR2_Gs7A0&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCxQw-3XsCapuvMMqyodAP0Mvw8QKltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSCAk_QDRpb0aSEIspn0SXg3sGt5N7CHIbtCN5jYC2lHS-laAvj9oLvuKeCgoBeQGwqPHH8rKMZSoyxKgUIU9Ij_d-S4Q1Acuz6NqL_S74EIlGlIfagXj_ttctQJvEk19m3QgHU3ZkYcqQE_cwa-jzGhfshU1C6PSrruSxMlpP5doGJUtlzUYyCGd1QLCPtTpSyHKEk2x0Q2jurXobfidg-qnSLWZ9YOOeFQg6cZG-w160J6j6xRLutLGx0NyV6MCxDWGMRjtwynVQbsDCobKk5GNCjSHa_dNmYIU0aTmn7Xc2sh8lJ8piRS8Yy2OvyMZCGgwHJeRNJL29QtVvzMCv_CbaoJIAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WJ7rs7TGspQD-gsCCAGADAGqDQJVU-oNEwiBl7S0xrKUAxVKWQgEHdAlPC6IDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCRwv3SQGANlAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_24kSJVxe-FBHnS9X6YGtSCZAAGew%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b11b227001e951bd45e9a90f4bcfa2ec&acid=35131&data=twC6Xc4o9eTEjVSpAe_9HSaisYQHZO-mXlzfvHac0mWZOTrhU3xqCGwDcGwCPOV7e0JR80SlNxpENmlIRhyWkOAIbC-hL3UKpII3giegEYJaurMHwh0r08A248PSXJ515vfxxopI8gKEtAtdVxQkz2GqGmC_X8_2YwU8RA_BPVTnGzeILIcwAoQ2baRatUVVqbD05I9cUs0h6SpARC_c2rv2ovqXlIRE4xSHyiJwtem1yXKCO5wRA9Mkb-3Oc-WExGjzhNphMw1zf92RgBvsgUpHVcFjTdLbJ8rfzl_jWO-8aSQQjBqpmBO0SfEH_KpYkN9zaedOhgBcqhBzrQRmtpcj-Vm3YPQ4bCTkYpNsRtJB7gjcTi9_vCEzqYa8kjk8rKVtF5hdJ0_YRQTdCS4hWOBncO9IeoxXrhp6aeAjLIICS3iUOU8_jnzjTuB4-3PlJQ0_U6jPcKqXqCF2BqI3MbZxN2RvHKEWuRhDG5Wx-GJ7Kw4SmA0EqCGV1JPblkhJ_B9QLlg27fiJtU7tvaIJy-lS1vah19SbWnlb6nXCeSnvQcq2Vlta7--SW8K9zWYZiIZkYxU-yiGlhzGyQ-meRuWHFycoSmGNIaiLDIZ6IRBQN7lxtjY3dSLytYRlXQMU3nPNXxPmh2ZwvyiYvvseSbE1tvOz6JXsnbul4-znQeTqACCsP0_k6Gr7Vt_KMAw9_yaZIxgaxFSEUerMwLVKVILFCzWhUdFMfD2AF_UxlB-YiTusMkjOoIq3QmOOxHwvyHrkqxUggjUpJzfaTVAvRez1FZPIUTxeeweBSywaRRLTCmtsz9wrmjf-LWhWREF3g8BVuHdu9kWQ5dnuHKzYmaczjUmH3GEWvdNtb7vcOShc0eqWPL61QsgjPJ1XZtASeY2dDFue1i4rM7NoFInXPRSYus1ohr1cNSpLB3DnlSZi4Cf1J6EvM8hiNIykWCh48euQiNweSXMrzhecyyl4Cn4i6iHauy09dmfUgC8IaOcXM-D6W-ygkfPAQfNoMifImw69aQLVLgIcFC5Q1Du6IONe-75EX5HnO7cwEOlWFT7By7JTJeUELp8VV2gogrDNsEWzrhJsL3AgM1T4NqUBVNne0xPYDiJB5p-0LKv1hbWz3DyacASDhe3acicbm8TxPr8C_oQ8Rfebg5hXSs92TSFO1qxajFyT_E-GbqTOM6IsgdcvQ1fRXN_2hejrI1nxRpG-s6Z-pl-EGiEcGqY2n5llv55qNZid9mVuTKaXjBzgEFwTxiLdtGfaKx-eRDeE6cV5nNzOjcsh0jdQs_T7sPRBJKv8rW5dvSPQ4pxVpP3HKDd-TzPGiDwbexAq8F3UdlUwDBb5YuZ2VV5L1NacfOhOev3ml0u4EeFk8PWy7z_5EbbtWnuiRf47IL2sfD_yZcmkiSq5MTQVmpHNIG05zH_IP-A1uQTist6Uk_g61ODjXU65HLTIWw42r67RO69rfYJ3iuUytWBYXLSk9IuMJmyLVVlMWBcTrJM90_RXF5Z8-KsBYB9U-heqRAbue8LGmCQ6LtX3bxQQQC8kTskxO15zzzIPDjMhL2uaWsb9OGzutRnEi4de-lttfMt6FMl0N8cl2LX3n3YLAo_U3oqKyxgdXG4wcYLvIP0X7hHcAlfL4lkos9AZXjgufxVPCggSHTspSFFJEX3spzg3K6qb7wq6hp6ao39Q0q4rtd7pWhepMxpQFTbyrajg6ttTkgJpQ5_oq1G6yMdEuQAUfs9Ghg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032405&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQYkrOr9G0WOkyIx9fRw59diWRrqokAcp0Tffxs0VcHzG-sBjDDfqrctxgdjNb8B-7d79Vad5-iUQdEhghHtjY_ki0S7g)