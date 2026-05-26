---
title: "xload(1): system load average display for X - Linux man page"
source: "https://linux.die.net/man/1/xload"
---

# xload(1) - Linux man page

## Name

xload - system load average display for X

## Synopsis

**xload** [- *toolkitoption* ...] [-scale *integer* ] [-update *seconds* ] [-hl *color* ] [-highlight *color* ] [-remote *host* ]  
[-jumpscroll *pixels* ] [-label *string* ] [-nolabel] [-lights]

## Description

The *xload* program displays a periodically updating histogram of the system load average.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CZi4JwFkCaoihL_augeAPiJul0Qrn-9uEhwG25MOEwhUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2QFP0MTOgRx0JF5U6TFF9_z5fi6DQd3uyP10Zo0myXpxj0i5XdGTYt1VwmrQZeSW9-CsYR_kftaBZnm8FrpiH-LEuSlO14o9qSeQJG4HerfJVoxNOXBwB6bFE-8zIFjY1GOdAsE1s5E3eBv4fUupg672kMFqpBwN8xEI5JQoxZXguFQhzVC_s_UNvqjwcL90IAvwYvkyws-Y151vPZF00eZda_lKsjLmf8tDMNxqqG8CzvfUf_dcvg0x6yUQ7ds4EOwtmdB4lCJwQXAC_C4uBHkNJsC0snJtzSOiwAST5pe00QWIBd6Tz5FXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYt-SW8KWylAOxCVapuMwZBruYgAoBmAsByAsBogwPKgoKCI7fsQKV4rECkAEBqg0CSlDIDQHqDRMImoSX8KWylAMVdlcABh2ITSmq8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAJg2BUESCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIiIGX8KWylAMVdlcABh2ITSmqEAEYASAAEgL-M_D_BwE&num=1&cid=CAQS0gEABaugfbsw5GBaT6vxlGkYPkYY64c5HQrj_Ht97jtcLVfRl3RCWur96WDMv784nuZDbsouprYr6MptzMp6ksXdjU3keHz3XzF0wPWhTzPe__PXBHZGBgMenbcdQ5RN_WKscDKjBOoc9Afg_IIsJU4YqgeN3m2Y2Aw-JuhdLm8YccOYeEIM_QbCOPFxbTMa5t3TxjaN_KJxHwqctTvwTaUIN6W9Co2gPw5bcJ3fXKQ1GpNDJIWOOg2DltQTP2IIhpqT6VaEIoLJ0Sv3Y6X-_J57z-8YAQ&sig=AOD64_1jCkVnKn_gaIpWjlh2qjxzZEEKhg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193651405587%26utm_campaign%3D23390833118%26utm_content%3D805131076696%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23390833118%26gclid%3DEAIaIQobChMIiIGX8KWylAMVdlcABh2ITSmqEAEYASAAEgL-M_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXUeUO2XtmR1o5rtbVAuKtdR8n3CoUUI--WcCtsA3dzXxPrV3qjriVFVNIg9umnUijfNxPuL01npgjzg7Bi7VrnUSKm1It-icIE3v9f1MTR4ZrGrgdzTbpMYyoO7CPsORO1PGejjrmta_vUssc4Hddk_HIl8n94VztejqsX2kqQA6829mH0N9CeWfbMxZmFeLt6I84a7f9CSjulusgDuztVLLr8DcxqHAGyXfe754_LjOnPmANLg4g3r5kwJcQO5NHeE3v2Mvo34o_W9lj8A9ZIUBUVr14t4vf-CYJ9AyV-FPUK0VaG38TU5WoqyFj3vnGi7CulLtBn-DJTaUWHy3tiaXyi_CLN_mcXfF63_7RhoCaaRrErryteA7TcTTOmCxX6hSCTCgLJ1gZ8BHocKohJZg2mp5Vnhqx59bs4vzTUYruhy_bs40hVF3JDZm2derSLCEGaAxWRDVS0__5xq_z81IAcqGzPmrQ5gVC59HlPHT3C7crCWUsxkGMleJqzPGfDwKD8Qo6Gi4jB6UIbmI8UHVfwHp8PAgk9XhN2332rzQgC7w5UPEvwG6OZhSkh2j4CTcUAVjSHbCARSHqK1yRnwBgqOKd_mEhXzZd4Grp_8xN1IE-WipDxdMMzuUXKVSQRdgHDSStXMUtEQi92Rqs7S1ox_MN63dFCM743WGk2-lLDevkToyrY62-mwmLjyxoR_PlHe3045BnlF6OBrVUDpbcLBn7aaLWZiJLdeTIagxAAUgXOysNzcQ395a1c9uEniVPPe9vFxoGbOm8gwfHZPauy_fPbsdylCmxC_Rti53gOxymjwLhnwlWSNF4DhYtnqPYVFJi3ZCBj5ZsqRjLdVNsAxUi1mZOQxr6JVeqpC2JTmRnQ5iJyZT8txXOnAdkPwbaDbcVjOXqzbjI9HSEcxzjHitLECRF4bf58D3gwRVOQiHE83Aepxjmyw8UKfp_mnVh0ErRHavqnD3anCRgYw5siFQ3s8FQfyYmkHuBqEsRMwacR8nnqQAWhsyQN8mA_zueFHG_pLJKkqUUMLGQzn4nkvoapzLUKNnbW9XG-tjatcVJ7tf0ZMapn9Wzi50yLlxF5SCg1KgzIJeOFPDanYIQjMMyk5G_ex5AlD8TfcVeRd8E-j9nN3_VE9J20TnztMLWPF-gNov4p0ykXdZiwiKuxkt3G0zmV_wxTrwcjy4cc5eH5Q6pDkcofxo2yzDoQ8AO_s26WYx43UJfawqWQnbGyOPc6VW90PLO2XIwMILwTl9zC3mqr2Efh1blvcuKZUpqCjD-XQSEo-Oi9_0TyjIvE-36k_SBnanDqa8EiJ9BePR84oXhGO2vmDii3GRsmuCS95tzaKwT9W3L1po8UVBOfWm847fV4P9gb5RTJBfpIpG-mPb-rhMb-WIWDGXaDwoX9IDeDQDHiQT8FrM-BQNUgxiBGnlZFHy6FSKXhQwAGroe68oQW8Ox6Uwz4X1a9lvWqsju7WWJSaE3qC9zMECiOhrsogKTqdymA3lpnop14MZvxb31v1DfKxYZti6gpYt1ns_4Y6jkW7D1ghWzLJvKfu6TXhSNYXmP4BxqkL9O0VwpSrC8dHaLzXqlZgNxOv2uwpSzbP04LADaWWKDXoIeWAXOqJWlcOiSDEoZc8KthPm10kUk7lc0SsGMwVytsAjssYiWSLB-9KU9RsJ0vRP3QIzCDfdhOvt53iGUBQpdvuVeS9Ubnd-owiQ1thdzNBaOzEzLqaMk7l652hA20Q_mXmtmSNA9_YuI49dePRYpXyLnpBtsd0sDHRxgGK8-wYolcR8xCXk-hnnYC6OMsMPF-OkTZBPK0syIq6RPc8hrci1obWApH40UdCINSJm6-B5PIH-eH6ETo3-ruGgbvZPo_smdQ25vukrcJEkrY5tcZProyQgExWQuRIKyUsNywU9YAcFinHelL96f_7ju0FxmNjtckg4NbgKRlkK8osGkJOOzVJLaCxom_AsmobthExHdta9QxkktdgQBj-D4q6qTxNkk0w_jONAvOFHBUalyFD8pjxyb12sotnW9isS9D8Ixv3JcM6_hHa6USYmwIWwIJHS7JPZJ7Xb50rx2fZbbYIXMqg3o0SWBb-YB_kj4PXrJKtW2ASGbSCdnkPCOXX1NR1vKxvNCg8PV3GVTe-eH8OBooG-84647Uvkbuz0XfjlydrVXXjLmCVAZvB0DMZ6rKxdfBGC-AJFWX94QJvpuqiHpCTCHgw46l9zSd7GrdnPXy_e6rMF23ZC22IhHfZKBj7nTCR7A1kAa1AyQwdWbc2-UPX7gWMqBfuQTZRalfyWGw8jYUfIXoxL8NGV0Z-VjIvHYnXMo0IfrdUkLktohnS7Vk7TIQwM5Th6WYfAXnWeeJTponNkGc3bsXK7xXJQ&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR7ZgaPTIMFtViW48WxcxdVO671sEcva7mpJwOXYVrfwEIAlpOuiKoKYWWBlfXjUwE8kXRSd-SgbNq41SJafwY5XNJmyw)

