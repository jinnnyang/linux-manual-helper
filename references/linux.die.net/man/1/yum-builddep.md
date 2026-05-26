---
title: yum-builddep(1) - Linux man page
source: "https://linux.die.net/man/1/yum-builddep"
---

# yum-builddep(1) - Linux man page

## Name

yum-builddep

## Synopsis

**yum-builddep** package

## Description

**yum-builddep** is a program which installs the RPMs needed to build the specified package. The source RPM for the specified package must be available in a Yum repository (which will be automatically enabled, if it is disabled) or it can be a local source RPM file.

## Examples

Download and install all the RPMs needed to build the kernel RPM:
: **yum-builddep kernel**

## Files

As yum-builddep uses YUM libraries for retrieving all the information, it relies on YUM configuration for its default values like which repositories to use. Consult YUM documentation for details:

```
/etc/yum.conf
/etc/yum/repos.d/
/var/cache/yum/
```

## See Also

```
yum.conf (5)http://yum.baseurl.org/
```

## Authors

```
See the Authors file included with this program.
```

## Bugs

There are of course no bugs, but should you find any, you should first consult the FAQ section on [http://yum.baseurl.org/wiki/Faq](http://yum.baseurl.org/wiki/Faq) and if unsuccessful in finding a resolution contact the mailing list: [yum-devel@lists.baseurl.org](mailto:yum-devel@lists.baseurl.org). To file a bug use [http://bugzilla.redhat.com](http://bugzilla.redhat.com/) for Fedora/RHEL/Centos related bugs and [http://yum.baseurl.org/report](http://yum.baseurl.org/report) for all other bugs.

## Referenced By

**[yum-utils](https://linux.die.net/man/1/yum-utils)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CY3m1iGECaqrdFZjs5t0PkKPlsATq-9uEhwHhx4j1qRWl1Y-XjQ4QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTcAU_QWMdyYNR8FgPMB2YuPkgTmaSSU53RmqJ0stFpoUJX-daTRLYco9XBpzmXtQ8kDP2Kr2CmDQmCLv_Zb810Nwl_gy69_ptdPkdvp9a-6gm2FG76bKhX5oCp73keMZLbptD_9zq8qcLumfbxm5jDxwPirzE6RbxpHk2Z5ckhTapNAOnwNh0M1px2VLH8_eVTZDpnd4DNGiFudGOokU2mtErHc3PWwi0z_Le2ULRpV7ngrxGwcnLZzrraJNo6f7FuegOCC_D_clK6E2lVC2BzLbZLMoimLZC_dnoqPJfABKPWnNnIBYgFmoPdk1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljArOqlrbKUA7EJVqm4zBkGu5iACgGYCwHICwGiDAsqBgoEluKxApABAaoNAkpQyA0B6g0TCLzF66WtspQDFRi2uQUdkFEZRvANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjkyNDY0NDU2NDRQBroXAjgBqhgXCQEAAABgo-9AEgo5MjQ2NDQ1NjQ0GAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIqsHrpa2ylAMVGLa5BR2QURlGEAEYASAAEgLoH_D_BwE&num=1&cid=CAQS0gEABaugfWnd7XCAIZxZKyQ_bwsjfeB5Xdv-iD-BAXf-t938WHwNj76C_IOG9NHcshz8FTE-FRmBzMPw_20byqJReJyjPaJTWnOeyoziga1lf33PXoM2w5Wbhu6Tv8tGkuEf_kwgwOKHKq1xl5WCOKhOtp1vyXe0Abj8PIc9YpYs1qOvzAy_7UOeC3rtqhtrWCQxaeIxz1tDE_5eFLLFsTSO0tyoT4KuLwDrQDgplpZwgOFajYPTz8fjh8B_SUVsC-Y0xwAQVFv0Wz5farmIKfjwf7gYAQ&sig=AOD64_0iHHP6JTENc2DlJT1kFXxsF4fk1Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMIqsHrpa2ylAMVGLa5BR2QURlGEAEYASAAEgLoH_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWVUW3AabFvNKWhM2Qi54RsqaaaVRd6XPQlP875yjgBHUgHFWHJISXkf_yJrs8DWtt2XbfamGTC_tBGVrgi9m8LZnJTKdnxKIq3k26z57BPIOs9XueosdB86Ok4-ylUoEIIoDpInXBoeEG8Znfy1t7QXgAw0AKOfHwpZruh52yglYJ0Tt7vbhGQ9TTHmPZJ_W3cyGSm4SjaUPOQmaGKguxMTzVzC6ZexIuQtWMtNZS5sqgV1gnvbfDeU76CNBR_pAApQN4KycG0Ez9CfxMsnlzrU799G4Px-0EmpggO8AyJUv4dwjOmDeqJLvcwcoAvpaH9Y1wGGjek64guJVt-TrgRqNP8Y79aVzqViyzj3n_lU0-Fheq_KaphWbE8z4bFhky3NK9BtAWMcNbKJZzbpM60fmBHBDwQSXmm8DOwStCZHWJ6EPPdYmenUBKfcZxGtDVLMZAfjYcYD4oDHgPenENe0LFBMN4_mfvPdneXTSqkNXnuTRmpIL-g5o1vh8VwR7rN9G8JNaAaBFt4IRtpmFghdpeDUS0n4f9jYSzlOXId4BQkfk57RBb95sUq0GNF-_8tepiJyR-8bhOESzcU_a-rrNoskPaWMkBc5JT-aZlbqCYyQDGLdftawZLIy9MubzDBKcWS8DTIR7wCkEThO4p0fmKafoYnaIDhgZqrUQ-xW4Wrg5NwoM2u0dUvHFkEr1GD0pTopX0oWuqm7L9DVkbqMG-dLVJMm1xNAi1gHBuOaGVMCLy2fTiRYCwxH4B4ZLrtgk1wdyMj_11LCO7dKh4KiR-2ulGMFFRWNZWfAnnyJZMvkj22lANouIWE_CE6aT3-PRSyniYhZIJy7jPzHbk8DHS067hYeR0uuGyZIUu14UvwxjyUhxPA6e6Lio5eVDqQO-pV5yT9eJa7CtEDi7UwngfsNC1UVZMPACSPEdVtYFPznO107cw-Yr_syctDD2iPFLv0gSq3XNpeN5fydhhUrhSe4D2ATx_vKvhAJJwtxCSvOnhzU2GiMiiVk4pl5si9nlJp0VvvqkZq1qiDLya7tKOWZzXIFBKYgYbyK2hzWpZv83yBMKXqdCYKYlwtOFxGqWbBWVIxdOJvM4roSNBNL0t8VltB43WeL2d6syQYP7vZ9IoNR9XwH7E-o_Gr_RQPrYG64bT80Dg6J0fdY5i8f2yeAHODggWmW12EBysD15qVrOIqPflLkmch5Y_4GKXUkaUyirUR6wJAfcg8D-GJINtcg1_MXbnGhfoZCqI4zZ3g9Yd-nctgSXX_vMBSAa8We72cEx8jHRCpKGYx-zx7gVCzzWQLRs0zHN710X2d2g3OKxQs1bUdz15xAEdbGv5_cPNKLUApwTfGi7o7yXqnAVNIZ5HLiI0_7eBaeZXukVV6oE1aYxKG44jO5cQkaaUcCkXQ4Px2e20Xltcwgp0iFyThshIpzPVS-dNwlaAuVT5DdBojhFMN2wpvJlzxrO9YSxQw264HUyXsCfK33VXbyHDASPZEqMixxyHloVhLie5cRUsNQ6BDfxma_SAcxUDaqektqObBDlzGAuXUeE5jd1ew8q3zNhcjwF2a7T4X_1EAYKi9gvgXRjdg0pB872ZbdwhchUpvwxx9fdHP0jCy_8I07epBar2BnMbxMjZJ2bPQpkNFTsVgQiMX9dHWcUf69B8yY2drzj7dMAJLbGDfuyYqCRLD6pL9BPow3c_axkxZEqj2h2ZOCf-jm06yDoNw4W3cy2QYUXo8NEjphc1i-O-dc925-i_iRVdrMzl6u-FEncjiZwAj1b_FQg-xkrBIquqTApekvqWKlh8TY4WQQ9NQl9b3KXCQFVzzHoUSOnCeUvrwuSlsX3R3Hwt408i5bBmGcKCZmbBrzrjEoSYLm8ICVRklPE8JAbqLLVkp2StptQwjpTopA_HlblebBzCeYBzDJPQ2kcoCWEqHZreH6p5WDwf8Zrnyo7iPeyp-wQ1KfuCYf6luP8Sq2QtKMgnjjwwy6OAzBQ7xcwdzOz8p11_Mw5wlpKaleCAiVII-ry7-35paFBUMZGXiDGSF_4AxNCftRWelAjU8RQeJkIcOPvk07ZwSpm5gYmk1W4kCOxImtsymZD28bOge9k5avAiwmvXaucdHkyPruYjspnVWizFi9Vjx8jSoNhaO7JlSHcY-kC2giyIu8ePKexhDhO6SNUE4RAzARf22lvZRX6b2SWbEo6w9A-vvdKPO-tnBILgziOCTp7i_TJTdfHnAp9AmOaspoJFqY8CGaFLcAL9ngEl00IPKuOt5D_90CQJ2v7vJMMBaCpNqIYAl8i_Qch8jTyCFQOsGi5gtEqZ3DJU_HLggH7YOiikAQMhVPoRmDNrRZWK7nFgdGybtmedSt-XWiDdM9DVZ4FGz60WPXFkaIDrPsPr3RMfw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQLptAPGbH0jgmsk8QLHMqXPx0LlaSCDoNlM-VbhsRnAgeOl4XDSXQVYW59vwKw6INRfBmfq7UwJC_a-qEi9WfYCfpzzQ)