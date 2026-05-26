---
title: "fcping(8): Fibre Channel Ping tool - Linux man page"
source: "https://linux.die.net/man/8/fcping"
---

# fcping(8) - Linux man page

## Name

fcping - Fibre Channel Ping (ELS ECHO) tool

## Synopsis

**fcping** [-fqx] [ -i *interval* ] [ -c *count* ] [ -s *size* ] -h *source target*

source = *interface* | *MAC* | *WWPN* | *FC-ID*

target = -P *WWPN* | -N *WWPN* | -F *FC-ID*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C3KwqV_gDaovCOsvy_tMPk4HtoQiflu6GhwHq7-3S7xT6qYT9-gIQASCHifUBYInrxYT0E6AB7LPywAHIAQKoAwHIA8kEqgTaAU_QH9aoBytxKYoOKipS5T3S1eNEVgA39n1p8COdBfVMPejDWysraVTFzbpkwjK_JS26WATpX4-uHcEVVPsXqoTKCQ4NdC9v5L6U-i8pShaEdC-8r1jI2HsUEwGvfXGq4NVWHYd-nxlU8d_csgpGrW-xHwj3Wurc1JPZ8Tno0drEV1H6gpReqojnM0W42iovXCHx-Yl7lgDscrrQH1Q57jmq9QhFD2dbtLhj7wAZNtZJvy0Ol_dPonTdCb0suyPxicF2B9Mif1AvftO49-LgaUvLAvbeKHjgFGqGwATvoZy4wQWIBdit5_9WoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtLasobG1lAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMI8s6wobG1lAMVS7l_BB2TQDuE8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJ_____3-Xz0ASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIy8mwobG1lAMVS7l_BB2TQDuEEAEYASAAEgK9A_D_BwE&num=1&cid=CAQSiwIABaugfWZlq2wuVlDoTgueeE1tVL5fA1M4czGZQobnClHsEB8VRWkF2o02Gta3IMEowEc4TwdmvknbryJB0e9rhK7aTYWwdWf0IkHfnc9uoMQnRsdoZ4D3-smUCMr3pnvxvDMcRe63K9x6cXB17FJse0jF6ICX9Uqa4fAYNUb0MZFHYzUoeps5mUwY7LXgDKvf9vQED_85bvuFTN7vSNFi7K66ILBe2HOPpDtaL2DzIHp1I1r60XmWdhfN-R12Z64zt8Oeqa3JnCAEM0Fi7gx_yhqvBDhbGiG1ZpDAobML4YFMf7m9kI-mn6E73YKQqfvycLFoIONNHLWdiacuLaGfrGPbHYsBTt1wR0YYAQ&sig=AOD64_25ZXjn0gIPeZHLu8Rwo9NQM7EMcQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D189364900079%26utm_campaign%3D23353480920%26utm_content%3D799220720791%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMIy8mwobG1lAMVS7l_BB2TQDuEEAEYASAAEgK9A_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVtCT1KVj3ss7uWRU-tjm13-taLTy7LVl6T6N63TDyBd_t8lSX2OZdKhqyP65i9RCaUuqqqxMWXfHoOBqEDGhYreZp5eVlvrgMc_uAPMgoDudb4AbXxHLZZc3Z_ts3rjN7XTOlEy6tZtnHj_jHKdHhSq9UuxsfiBWzYi5BwSCRJy_WB68z09WC9B7cOLrtMcTAwrrcyPhG7AYWra69iZWIDb27EoEkyY3cJ0J5ok6XsUL7p-1th0c1cOCWXblFFWxzPdMpDZSoY0xVyupKFY2Uv57cbEJ7Rjcc9SmXr6DHGz2zHI9qW33c3MryXLYWJnKstsTY0D1t99dEUxJRH4qz7bM2tuCnQ2hhJe16Fdk6tV2Z_df6wMyJkn78w25jPrOS3xNkyUgvIdV-2R5zWkSk_XSX9sCLYPN6R9vwbnV-dmCuhSXMjvREDA3i6JjSobuPpqGrai2E_E7LXMC97c4oADEU0TlhZuMQXA-cyImA-d0ngS73d27swXnNexS7B3ozPclOTI2Zbble6bM7T1TrIX1B4zCh-IBiTf2Vzvt202PWHdwBUTCMORC5hFZFG5tXULdib1Q5E38QwrW5gEIAc6Ua4zE1fwkFjm7yChoMKFBjkk1_QOTwM_X6WeC_8TagUZOZk4t-pNT2_PbWVl1gI5GMh_44md3fnkY5G6VZhKHQNaUfXBa1oVUEIvSQq4oz71kr4Y2CZq8OHn6SZ-3XWUX3z1_9hkNExxAK95LS58kB8UleiXdj9Hk1mAB4RDOIyrAtQRoXp59Yg_wOdp9iF6ZDd-7-EsBV59r5y9b8DEgHoG6V0srBt7Li-Vkx5fSQm8Y_o5YZmJkAJDZF6BXyM2eowyIg3TynuirwmNZh2-c1dtDuuicUFeS8vLAIaFlYoRntdJ38ZkpqHuloGHLQiMkpp8YBsyY5SinAvQvYLz4HJX33n7v8FOwwrs-tVxlwmd-5qF2QpQmOucEva188PUs2RqAy4itY8n3MYuejk2AIUEXz8zkguZ-STwUQ4Qvls1ehva9tAS--_-WACP4iUOZMfvIdd65NuS6QhPkeXa4F4mgcc16ZUE7dqAR7loDY01NoWMGBnJE3l_T-x9HrCNjeLaf26YRyDaf-nSeKerjuvV59Jg32dle0zCuii0fU_F99fUHN9OvOh0Rc_MhcVprtzY2xCYoiJPIl-LzI4D4TePdvpcVXFg4sBy7u8uRc9U9M_NnUgywzprObzoJ0tki0JCFwAzitSkbXMBtUCGKoaRDjpVyDcPd7FuGW_KArsiAUhfJTdUVk12Crq3Hfimt4aoarRREfFbNeguK3Lz4tWuQPvzlxKSfYf1wZE9MfQafvTL0-o0RYynTpORZmros1Mrl-6kSnQzN9Ylz_Sz-aZFuLPr41k2DRG0fMhrgSkU2N4T9uplQVkG46U6qSZ_vxANFMrSNKCvJ64EdUv3wMCqRbcEKAed-MOT42a2tClY69w3ecIu4Stl6H2dm4rjwgohtMKEz3r7N7xwyj0Hc4JQ8mVizRreRyRieZ2jZm0KHGo9VDuvDlHW5D6oGAplC1ZCLF6oSW13M1cnO2p6A7KP0O_tRLeKX9b7R9hIf038tPhDR_HnALkdphJizg-bs-4vBSA9gfVh5B91st4153TufEvFH0V-PQEcfgOgaXby7Zis4iEKUgMaKpxIae2DpHr2aek44HVgfDwifGb3e4e2OwXLLpsjSsdl6-aQ7Iyc6E_lt5RjyqohyiSUEeUQDMN2LGqGWjh9o5AdrIIFJqyOx9jTiDigybxUbWsMHvBkjc0wrmzTsw2tWPe0tGl97pWkpplDT4cI1f2EqYhPxvQHAhQyKflHwRJprwh7Fy3dACzZ1vT8RqNIa-el2opWajEUFlTL-Rcr1_0NI9t8c2qZ_km6ETqGmF7XZmr8_AYv1Q80U6z0BzyET0Q2oBNWIcWa_FVQtsnnzK56oBzV1mHzapvnNKszZjZK1Cf7q2mV043v6DN9-yBBSI2r_JT5JvNUruZd10Ym7dAp96q55akKB5pXDuMQjCfdPQuC2CblvRmUkQXX_17CAJbx2wER-FPkSz0eD7Jni_qVWYq2Exv0Stp_v7cQIk0rI08GzTAS4VeggR0dAaV7mk2Bu9d7NBsF25GNnMbp3jzYPDhZgkJqYZHl_A9y3slo0ZHmGoVDYVUIEeMU9G3mBQuxeEwBbjy_wUIVFc-BSA0LN34VRgU0bsssi1m2XMMa8ONe0efTsZHL6yv-yFzWM_GcJMsdtdUZWy6SkdquZgOuifwVuka2Y49ZVKOpTaB6DtpRvhy5oQR7V1hQszvLe2mA5hguEzDq1yCkBEnO-GK0HZeqE8qbd8d0OB-W6iSJMlwjZq13erL3KwJntwp8TDb6vlvvitoUZV31UycCldyEcM82sXduc38bTGDFMv6sNMKIjfXVTNRxns9F-qJoDCZOIcBPYRNeq7gdLej03ya6jHEGxuyXqFhW-L_KOAL&opi=122715837)

