---
title: netkey-tool(1) - Linux man page
source: "https://linux.die.net/man/1/netkey-tool"
---

# netkey-tool(1) - Linux man page

## Name

netkey-tool - administrative utility for Netkey E4 cards

## Synopsis

**netkey-tool** [OPTIONS] [COMMAND]

## Description

The **netkey-tool** utility can be used from the command line to perform some smart card operations with NetKey E4 cards that cannot be done easily with other OpenSC-tools, such as changing local PINs, storing certificates into empty NetKey E4 cert-files or displaying the initial PUK-value.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/15353763854159193752)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CxHY_G9sBavfcMITyjeYPtp6C0Qioyt2ChwG-6pb45hUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE4gFP0K6tonBISK-4g-XZM1kRdHTjImTc1Au9jzaDAC_Do17rbOZXWiPW16MRr3tI1n82yYdyTnbgaw7Jb__QvlPvmntQlXdLMUQZK4VKcSFR3GHCB42LcMt3r7uxLlZmnOlXYilI1jP6AGe0Ko-s811aWqTlkDQYPoTY0OvCMu_ucqi1vLPlWx60lGi0lleyjrSpL3EiW1Mgf9iWwv9QLGUfKdqRyGQtP0Q5hI_t0pEbZsED83RFUBKrhi2VVzujzqd0Gzzp80d2AAw3MFhP4c0qgO3sznhIZizBGEhfbYIGMWqlwASs6eaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYubvSjK2xlAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIttzTjK2xlAMVBHnDBh02jyCK8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAACB78kASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIt9bTjK2xlAMVBHnDBh02jyCKEAEYASAAEgIja_D_BwE&num=1&cid=CAQS5QEABaugfVfJv2cu2pqyJcdm1VQkxkq4_QrPZqvP_oZoc6UHIdiPFigw72mopCvlC0Uf2F-Asy-5rQLBx4JCVHGG_Xb7EZpQ7oagnXnATzyUZ1QRgJBy5gVRWXpwh5gq4nYNy5KdAUF1pImagErPqdaIrfwMl-K1bNk6nHmbqQh8UNedMnn9BeWdEEZXcmdgcLsEAQgAvFREIbzl08AchtX1ilR9Zie6AKQlNJgAstzVAYXW-Q0igt-tMm7mztqyW34Gc5Anc44QhptgLpz-30Gwg8CEbo5iN07Sf090t-gL7TORy6oPGAE&sig=AOD64_2N9Fd0tSs_-vwmApQrpyciP-gfrg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269420%26utm_campaign%3D23535535876%26utm_content%3D805129866841%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIt9bTjK2xlAMVBHnDBh02jyCKEAEYASAAEgIja_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXgB5ZNGTXWgA3sIdKzOFLrIJArT5MeOi3Wmbxt3IKiaJ45jL08skVQ13KjPRALxOGAglV4Wc4kSYoYLFaYm9ThMzQ8BwyFBmJRki76k-QiA_wBlsOCE5Iz1EH99sXq-djTvaLv9ZCB-rwfbPVuQ5EfI_F7vFoJz_wv5hxTaOsG-EEkg4Y4b1FJH69Wrftc3pVwrjZza85NzyW3ERmmqIrSPGriWMBaX1cEYPbhn_mZYX8asjiV_IL059FbdwOAuEAOW5Old57e7DnCDq5IgEh7iP4VWKYKCz1h4Sj8nutbqZL2oA-mwY6MbAgSalAC1roXkTG-dCyhVZWler0pdByHzRYr2tUKIQxKWll0bDT-fjKFIw6j_UwmUxDySrP6fEz9RbiEVMP01RTwTv3MO7sOC0f29W2SbS6Xtf6Yf84Nzb_-7Dk7TdTzj6T1ImFJDslANiFhD6mwobrZp0D0rX18LBH_ExuKNS9ysCv47ml2Nv17m0MnOkfh7hLQTQVyXaKPairt0vu3L70WnVcGTCvZn70ldO7RV5jJC9qPTf07sQUKORl0rS9pZfMqVNdofabMDUI5wBaKBO9ar9oJTl9xqqkcHg0jRBlKHxp2caHk8JPVq9h3Jwa0gUjb6ZSi3rsMO7VRRdqLeew0cUBsennE7TzfzK_0OkME5sKrn32312vRx967oV3t69C9KPPurhSgCiWQ3k2v_RRFOC7NNuF2bG_fDPhY5QcLufBFTYd7lqKXy6-EczjI92W-2fpPQ-8ysy3IFOt7WM_ZN0pd_Nx9-mePnp0Gn3WX7CeXsxwhtdA93FMHoH77RsGiVn_edvaE4awz03PIEe4Z9NLVndA5ZWJ-UO8jC7ieT0EilNogLOJ3xpGxPNnlpbfaDgh_-nwBPbayyKDoS_ldtMkIfuY1kyNiqrP-y1LuWSVhLHqB1TJyRUQGBAX4HI4WaI-iNyPMwBBRDZLSkywHs6BRABI3zv79X0UicN3CYWxDir7cjTZGSEXZtdSiVh_ivKjNxBanwV1L85mtEs0bkyILYr-Yf8HRTRBMSWU7A9Qf6L6hN4da73tfR5O07PcF4kbRiCffS-22Esp9GXXObRIIXDxVmPnAUzrGSpYhTcJwvSo8t-PndYFpqyydheHH5PHzgLGs3G_rLdkeYZXCo2AAhHQ8hOYYV2jRvBhUYCcylX06EmAWWLYNtSi2BtovtZDn-J6FAmV2GrX6U49oiEwgT9PDLchHnMXIQWahNm-Y3fV8oqStbQSoZ6BcBOc2oHI0XBonpdr_h5SGKW6OfyxVVHxjEexdXx1OOob70DaUJB6xIisGESUYdX2vZOWsufG1iSS_dBgWApB0NNQz-LVUP-8VHtYZ8Yox9rSV1gsSbHt0RB9eNdx4otQpYqRN3t8M5yUqdSCs6F_GKA0Lle6mMSC_f-b-VUamRxKultNvW5D0i75JVLWWGCtbuKtF-IBbCorPGHCyRFjw34-NJGCf4dT2g3OjPiZSKjXe4Ht9CWsay1eIVgcT-TTZQAGDQ_1Jqu2fBH2MUHYoNy84y0mZhf3_z1_K9n8rWev546aIXqqEZA08hYMKPtV4woQKCCsjYKiEawutSgCo6DuUQ7e2dxJ_WMjblKkgOvn8gaqqhL6TvpLXUAExbf5UD8THpqJsL3u_3i_N84FK_khlhUTlNK5D-aMzN5r8cW7YinjuPYl8GTbzYY694oH9Vn4ZJuV1e_1PjGJK7dSoueLUIjUmWAIawNQuLl_J0Ks8Ma1TfSqyHDXs6TpiPnK5lVOzdqltv34Ok4xM0zLBAtzyFRL9Q-vrFdDQF0ImNPLZxvAuAFnxJwuoxjXA1CAla_9Gzl0eLZTSm1WTG-osQR9mHzPifkUiwr3Fi5BCcN-rP8u7DS6XzdsJziSUVLEthTFR5JvbveapP1wTT6ghIp8AEwE1TXXD8gVU3ZoXblOl2MbO9Grvx3BbIRlInhWjN1PDBkXDolKxoptY1vHhE1DdflKNS8WN3geGgkgwWTyXetnDnVedTu-EB8QRU35mViFzJ-klCIL4S2ErbXI3xrlIUNM12nJKGo3nUlfCdZZ5BdM17KEqvV75r-XnqB0hsaAk3dG3sCVCIJghgjzwt5SyJxm51iPywkIZgaHvDQkNQoBEGRNKqFlBIq6Kh2b27_wUE7ENvRKir8BeW1oWyTqQJGq-lpOlIUXGKQ5swgughgP_YzOLnBOb3Xa_BHNS_4-MowQ_C2_ME0jbugiHWoIYh5lDGaELXI4mHyFTuQhVEvqa_vrSrIMZUcnv7AGeTFuR2YGWS4qEqu446qweKQ2ARU0hh1GFZX4A6rmvMT_4hR3XocLVGcVXBe5N6P6njdL1hSt_hF4krPwhFEmzeicfPsbEn1UFP-6HQFiDc4X2s2z-5uvgBtzY3V02zlFSd61B9uG5nIoXjS9ADZA1Kkve4E2MDzj-fxi6MgPx1boSrZxK35W85MLdh4eyQ47fKny0uCEaNwL3kn6NDSfK8gig0sB45ZbI3hM4toJR-7JJEhQxhLKh-TYZs9mqb915n53sq4FtYGmAigF9a9Z8_ewwLnpv82BNr10S38zsuA0kcYNj6PLBLmrn-0OlWyXV-bsKeyjbkY1tffIszh-EzPiZEtYtV1irr-bIXhiTcbQ-__ik5lcsZ1QLceSfGKC82MeXudl6VwkUB8tbKcWgb8bOzf4dkR1rZiXOiZuRe-cB658B5OCWhPa_lYWw6LI&opi=122715837)

