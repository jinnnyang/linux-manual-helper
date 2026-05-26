---
title: "getimage(3): use image in widget - Linux man page"
source: "https://linux.die.net/man/3/getimage"
---

# getimage(3) - Linux man page

## Name

Tk_GetImage, Tk_RedrawImage, Tk_SizeOfImage, Tk_FreeImage - use an image in a widget

## Synopsis

```
#include <tk.h>

 Tk_Image
 Tk_GetImage ( interp, tkwin, name, changeProc, clientData )

 Tk_RedrawImage ( image, imageX, imageY, width, height, drawable, drawableX, drawableY )

 Tk_SizeOfImage ( image, widthPtr, heightPtr )

 Tk_FreeImage ( image )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![Draper Average Guard Costs for a 1500 SqFt Home](https://imagesnep.admaster.cc/ML/1dea8a67f728ce0b3b478714106ded5e__scv1__622x368.webp)### Draper Average Guard Costs for a 1500 SqFt HomeHomeBuddy](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=735465307f14dd69dc61c3be9a58699b&acid=21238&data=N5e8zhPF8a6RUn6N7LMQD0oVeAlvioXlpBUbt01q-OuDRFkd0wIfhMoFsZZ8afnVptQVQSLfsNVvm0joQQiA4dmUdJjFRV-nV_59VZaIm4QwlwIpplMnksZrCXVVMPpgGN_bNxwdi9n1SC7deU4h3_bc9g4yeMiuRcTcqmAjnmYqEI_8SKXI5-gyGlaAbQhV3lfO393uaf_3J4_cU1b_IYXp_ql8L1oTJZxe78fLSuff4e4u47LN5rB7pK3UupRJzd_ZIT0L7pOz3NQtigAKjHvGpT3lZwXyBXRZyeTO3rq9tyOtaeul9XQuVDPADGe9R_IyP3c6dA4r3I-_azpEWMH1cccvs43mzqrhxUPUum-87kuEWJsBG-QAQ8vapN10PXHmm92gWeCLEeKTJZWAvMgGdHemFWv7RScge3M8FQj2XsGOT4WGgawoMTWvop1RP0XUIHK-YcwDler5XMT72G7edrDpMuUG4wVhEdT9yTOBwCRPgHVs9iyp1e5yHx8K0m6Is7gMBWE9MDZm09t_7tkfwsdjEUonmXQe54hAbqAnYT8aIkvBhNww5hmeJsIdRA47IO1bdBcNOiDysKc1g1tLoOeYIhxqfFS3qtSTbQxSIEzGqURALZw4z9JNWzbX6FTjU5Abh2haIKhYaYF_r2yVtV6qnSugT2ZIuV3OsOiLrOpU1hxS_oq3Nr1ukcKtqep1W77NCHzzkzC4Pt_e3uDoYKLoH0VCUjFnOZs58ReTRnRRsd-0X5PY-6f0Y_gtXqiS7i-BT6qGeMgswrWEMeSYKDZflof5OjREKhrvMNMFgQGebO5F04eK4likTMqW7kMlNhDLTzIl_AoPMqbB4_ZbGzPDVpSy8rm_8AapWN1BMB-mrDyVicSJaRBvhrnwwjHbx8FPhJY3o4SYcpbnUCyTO0VOtJlndDhug8A7l2b71SW1YSvgeBYg18wi906uro9RsryG8u4izX08-OekavDSCsbCjMfM2Zy6tE2R9LKwGUzvZvwBI8G15ftFmS_BNFch2Efl5AYgw0cfyYD5X7g-xDL-AT_HBnSxj3ueeQIhADCUBvNZzenOoA7_38i3nBrc64dVPzi3N1Qm9fTB1t5-fgof-HzWGcjFkFMRY2vdqslVv8yvjsuZva6vb5mHoeUHGjJH_KDIKbYkwRKpf25EfQmd6m1_9v5Jq7yHEFssazHnwplTq4CqY8rOsY-bTVC_AlXOI9Nzb5gcfUp4pbsF0-Sb9y1KXbsqQxX7OeFVEkcN81pgkFXSR8Vrr_z1S4NzjXVYW8ngFQhoRXZWD4tejHjFGeD--2k5ysJdQ458asvkhsYBtK3h95Gxw05e9M6grRFzDJsJ2WTv__EGhdthhETCygsdON5NfnB6Q1E5-HnLMn3aeiJpNoFT92ZDoen8ZsHdH_JPAy-qDdxaWGaM6uKxZ_QoJ07mxVr1QGt86Br8z7CSUJZjV-cRu3KC-LhevYLsmhIbqXXq_H7lGDQolsI1-HGk0B_jvudU2fIVKFseQltgy-ekuCf5i02pE0Ua9Syt2hX-RdU4ga1Sy_iOPvNS-47fin9uUPp8eeaBkRJv5H3jDUM79jcVjxXOuThod7Q79mK329S6jqnArqHih8GsoaZdTkWeUp77Vl2SRDmoE4xXp3Ij7poi9MNPhR_gSfOxMKy-T7oVwnb0hAD6lisJT6mQmDRM5GaDmOk86MxUI6O0jbnWemcJMZHhoOWZW9R05c8hp33YT2jYuY6YSlOINUXONBtthAKVXjTn0Iid7ii5xT1ycXMaA0OVRZlHsEEhv-YllgPfcd_16gjWRdALYK45EJ5WvWAIXecoj33Vv3kjcMb7srOf25nIpENS9iXyufLu5_8-GO_B3SKju7lpMyO6Wi4flcUfZWh0BEutCwN29YCTvgyKQNPzdeF0Bwstjl6SQVLWjbByFOX0WPL55zadreqMB6uGKNphwDTAc697Uyr0h_UMoO5-v7Zrl2XfPcYgbr6-CKAsIAjFMsyP4HKvJ2KLASF7Q3Xdd5LV9hlF3ZwJza-aD1FhQHGsTmSl54kd-NJcMXoA_c5ox3A7m_j3VfXD1INJvkvxFqkeeuHGZF9a0N5pDwoj&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030523&tid=82&gprice=DDs_VStFw3mQReM2K8H9TpJ29JYOnPcUyiLT5Whmr_A&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCFkF_ZnwCao_ZHMLeur8PoNDg6QmltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT-AU_QEgXhWxcRRKvBFsUBHcdhHrFLCsx170LOVoCXpBElKPKHt1Dd4ztcPEEQBWq0fYfByupfoJfRyFt8BDW6hEVQrMdR_63PUg2hKEKcOsKpSIU_7cnaxJtMntiF4k7ZHavqgmGnUVtqZ2wlZpwcYHiVi8ivRnb5Cn1FiaE5lOhWvHmIFxwpbkJhp-d6ANbMkvTPlvpVUDniHaACPZw3_lHr-98L7lTWNaxTtfJh3Doe7oQzXu2bnutuiFDuQ1jEG9M90wZIzkoxwx7KnNxhhYC0rsQFJL-pLePfyDg1Wueb4L6JwdCjV28NU1BX5CfKj9D238gmwRM6jrSkDjTFgAbwxK6ah6zt7UOgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOli8h8r1xrKUA_oLAggBgAwBqg0CVVPqDRMImarK9caylAMVQq_uAR0gKDidiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwkpXI_CBXDXQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_2l9atupQwSTxuSWZwTxXsWwBUazw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=735465307f14dd69dc61c3be9a58699b&acid=21238&data=5-UzVzgmbx-9-6WhKfB3jZU8Co-Yuyu9FeJO00UixTLy12cfJHcP7F5Inf6rcZ-_YP3pKYllXNFbHFoYmrVeq695N9tk_GyeexC9GMem3Ilk8i5XRIBjX2FjFd4-A_5wHy8WYBtB1YblVYkLuPEAqBrgugm440iuURVrBMlDq2k3QT_pzv_hNRCQR5UrRpWR-6qPJFWCt5msDBlyx6iU1TSvk1H_eFGNi_Dw4LuEybploJBwxnKLAiMpDg60yklsbiM9stMrqiW8sEtzZXhAnqe3KelDMkKILPjx6hsNP1BEPEJKpJ_WWHRZop48BHO0fSsI5KgbuXNsKprZ_WD8j2TamfUDujcKcVJZeda7FbO0-72lxDdzSU_Zs0BlhzwDV_44siaEcDB3EWyLiDjnpDXXFK2DncM5_tQ_qgfcGSKdfusm7RVx8vsVG8k0ENUjCiBH9GQFI4xLmM9t9hpxq3mEGgqCFhp9KWrNX8Snzjtu06fFDKpYAb4AUAHyRyCuS02tyD9iRv4c9EzOLJBgcSjz4gy1wHE9rj75jGpVWF5qAT0ziT2eWOYQj9xqiJN3Rmhe5yCT6VF30YjRw-iRb0WiEQP4b9pC8g7SMNg2SKxf_beQcF4IdlpOKJlj_ghvb4AL4760FzECkBDxvxk42xyRpHdqCcVf5x4VXGgbWiC3sIoqZfkANEcQJz9KfkJO6Z1fnSD_as6uImDX-9O7Bw9nieSXccDPD84Mzc9bsxRAeAfwqaDgU_EAHgUQMwoKAbyrktXZ49IBG-Uv4ixQJCkxpoFPHrzQneQ0o2qLrbwXJ1zgkCXDL87T9tBiAxGhrR9_Fdyi-zYtg-ti3wcfsGK80mFCvmd1u-XeblBIQjlMd9jkIeOafLzT-fYynjdqKZZl2RTGz7hv7Tp8q7yXGBTkvTVbIeGzM-s9D3DFwRtv0tijBcKMp76jZFyUNQhhuNP0zBDyuo-lf-aYMlp7EyAflMXqfpYVbudoukRbU3qrZ68PWAx5I3ojN_5PZTOhDdoerLXPvNATBAdkBziD2DRePIfpUlsccF-SbzTdYMk6bBEH7rd6gz-sqwr7Kz8ly3U8eQ8o5qnJKh-fueNjX1O2B60UfXbEXLOY3-_LHeVAodEFiu5NYeDULqOR2Um82EYHGT3VX9EVFybQ1sOPlTsmaBhZy9Ui4AjotV8OL6fPn-VBVC_FVePBlJ8Bef-wqGemYu3dEK7GoIUvnCKBkX1FmHsQ8QjLVPO0ruxIbyNfQwY3oP1SGJvnm_eI_4d3cdb5NfD_wQIDmloxbhPax8TWut9VVb9aHO0kfJ1Ot06Nc1972RK2VGP4-dqCUgYVYb3v_pTSGfjpjgsBuQ92m0n19N_wCFx7UAiQne7QI4km9l2kelI90VYKSGtFoDs535GN9U4w0WRX8epM8-tLxqcvJlzFNhWEkL1jEtFGKLwd-ucsATQSpO4FZh7RngK17h1XdzpN8eEsbBT4qrMYGEEwEawwwc5DB8akiRP5Uew0ysZ4AFa3Fwmrdc_gIMGkRyszMeLnTcalVCo1oAshw9n_vLmAgRh-hYra8YEY8kvBNeuOV6yaiYMI8mo90VVTvK9yB1KH_lgEiPteXVQemQ8gLj4oGEfpLeVawCKlDtcHUC9rrmDc27isezTi-eYU9zpd9RwQHHriJl63QtCmbMRXqMrUX2B9SjcnU0kJyOUgNmcoOvVY-YUPwNgG0fSMBwuLzR5asvIzjp-YKpwXIQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030523&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSMyUdh-n2jHSC30x6fevjtugmqjgWreQdhn7gdIzylAtPhFS1HAZigZCf8wntLTLvreuh-EYi0HzIc1cW83XvZ8BDXIw)

Tcl_Interp **interp* (in)

Place to leave error message.

Tk_Window *tkwin* (in)

Window in which image will be used.

CONST char **name* (in)

Name of image.

Tk_ImageChangedProc **changeProc* (in)

Procedure for Tk to invoke whenever image content or size changes.

ClientData *clientData* (in)

One-word value for Tk to pass to *changeProc* .

Tk_Image *image* (in)

Token for image instance; must have been returned by a previous call to **Tk_GetImage** .

int *imageX* (in)

X-coordinate of upper-left corner of region of image to redisplay (measured in pixels from the image's upper-left corner).

int *imageY* (in)

Y-coordinate of upper-left corner of region of image to redisplay (measured in pixels from the image's upper-left corner).

int *width* ((in))

Width of region of image to redisplay.

int *height* ((in))

Height of region of image to redisplay.

Drawable *drawable* (in)

Where to display image. Must either be window specified to **Tk_GetImage** or a pixmap compatible with that window.

int *drawableX* (in)

Where to display image in *drawable* : this is the x-coordinate in *drawable* where x-coordinate *imageX* of the image should be displayed.

int *drawableY* (in)

Where to display image in *drawable* : this is the y-coordinate in *drawable* where y-coordinate *imageY* of the image should be displayed.

int *widthPtr* (out)

Store width of *image* (in pixels) here.

int *heightPtr* (out)

Store height of *image* (in pixels) here.

_________________________________________________________________

## Description

These procedures are invoked by widgets that wish to display images. **Tk_GetImage** is invoked by a widget when it first decides to display an image. *name* gives the name of the desired image and *tkwin* identifies the window where the image will be displayed. **Tk_GetImage** looks up the image in the table of existing images and returns a token for a new instance of the image. If the image doesn't exist then **Tk_GetImage** returns NULL and leaves an error message in *interp->result* .

When a widget wishes to actually display an image it must call **Tk_RedrawImage** , identifying the image ( *image* ), a region within the image to redisplay ( *imageX* , *imageY* , *width* , and *height* ), and a place to display the image ( *drawable* , *drawableX* , and *drawableY* ). Tk will then invoke the appropriate image manager, which will display the requested portion of the image before returning.

A widget can find out the dimensions of an image by calling **Tk_SizeOfImage** : the width and height will be stored in the locations given by *widthPtr* and *heightPtr* , respectively.

When a widget is finished with an image (e.g., the widget is being deleted or it is going to use a different image instead of the current one), it must call **Tk_FreeImage** to release the image instance. The widget should never again use the image token after passing it to **Tk_FreeImage** . There must be exactly one call to **Tk_FreeImage** for each call to **Tk_GetImage** .

If the contents or size of an image changes, then any widgets using the image will need to find out about the changes so that they can redisplay themselves. The *changeProc* and *clientData* arguments to **Tk_GetImage** are used for this purpose. *changeProc* will be called by Tk whenever a change occurs in the image; it must match the following prototype:

: 
  ```
  typedef void Tk_ImageChangedProc(
  ```
: 
  ClientData *clientData* ,
  
  int *x* ,
  
  int *y* ,
  
  int *width* ,
  
  int *height* ,
  
  int *imageWidth* ,
  
  int *imageHeight* );

The *clientData* argument to *changeProc* is the same as the *clientData* argument to **Tk_GetImage** . It is usually a pointer to the widget record for the widget or some other data structure managed by the widget. The arguments *x* , *y* , *width* , and *height* identify a region within the image that must be redisplayed; they are specified in pixels measured from the upper-left corner of the image. The arguments *imageWidth* and *imageHeight* give the image's (new) size.

## See Also

Tk_CreateImageType

## Keywords

images, redisplay

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=41aff251513e875f8d940eb6237d4947&acid=35131&data=RQQzbm3ioD0zy8HYQjd2OfKYOE20z8hw_iJRLFk108DMyfcg7MYseawZKs2YIynqW1Qb6MDI6AdaysAn9MtRd8t-JH2_FbJYmz64-_WZcqcQ-mWDmKNmV5jNP4b-3pm3x4oIOHNq7IUfUDhjAwxzuRupKMlM7WN4zZxWLtlfnpwgCRf1cxa9RmSF-zxP_qU4RC4vg6DO-UJpu3I6KmpSFBH8B7vjJ-mpCnF4eAhKwgR45PjfQvWOWZCakK5Yrw062qANt_Ql9k9XZ3qkVV0NeqzvTEdMxQ0cplIWfdtaa7Cpq1e0lCqCM6MHjE4axKAKaQZe-Z-Cc4eAf5WD4iwe1NNDWPWkxIee9a00_pPRV6OUNMQ_hqiAts13udYvlbsxr2WZayM5OdH356FdxyLrpdi4xMVIL8llEVddvDfUHwQimEq56Wt8Xss1MnD86Ub5HcGTl21lErVZRzPR4624dqWx3Hg7AKId5LtNJOcyYZEe_blMjIYYg4gU6vrj7Rn4k1VZwAM4JMX6txaDhygNixb5WF9-NO_Us-kV2SL3NGEQrT5_KOp8Fd_v0ScY7S0gACyOCwkv4InE4MF6Pgd9LolzL9vnj67g9KbT9LEVTWcOZuvnnmBJmmLpMqNK2fDFdiu-Nf7plED_9UZp_HnkbIonBWIyIU_xr3XPreE_sAotIAk0ByugD2oP05-7eqaZS3aTBSHMrPwS079AcMBh8jVhLKezPaRggh1h7eQv-8r4ept3fmZmqt5m6qfBHXXx27TTCiDIFBjGrSBN31kSIb5M1yvDLEwFMeRlCz-yAk1CY9hTnZq6fh8_CjE_z06bynKuzXdpk-POcUdijqKEB0S6vvvTsdO0SCVgOswuDyzR4myAFPEWL4ulJCZ8OJpp5Ui7gQodiODLdQ5FlyhsyDnXUAWtZpB5RgSe2140bXSHTLONTdA6sGIS1eXLdraa8jtORD9e4iko_RhtoMOzcCMjsnVdYRTXV-pRQS3NC_4bMw6KJ-83lXqh7EdrqduyW3tE-5RQS6PykUZ_FO0lZ7Ja_y6TKbhuQ3RPKYsL5AOOG0YAAFplP_dqPeKcp2BCH4AY-n43ghiAbdwBCidvoycBC_osHd8rBgtP3ET8nz7i681irhrn-TuuWU6FQv_RaLQ0XLBKmdPkSKlyBeSDD286oKccXFjt8deGdVX4iM9bG7S2CSwzaBX6adfI6QWDce6lR50yrMv5U27mkdUeWUUNem911Q1bpwOTGXyU8xvZEM0t7sZ04VxA9_chbnku1s5_3M5Odll8XOY266_CXfsLKdqDHQeD7ad7d_Yya21zY2aa-yWHHer_J7F36RzV-xF3qgfppbTDfW-e9fSaX-IBHIoyWoH_1VID5k2o7KTGs9I2QbCaaSCqBxdHea2YoAfI3MixK6qavV8M9noufvJCUrm19-NZcU6CIap0kgEwRP6Zcbw4_s073CwlKTje6hS2zPQiZaR3vLPNvTDtfZVCd8uPCkYzwhtkC-5mGtw1nw_fVZcu4UE34gS_iFp1gBChxduvxi6ZdH3Qb1R6HStqPc0uJK8zSVRwv2SYNe7A4JsJWB4VPgcR5mos5y8Usuaz3esarYyfcFl5KXByCBWvSmRBoSj6JNheMVyDKKa_CcrWyxvsdXT2wXHEIrEMTRDerejma_pgUq2zVr_VqkIlZuK3Qtse2baD97N4ppZ7hsjm6YhOAnV2KJWDl42Nt22gQTaPD06q3JxpESfAtp-mk_ySEN2wwHkby-h2wNBXNbAmRwQtucvWLuIDADSh7qIVe-WhF8NQBVNcP-56uJuu4UD520_0wtzNyTvniF56NhwhyCAEa7eyBedTvd5YuDKi-Y68v2vCdQbzTp_nZXX1MpzzpfRYyYq6Arivx1251Qwkwm8XgP5jMNAJzc1MddXn3OvsCXlmH-3HyiUdee5OCu2MN2npwVm7tBnXSPeB9R_6iKXQXVyAypOjqxG-s-jph5OEDHdNVfIY0KTDPEv7o4ZxwlOWGVvq0W4zbIKRnGD2wyLCC2gKp90-9XPeb6HaOWkS9YtJWaOTFqIJGO7RAdfTGG6BifijLsvspELXY-kkvXgVmT2bBMneZet1p3Qm5J8RLWEfueoK7kphW-RIStsoirOuQjffIhmtT4UJHevF9UIiGvoh0j3eagUg6ivL3oNtGZXC6bi5PEm86zf8qQ5qNEzhBZ06Q5jfOeXWuYaRGv1HlfABzp3aDioRGWg3wnCnTa0HrIRnhLGz5A&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&gprice=xshoriKCbEA0jg13iYXx8Bp_rc9AdnsOTqeMs1KwL54&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCAIK-ZnwCau7iHZeZkPIP1deQoQGltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSEAk_Qou5Vblq4U-axUG1LohZKcbuPwKHir1VD4W0lRBbnQaUqqk0Q9TZSDuYqQYVBK_QHGzgHqoTsoXYf5D1LQj_bs-zNO_Wnbq2kCv2KIjpt1TFFoT7pYkehvYDZPmxXXc4V9UylQU8z7FJemBXzeA7NZP46MWSOF2hEeyQCPpgYGz9kzju4BpDGUqjEKBXLSjAFkESvLbmIVLDj6xgLZbjWy0asGsqtdioLeOkACU06Q_d9MHY3ZLJlQsa8Px5Qztw5Ru_SC692zX4gWOUrH7Dg9mW1iJ61uy3TE4jLigb2y7Hqgh0Bb0_FSbLBTkvYxoiNyRHW6uc9bIbOqqX_9R7qUkCrgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYvZPL9caylAP6CwIIAYAMAaoNAlVT6g0TCNWzy_XGspQDFZcMRAgd1SskFIgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJzczMzASI00ASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2BoK4RCJ1oJgm_iB38b_UYIgCjBQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=41aff251513e875f8d940eb6237d4947&acid=35131&data=GLNtY-t04Bqt4QW1Wes2zI8OHvDCZD88UneJiItiaIDo9EL72YwFaJWJ3yHPLW92otlLFcRvE8SdZNYNqJ8PtOPufBFHDgtPvwrms4yb5OKb5ElDy6bv4iYIaTFZpICetg0WXKpf3jMAZhZcybOOmmiqIdCA0aD46MpqJTvS6uoq_ow_ZzrE-VOXDl5bHzIS_uzeTnvAXK-u6xjqvpBxePR4COoYuoNGgQTcX5iuTcCEF4fizYZLOEk9BJRyEpqzFfOwCHWuaLMv7esOLYx8Wl13qWUe8lgBDHM74oSkYdCNj8TX9Hibdz01Iw4t_jV6q6RFUz3Z4vRAkCKvzpIt2gqV5L5Sd2Fz1PDBhX1Faz7Lg5ANt-YcGJeA63ZoNt56d7nB36xvir1LxiiNL16c4yZgt3gqrl37WDWKg2pkBQitSWuvleVyWgDnh2V5mztQUK1AeSnssPoq4BpgXJTlAXQKUsx5OuJ_exGF5JP-V5J382m1fYF1obs07weUUBa1KtBpH8HBNUtvwSAwpzoEfqzY9k6-Vo83qyarbIq4dFqU9mzSlqrNKGKJLEdzHSR7DtcEPiC6MiszV7wfSKrP3MSEfGG9_AFyGpm80q1WLs0YxEDhuXMsojXGBeedv9MrQD0EUVilH7nYGldVXrJ065FkQqYTl19KVMxIFk9_aMVWoKudupkfBLOyv0rJq8aK1PZw4K7aw_uXdS5AwWW9ycXNJF8tG5t3KUV1MeuLzQUHKVbMlEfxVQcwLxx6kEV7FQYHXwbDwRDPEIc8t_FjUYK3nY-_a74A4T_76gjPrRH25_IjV3hyIBTdF8T8ZmuPf8Z3ihicZ6RSvi-02kMSRAhaYjjPYOIk0_GdPfeGPkoW4PW-QFAuZm_MdcKeHF_jrI6CSk9NO-XtzrI2wA-1NqEH4ZC3yzUBS3QzEiLCy9hSZv5TgwfXdqZliPkFClSP24VmGiv_N5L_KRkJLuqE6_2NhGl5JJXL8JdEjMqDZ6xMa_bN7zACLmGEePS3vfCr_gFN6yWPrZoGDmhkO4TQW1CSxSyhmoqq6t-P_xOpkFBF2QMt28M25Vf5H8ZIKKRKlHkC-4SmG4Htt-HWpRAVaQKX4DWXy5EnVIndz_8zYvux9faB5uDhwnIDzG450RXjjZDtQN66PEvWWKBZ0j_QZvw3dLxBlOkPkHjIN9-dsd7s5XqdlNjTuiSbzsG3Rcb5gLXop-0QsqiJDm7iwtCs5H4NN8NXv5KDtraHKF_VXAcreFfVOIWDQiS9zyigI3f6IBcFRctTShflXu7eGP22L2JjovJsFe29Vs5OLB-MKGLvWEUDtbD9rHzRd2ffKF05K40aEDuwp89mCwqYTyBAUdOl_G4PxZgJXxJMqhi5XGObPjPriKVC4j4_EJ6MEY9lJpirxqk-ErynuOBM3lQI3ysj31vXrMVq_IizLlxRQ6pIuavqPIeXTsAQ1KOPPfhB0eUr0KGDDgNOCV7--hYBJGXvDmaRL5T2I6Sa2flhVlFARiEH5f74swM8m5y3fkGPPyn9bvtjPKdeuo6ynrZif4xAw5A7lqzpSnqgUxLdlfgXDXy811nuX2-uk5f49RLBtzG1pgu_bRU11LYiadAJItu6Jwu3v-i0z7ExyaZFHMWqZHfxraHEVUTcyjlxuwgsL7B65ycqU_SVx-m9ATBqiOOMtgHluKzZ8TzL-zkhyo-YjKWu6j5LIw5Lfpb8x0c_at3l2g7tNoEyqlRByEqrvA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRPLs8CByl5A3A2s_O5uWqpxuWgaYt2LPSE0bENmsdbXtxm0X3JTdqFK147erkUfj9oPbDGctzVj2kVzZANGFJSXcRlSg)