The **fcping** command performs the Fibre Channel FC-LS-2 ECHO ELS command and displays the reply. The max payload for **fcping** is 2108 bytes. When no **-c** is given, **fcping** will continue until user interrupts.

## Options

**-f**

: Flood ping

**-q**
: Quiet! just print summary

**-x**
: Hex dump of responses

**-i** *interval*
: Wait *interval* seconds between each ping

**-c** *count*
: Stop after sending *count* pings

**-h** *source*
: Source is *interface* like ethX, *MAC* address, *WWPN* , or *FC-ID*

**-s** *size*
: Byte-length of ping request payload (max 2108)

**-F** *FC-ID*
: Destination port ID

**-P** *WWPN*
: Destination world-wide port name

**-N** *WWNN*
: Destination world-wide node name

## Examples

Sends ELS ECHO to Port FC-ID 0xbf0027 from interface n0.170 with max 3 pings.

: 
  ```
  fcping -c 3 -h n0.170 -F 0xbf0027
  ```
: 
  ```
  sending echo to 0xBF0027
  echo    1 accepted                       16.170 ms
  echo    2 accepted                        7.053 ms
  echo    3 accepted                        6.803 ms
  3 frames sent, 3 received 0 errors, 0.000% loss, avg. rt time 10.009 ms
  ```