**--help** , **-h**

: Displays a short help message.

**--reader** number, **-r** number
: Use smart card in specified reader. Default is reader 0.

**-v**
: Causes **netkey-tool** to be more verbose. This options may be specified multiple times to increase verbosity.

**--pin** pin-value, **-p** pin-value
: Specifies the current value of the global PIN.

**--puk** pin-value, **-u** pin-value
: Specifies the current value of the global PUK.

**--pin0** pin-value, **-0** pin-value
: Specifies the current value of the local PIN0 (aka local PIN).

**--pin1** pin-value, **-1** pin-value
: Specifies the current value of the local PIN1 (aka local PUK).

## Pin Format

With the **-p** , **-u** , **-0** or the **-1** one of the cards pins may be specified. You may use plain ascii-strings (i.e. 123456) or a hex-string (i.e. 31:32:33:34:35:36). A hex-string must consists of exacly n 2-digit hexnumbers separated by n-1 colons. Otherwise it will be interpreted as an ascii string. For example :12:34: and 1:2:3:4 are both pins of length 7, while 12:34 and 01:02:03:04 are pins of length 2 and 4.

## Commands

When used without any options or commands, **netkey-tool** will display information about the smart cards pins and certificates. This will not change your card in any aspect (assumed there are no bugs in **netkey-tool** ). In particular the tries-left counters of the pins are investigated without doing actual pin-verifications.

