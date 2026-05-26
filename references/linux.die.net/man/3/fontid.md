---
title: "fontid(3): accessor functions for fonts - Linux man pagetemu"
source: "https://linux.die.net/man/3/fontid"
---

# fontid(3) - Linux man page

## Name

Tk_FontId, Tk_GetFontMetrics, Tk_PostscriptFontName - accessor functions for fonts

## Synopsis

```
#include <tk.h>

 Font
 Tk_FontId(  tkfont  )

 void
 Tk_GetFontMetrics(  tkfont, fmPtr  )

 int
 Tk_PostscriptFontName(  tkfont, dsPtr  )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DgEJ2fW2yR5Yv0hpP9hwJ_l6sLH1ysPdZShDPJ3xO2xQeyCDZY9olhb2ftcVM0yN1UtQo6oib7ero4Z4htQfHtdhDOcfPpikDZ07h4cgDfUPeKuQU)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssVNIfu3zGL912bC-SWAUPS57JF-3BnXRrQDhoRIKPcGohD6RKrx0m1zEbHH_a0QgmzyZLQcsmrY0w3yWQOMMovVj4Myy8UJyTVAT5soYfwHdbFkfPpE0VSJrEf9ZCf5nFz6yGzESta2lSIpGp2s5zHPSNcB3ICglDXhJZM06iz5rMjs2Bzu5_BYqV2jDnIrEwuSNqD2lcRHS8x6ItxzpEsVq61e553gp0gULQjEMAFTiyr7arcVUQ1B1Wq7zoCJMbZHjD63x5i7p6CmOow1O0ObKEHv72ShR6VuCwqrdVlQ15-m5EtV0zcHnEb7V66wxUm-fjkSCuDfjAhPj7wuPbK4lfJRMZNVWHCQ4k3yBk3V4J_SewJ-AYXu7hA9iCBh2n5_t3ACNVSQ3RBd3scGu7Rsh75HUGcYWge9hgrhuWqlTaNbzPQ2px-DpSz0saV16ULRaSrma69IBRyPKc2sf9vLwmrJfEwrRRkIDrIWTU7sqt5NxpMxykxrsI1UlEqHRUWmSzxDnyFpJVXf2jg4jkxfAlew7n5Y-lR3McxZVUp_JPV4gj5TYJyWGbEdtBorsRfsceevS9Jm5-4JDof_RzG71Hz_CD9WLAQmNJsKtsa7nMZm39zwdk7gIdvXdzDCY5W8hW3t3mwbUhFmkmjH4WR8mrBIaoj7Q2WpQtSqxfAvkSI2KLFcMNS5_mJXzY9RVti9x8LuFL6HXYVwgF7ldKPhU4hakhOMPz5yLhWYC3qmpv7XoojU_wLqvtc1IlLOJbRIAytb3tNzqQktr1ZHqyMl8yadu1spqUJ2gVXxCBmpcw7KqG2WKSSK_c6oOUtDBFnkwqXFRihWrmw1N8-rIY9QzHPioRkFcFPQUhBiB487GaixOhL3OjEG4zjhdm1V8gYt_VV1YLdeC6ishaqDBfqpXlLy2JK5W4vw00vIWePQ1qerhAkKe8MY26yqOyYxVmdoSs3mILwVe54DjjNWrvj6UbvBT_ewZ-AxK50kAhI2j4R1SfJRBUm_mWTRYbUHYIp9o4QmLt5UUBHlB8oI_OuJwarjo1yUo0AmXGWud8bi413DbKmjv3nzTUfx3ST405kesUFY7TKJXNEkzSAxr0FLhSmCAFU1iCkA_bA2NAOkgC8lFv-aoaFHc7f7g3TbwaoM01q88yobc3AI1cQqJfrxf2FmqpstDgWWD3URCoNBi8h_hhoGcLUtJG3M_ILRhvDmx8y7N86HydYr-3mrCr9i5icvuTe9MY8YaTKwD4hrZMAk3Tscn_Khqq_7MmxKawgSzUS1fDW0YjTMhooLa-UisKPT3ZpY2UgRy8M7VeQSCVStnlI9xoQWW709F0DYtQfWTEE0PyE55NJA71zxx1an2Wquv-G4XHvPD1XMPnPjSgY8kPNXxZUBQPmj2OlYApnbUHVIlS3GJjUFALgvjydJzzlXJII9In1NgJmV0DiSfxqIaDX0FzavW887zAwmecx5POi5mnjESvDOxAnCN8emBbqZjCuMElBNBVrCKPl3VuMv44QQnHqetA_6qaC4bsiiV8Awukd7ivAwMll8bhMg7KuQ2LA5uFntewQmSJXqh-JuE3N6EalbktiTdw9Q-Ge0nVGe73bvYZvflm90ErmJz97eX6mH701-CE7AUiu-pQ2t35QSN0UjMYXH3dUW87Sdz1u8yxggO6xpumk8TUyDZw3AmrGmrnpLmDWgu3Pvy0EN3tS8g&sai=AMfl-YRE7RzbdfRbcyurMmMZ18n1lOqSlEPsxK-yYfBzfUArhAHhVgeHkTN9MvUZGXdyoEGMSGT45GqMySIWbbV1wUOltqrMD3VUCjvui_e5_LbazxwKzbgyQUzjCDfa_toC2BoYgxZEI0RcH_z13ldFZRsDW6FHAIZw5yCDvVAXTBpVqIQ_AMb6HEY_CIc68khEbOs3UubbJBDZZ210OcvJrZKZ63X2AwLdxG19T8Imb4tzRt6BcFeI0JWrlxxVOjvo7Cu9wrb5QPCoKrKan_T0bp1gc1w6xKisWC8MFlBe5NJa9uPPnRVoYfc19Dks_n0OkWSidxRTX0m1w8EmhIj-igGEs1DfAYT2l1EDvQqrmmdUxYvts9511de72PFUI26668GhlKerSwWoBxBUb7u6_KLC0RRwhKwaUv2otEcV70ExefErTI1vNA2HoMTNpGZCLjBKL1NrwPCUjBous8RH1DJuC7tQNkHbe7lF6bKN2eqgjFfwp8sNIAP4kdp0DHrV56Ce3XsTCsyTC6ukG5JhUVLOzigBwOq2WU2Oug21gC8y1UYey9vvy7RxjszqDNRBqUUa7SiyjoW-cBQco9Vy7u9RHiZhx5flL7udVN7VZoxy_k1w5keJjq8ESMI7p-vZT9I23dtgXcLUdirpEfqRJ7spFJIMxPd-TBAb8gLCq6dM2DCQZ1xUXl1YAGJoT-UyLZDgZjTSHjUtPin58XyvrYK0DO01fD0nJMpTr2uFkZrUroZqHpdeFroy22XGapnXClFxlv24loq8gZnlxmxssbQRRMpwH6zzFC0S7M55_HVQ3KLhOjQNwjMfFKUFrXZyTtHAe4aKuFmIvse0ZHOEVBfq2hQgKwIoxhI89Wo1&sig=Cg0ArKJSzHskVRYTl_lO&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVpii8ftKtxtXwXcToioaXhpAOHIGZbjprBuPqh6eh6fyTOf7JFsNorxp-jWxA0cKxw1cFwurDXpm2Z0r_k9nSWh1wj68Hgs5R6us12-m8zpdSAotHJRiN6acEEX6FgLhpT_Ta1K2cTl3eMv5Sn7BGjjeuHinWW5IFp72DpAv0UZWaoxDdxBSzsfLubu8zUh1xJWxfhSa0l2BOk_lyQ25N2EZgWjYZIT8irSAVW5SyPeYU-KG9voWvNLpviUVM5DDMlL0DWIVk4sPuTKmbpBbbHi1dla_oqF5rwnSx--OFXAQ2SmZZT8qadAleLMxHChoDbEzH8XQ5_UH7U3c9smZCGqa56n2X0yA0vgk_aVkYtwGgPnaRK7DDlS5CIpuxdWSDwy-HViQrUgBiuwOu5AO28kgtuzGl8EQwdbxbW24iZIu019NUvSzTBsyPp75PMhBuD9_y8ODUZXBmZkdUCzXtMiQ8UgzakJ2BlGahXN_1iTnZ1EnXmS204DErTUy6oVq4L1NyUovfyXt4kY856sKj2StjsDx9c9sosx6N8gkAo57sefxC17o-FdPwwsIVU9DJ_v7Irinlinw8pqWsZyKlxqtnk7-H3H3WNdDZiNf-5dJlytqfpiVsa1E656_WGbbNFD_MN-6vdPG88uw_bhEnAWlNcDdBt_CxFqJ1ZyMHCMRLz2Slh-lxnvC8upCXf_TKXgvjgt0G9WOTy1Ct2XGBXJs4tSVWA7Gw93ZauDdv2-IsOIDJkTzTMsntQFulSNNqy2nrNMCm97Pof45OjpXp0dcNTT6OmOXoJ4wlccWqrcywCbDmXDSP4eiimdp1road-sAguINqBc_pcQ58MAoJWmGVDENB4IfcdnFaYr0_l2akKYh4OmJK-nags8hbrMK9bRPJ6CnY1yBNNhAAdUv-IC4nEFKNZXuycaCzIEPwhCFLJevKfMpqKpM0FLQNT_xDEi8cVWlIo9ET5MICAsGodCnHDU74BE5eOSJWyeqH_vBbPqxxOieE9bIujbcAEXkSKKX2SlLf0tqEjI6P6hzrrUPn3obdGizZXqanRoscuQMAPf8LHOQoYk7lMYdFIuD0Wrk9Gupgg1yzLjx0_QC2MIv9IoC77khEmMgrThsYJS_fmgmrUk7mE_ruw62xbqnTaOElpybZ9sOpOvmjk3nlo2JVmg_4gCHCxUHq4oyJZHqeLonnt9kze7DDezIPDhm-uhzUIkDK5rkWM7bCVJXMv98BIioIW9C7DOHCdHEtXNHxf1BzX1qZr-c43pOgLOWBaPlfw63UWcHtMY1gwCcd13ZHN6VYmHoYjnaelXlVq6Qy3iWX-YexgAGb9rPW4J4vA2CVzzny1YV7TQcwggp86wCtmICL_LaEEC8oA4o6uFamPCZoeUwUfF7yGGRAY6urRcnVgruejgK4wnS7O62czpcXwR_6TDoYvl_yL8UIVT8p15cJO67m8YKXkeE8igQoGOV957QnzCWjy6Nq_UR1ZstTKQgJIcE3d7v82_jSSWVN2T7h0OF7YJe9oNRswQkFQiipXM8kK-4u_gcmkwQQR-zDS1I6X6qURlspT_Bn1j-9aT6n7NwvqjVAUyYlzkd5C3vwtIHK1Wj-8tql7UNFHSwgDnfZhZd1zf2DnfAyAoQFunV5zvQHFd-rn2MABJH591aZH5SGD2WzdVhhPQjCqm-RJ3kNolMD45sLK619X_dlhv5xyZduM7LUCwsv3Hz9Ms6gJorV36uQtZVlpS_p-saLmXlugOFWXpffjxPztA39tY-z5-pZlcveS-xtmYrOkvne1julEReeRGTDBl_WdxFanjTApSG_d_fKIlhw-6dtJqvnz6FoVKsA0iF3-draCSR-O2Oy6Qzz_ihE6QxQMjBFhkcXD8_xR_8syOSv7lKx27utoTIVazipOknnfokUB_f4LomJjd9X1MtEQBMqtRkF_no40KBmabk9oB8lmlDTYkcGbXEUrowuuGVYWWo5uhV9xobj2KGOXZUTU3BwJyByBkpUOoE0I1YKhNAhJ3J3mHpbMarMZLE0pxDN6cWgUDa0AP9qQuClys08YsUYghI73gJ_Vlcz1iRgRh2g3HsxkS1RDEoFBjkooLPSPf_Pjp7PuBo-KcLjclDvx0PWbmfgXbV5cKs4RcR4gMyXOKTY8rcQlDBXKs9aaCIk682W0eJP2qAqPiisZQ266lhdFWZz-KHhEbguBT1RqHksFxBLwuLxR79kENDFKOuCO-y8lMOPHdsxuNOkErlpyJEQeM97H_clEzt4iL1F7oHEsQfZj0pizJTsLx8o_4QrNZ_ZsuGIeu33GTHhWYnH6sJVyOf2TPWzNVMIuDAJAH3MfMIqh4G6D1VXzeKfkvMyEkZPkEZfIFsWUcyPJ0vl6sKJvAEfn7DeahQSF9xi740mxqymV7BQGBxI2ek8)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRtpBNP2-enrO2g2t1SmN_maXecYnRYRTh9vgxH6Xz8VJm5F-Rg2S-TJHZ7rNbnY8-UFDlgeMoLhChhdB2tOWhRyUxNuw)

Tk_Font *tkfont* (in)

Opaque font token being queried. Must have been returned by a previous call to **Tk_GetFont** .

Tk_FontMetrics **fmPtr* (out)

Pointer to structure in which the font metrics for *tkfont* will be stored.

Tcl_DString **dsPtr* (out)

Pointer to an initialized **Tcl_DString** to which the name of the Postscript font that corresponds to *tkfont* will be appended.

_________________________________________________________________

## Description

Given a *tkfont* , **Tk_FontId** returns the token that should be selected into an XGCValues structure in order to construct a graphics context that can be used to draw text in the specified font.

**Tk_GetFontMetrics** computes the ascent, descent, and linespace of the *tkfont* in pixels and stores those values in the structure pointer to by *fmPtr* . These values can be used in computations such as to space multiple lines of text, to align the baselines of text in different fonts, and to vertically align text in a given region. See the documentation for the **font** command for definitions of the terms ascent, descent, and linespace, used in font metrics.

**Tk_PostscriptFontName** maps a *tkfont* to the corresponding Postcript font name that should be used when printing. The return value is the size in points of the *tkfont* and the Postscript font name is appended to *dsPtr* . *DsPtr* must refer to an initialized **Tcl_DString** . Given a ''reasonable'' Postscript printer, the following screen font families should print correctly:

: **Avant Garde** , **Arial** , **Bookman** , **Courier** , **Courier New** , **Geneva** , **Helvetica** , **Monaco** , **New Century Schoolbook** , **New York** , **Palatino** , **Symbol** , **Times** , **Times New Roman** , **Zapf Chancery** , and **Zapf Dingbats** .

Any other font families may not print correctly because the computed Postscript font name may be incorrect or not exist on the printer.

## DATA STRUCTURES │

The Tk_FontMetrics data structure is used by Tk_GetFontMetrics to │ return information about a font and is defined as follows: │

: 
  ```
  typedef struct Tk_FontMetrics {
                                                                   │int ascent;
                                                                   │int descent;
                                                                   │int linespace;
                                                                   │} Tk_FontMetrics;
                                                                   │
  ```

The *linespace* field is the amount in pixels that the tallest letter │ sticks up above the baseline, plus any extra blank space added by the │ designer of the font. │

The *descent* is the largest amount in pixels that any letter sticks │ below the baseline, plus any extra blank space added by the designer of │ the font. │

The *linespace* is the sum of the ascent and descent. How far apart two │ lines of text in the same font should be placed so that none of the │ characters in one line overlap any of the characters in the other line.

## Keywords

font

## Referenced By

**[tk_underlinechars](https://linux.die.net/man/3/tk_underlinechars)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEltsNxqDwkK7eeyCbziBoo&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ4GGaP-AQSAvv1qDDvoUUv0nsNHIYFWWfCFytdUQ7Suq4D1ptJtu9r69GTXXS9BCGPMwccVlvNFBQKcymmddvCwNOWsQ)