Sends ELS ECHO to WWNN 0x1000001B213C9DDA from interface n0.170 with max 3 pings and payload size 1500 bytes
: 
  ```
  fcping -c 3 -h n0.170 -s 1500 -N 0x1000001B213C9DDA
  ```
: 
  ```
  sending echo to 0xBF0027
  echo    1 accepted                        6.597 ms
  echo    2 accepted                        6.925 ms
  echo    3 accepted                       12.419 ms
  3 frames sent, 3 received 0 errors, 0.000% loss, avg. rt time 8.647 ms
  ```

Sends ELS ECHO to WWNN 0x1000001B213C9DDA from interface n0.170 continuously with payload of 32 bytes and hex-dump the reply to the screen
: 
  ```
  fcping -x -h n0.170 -s 32 -N 0x1000001B213C9DDA
  ```
: 
  ```
  sending echo to 0xBF0027
  echo    1 accepted                        6.937 ms
  response length 32
       0 02000000 00000001 00010203 04050607
      10 08090a0b 0c0d0e0f 10111213 14151617
  ```
: 
  ```
  echo    2 accepted                        6.923 ms
  response length 32
       0 02000000 00000002 00010203 04050607
      10 08090a0b 0c0d0e0f 10111213 14151617
  ```
: 
  ```
  echo    3 accepted                       84.929 ms
  response length 32
       0 02000000 00000003 00010203 04050607
      10 08090a0b 0c0d0e0f 10111213 14151617
  ```

## See Also

**[fcoeadm](https://linux.die.net/man/8/fcoeadm)** (8)

## Support

**fcping** is part of the *fcoe-utils* package, maintained through the *Open-FCoE* project. Resources for both developers and users can be found at the *Open-FCoE* website [http://open-fcoe.org/](http://open-fcoe.org/).