*Xload* accepts all of the standard X Toolkit command line options (see ***[x](https://linux.die.net/man/7/x)** (7)* ). The order of the options is unimportant. *xload also accepts the following additional options:*

***-hl *color*** or -highlight color*
: This option specifies the color of the scale lines.

**-jumpscroll number of pixels**
: The number of pixels to shift the graph to the left when the graph reaches the right edge of the window. The default value is 1/2 the width of the current window. Smooth scrolling can be achieved by setting it to 1.

**-label *string***
: The string to put into the label above the load average.

**-nolabel**
: If this command line option is specified then no label will be displayed above the load graph.

**-lights**
: When specified, this option causes *xload* to display the current load average by using the keyboard leds; for a load average of *n* , xload lights the first *n* keyboard leds. This option turns off the usual screen display.

**-scale *integer***
: This option specifies the minimum number of tick marks in the histogram, where one division represents one load average point. If the load goes above this number, *xload* will create more divisions, but it will never use fewer than this number. The default is 1.

**-update *seconds***
: This option specifies the interval in seconds at which *xload* updates its display. The minimum amount of time allowed between updates is 1 second. The default is 10.

**-remote *host***
: This option tells *xload* to display the load of *host* instead of *localhost* . *Xload* gets the information from the *rwhod* database and consequently requires *rwhod* to be executing both on *localhost* and *host* .

## Resources

In addition to the resources available to each of the widgets used by *xload* there is one resource defined by the application itself.

**showLabel (class** Boolean)
: If False then no label will be displayed.

## Widgets

In order to specify resources, it is useful to know the hierarchy of the widgets which compose *xload* . In the notation below, indentation indicates hierarchical structure. The widget class name is given first, followed by the widget instance name.

```
XLoad  xload
    Paned  paned
        Label  label
        StripChart  load
```

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## Files

*/usr/share/X11/app-defaults/XLoad*
: specifies required resources

## See Also

***[x](https://linux.die.net/man/7/x)** (7)* , ***[xrdb](https://linux.die.net/man/1/xrdb)** (1)* , ***[mem](https://linux.die.net/man/4/mem)** (4)* , Athena StripChart Widget.

## Bugs

On older platforms, this program may require the ability to open and read the special system file */dev/kmem* . Sites that do not allow general access to this file may need to make *xload* belong to the same group as */dev/kmem* and turn on the *set group id* permission flag.

Reading the load average is inherently non-portable. Therefore, the routine used to read it (get_load.c) must be ported to each new operating system.

## Copyright

Copyright © X Consortium  
See ***[x](https://linux.die.net/man/7/x)** (7)* for a full statement of rights and permissions.

## Authors

K. Shane Hartman (MIT-LCS) and Stuart A. Malone (MIT-LCS);  
with features added by Jim Gettys (MIT-Athena), Bob Scheifler (MIT-LCS), Tony Della Fera (MIT-Athena), and Chris Peterson (MIT-LCS). DG/UX support by Takis Psarogiannakopoulos (XFree86 Project).

## Referenced By

**[xisdnload](https://linux.die.net/man/1/xisdnload)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C9oAhwFkCatHwL4OwgeAP6aa_COf724SHAf7VpNyAFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTZAU_QuliDjCh-V3gBnjD_ISsNw876kKJ84p2_c7-BsfvoWCcyw3L5quFQsS15lZK2syJaJ60m5ZpB10Wa__YCTXgjCl1r3sZwt1Zxdue4qLID5R-IAoXOaQsqcx1G1gnu1NeOfuv0pJ1Hz-CScJOS-JpQ9LKpZChNrzV1USuRY2Fb7qmiJ3HjppRjNm8kNj6kstQhmMv7Jo_3GotOqgzpz-q9Utq2snC3R4ctNU-XvFrZ_wQsbDpbWZgerGkZTPnRaa1FIMV3scNNe79n4XZviXmInajzqU-xlDrABJPml7TRBYgF3pPPkVegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliss5fwpbKUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwjD1JfwpbKUAxUDWAAGHWnTDwHwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAAcEv3QBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0dCX8KWylAMVA1gABh1p0w8BEAEYASAAEgL0MvD_BwE&num=1&cid=CAQS0gEABaugfemP4PXAJiYs_VyQhWvrqt_5kzo-pjni-qoe2AdK_kb1X2V-oKkZl6-DJkQcqbt0LLqCs8aYp1elLIbmcVTQGIh68K19hj_m-sOZ82Mnxb5iK2zFI-qJZNTeBtAuBbDhZjUFJULmg1o7Uva2G4uhA9yqtd3LmhMfuINLvb6fBPSZssx8sbIqW7AupMvxTUTmM8Z6jEmnFX0h23c_p5g_bqbinUYLv8Z-BZVj68PUyIUjKQJ1jlqyGlNRjZZqHMILOh3xv3Jl9b_JsGIC8TkYAQ&sig=AOD64_1zF9rdsl8rdnnfmZz-gkHtQDIjFw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193651405587%26utm_campaign%3D23390833118%26utm_content%3D789431127978%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23390833118%26gclid%3DEAIaIQobChMI0dCX8KWylAMVA1gABh1p0w8BEAEYASAAEgL0MvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV0jV5JDMZCsnjsLutI0gp4wPSWkpxjjhEAk3Coisnap0DjWwysXMD0aXE1VBXwwRqSMm0Ax_30F1hEQlrWSM4q2z7Vrr4fBJJoj2qyAo_GtKLF9r2D6ZP0uDJ7mDkcWBdFlN84u_euIO6C67y1IavVnPqCJhIX4dQJZLpvGhiv5HwFbqMi_FTwoNTEa4OoFp1aBohHvZQyaYBieiRD4szbtAFEBKTgRYEmwUhFvCHoanEf2xPYgNSrESDEHfNwowogk0d9izi9ZYuWSXpsqIbdOykBp2tzQOT52akk8Daay10j4QHMiXudX9g5eIUEccC9w2I9vGQZuArb2si-nCbEFYFPgF7eBqqaenBVrPub8lz9RI3lxHw5J7fxu3Y7tfsaImw-cBGZqcu7xUURL7qQHX4lz87-OUbOoytjHJjgWSIz0uDnkTblqC86O3cJHedKbF01E58WODyZBZMDVd62E7gZL3GXDeQlN5mpwRMKOe1r6zPSgOrlgMWgkLZCf1-MiTkkGVYL8gOvIFj7yCIWVncdkMfnz_RN7GFPaJiDim-7FGt5ITXiXqqBB8ofH9NyBKkZc-aAGJwiv5xSKSjpzbDK5lqsioOeaZQGt273wTNFPXIuWCApOAvgiFaByNRFQVQfHa1saVhmc1kId-Vo4o3Y4akcNi4uMFVBk49shQGgU2rMMPH1ZCTHVQehpVGxQhAIwc-noJabUMpnGLxcXHQefOrfTvJ_H8ko7fJHXgSgS0Vz4oc5RuRKqJ_Tm_ORN-yuoo4hD847tcqitsOobYKjw3OQYuJE-5JtmvvwtSdPlNeu9gdNAPIw_Hi8g6oXbGV5G3tyLngOiDyGBHGiXUOk75GsRNhOmS8W-P3qHlUyJ-tAWcavnpY_-8HeqHLKEkVzuc4uhG55PBjGSNu9wHAF9hLlzyi0DyBELcR5f7wIZ_JJ13jvhoNx1IJrrGOS6jvZH745ZQX41jqwk7gjRv3J69LHAxvwOc9IB1H_YQRQ8R2OzW54-Ep4SAG32fJBIa2dZytifoNYb5izXsi9ePH_qaC7BkGJ6CVbBcvTh7KlwbH84qDTKan_I-rZYXHhHb4sBnaoAWedrekDy8ih9qwGFzD1BN97YEuR_nbCCdzjy9w-9vkV3CLUDLXbkEPjw0D1t4FF8oWKrIvzerQmiHMJpGFMd9FY81vqNLKd64Rrkq4EJcfVtLPwjjtM00u2AZjbYTrx6unIMr9MV93l9EzX4RpXAr7PyeWu90mn0uqo8aL3CLagaHHxgy2GgWr7BMfqVLNiHDgq8Rltgpu9BGuBW6LN35EeHEluQqh93q1ppAwyXMrJLcLi_2tCA-TtxHTAM5gT3c1EJxxNi6h7XEcNLObS9c27S02bOxB-61E_xeTOxwc0RI4N6dMCkqYLmY-kb_IRXFzJqNMeZl5RnTMd4NPnRI8LddiEeLfGxY8gIS2gIT_gC90ubHWvqIfftICfWICC75V1D6NN_027gGrIXtdiA0MX4tJW8knb08XVWn3b8B88TxIFxOBSO4MvSjU2qZ7NNS4bgt8qm82ggoUmVzoTSCZJR98PyAtHExHvM5g87Sfu6F1fbBjqD0W37fYFfY6nor-k6w2y5sH2fystpdIa3nHNTkpPmioA28lhQlk1SmuUR_nbwMHiIT2sGyGMYRpTs1CfrF3_IWPLEDPVSOeTP6cCwUeIaLswCfx8I51tqt4cwrznLzmkYgoYPiERC1XBb6EgAido9NEPyTNeC-Z7lf3diNfPzaF60OToX5ZmDA_roiRrBamYLs3Folcc-3231ItWGe1CeIfpZzhSne5aiBkZqMPemh4YRkR_NrFjfTXKXP-AqiiPJ0XEhYPC_167_S76f-42xXXYCHP-8UTmet5PCu2_lqIihi0_zDb89VhF1lHckqlHfGEXU--3YuAVAQIFYnGXFmjt9L0b0uHYColkfwfFClKD1O9CNs1XBZtrMEVmu9nPmk723eLn-NgKItm422jRB7v218t0Z0PzVHZjV7HqxfcJ1V1dqUgnv9IIemPWz4c9Pm4DHKN7YYaR0ZHlw0CaDB18rGIktDx-o9A4crZCLsU_39ASoS8FZlN1PlVJWr7lnmpAUXwM2wa4VOAp2Fl55E9cMj0SdAKWZMKJuUkvzJH5bchJ_S7RN96CpcvE1pSw5vmtxv1BqEM_X6eOQKmgon1N4vd-TvwcGcx7S_Ft_LGRQ3TDmGS-7qa8GdWw6Pfstwqj_fuHP1-GkAc5k4kZ7K9atHPbfZYsV_0f_X6Wu3dKVkKn-lxEY5_dUjYvSMOelScpufZQ4HNq7Zvg4YKPrdCMgd4wUNXxM7nnKV9zW_9uZFf9zVUmIoqAHPQO_oMF7EX06u7d8v9kdolHrApehcRu&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRdOiPoKrCYB-_gh1NEhvzyku9ofvr6LNdZOlEIADHOXl0cw3v-PbM6e3OWHF3sc1cxDKlPntI9v8uVq1E_0Qtl1E9Wdg)