If you specify the global PIN via the **--pin** option, **netkey-tool** will also display the initial value of the cards global PUK. If your global PUK was changed **netkey-tool** will still display its initial value. There's no way to recover a lost global PUK once it was changed. There's also no way to display the initial value of your global PUK without knowing the current value of your global PIN.

For most of the commands that **netkey-tool** can execute, you have to specify one pin. One notable exeption is the **nullpin** command, but this command can only be executed once in the lifetime of a NetKey E4 card.

**unblock** { **pin** | **pin0** | **pin1** }

: This unblocks the specified pin. You must specify another pin to be able to do this and if you don't specify a correct one, **netkey-tool** will tell you which one is needed.

**change** { **pin** | **puk** | **pin0** | **pin1** } new-pin
: This changes the value of the specified pin to the given new value. You must specify either the current value of the pin or another pin to be able to do this and if you don't specify a correct one, **netkey-tool** will tell you which one is needed.

**nullpin** initial-pin
: This command can be executed only if the global PIN of your card is in nullpin-state. There's no way to return back to nullpin-state once you have changed your global PIN. You don't need a pin to execute the nullpin-command. After a succesfull nullpin-command **netkey-tool** will display your cards initial PUK-value.

**cert** number filename
: This command will read one of your cards certificates (as specified by **number** ) and save this certificate into file **filename** in PEM-format. Certificates on a NetKey E4 card are readable without a pin, so you don't have to specify one.

**cert** filename number
: This command will read the first PEM-encoded certificate from file **filename** and store this into your smart cards certificate file **number** . Some of your smart cards certificate files might be readonly, so this will not work with all values of **number** . If a certificate file is writable you must specify a pin in order to change it. If you try to use this command without specifying a pin, **netkey-tool** will tell you which one is needed.

## See Also

**[opensc-explorer](https://linux.die.net/man/1/opensc-explorer)** (1)

## Authors

**netkey-tool** was written by Peter Koch [pk_opensc@web.de](mailto:pk_opensc@web.de).