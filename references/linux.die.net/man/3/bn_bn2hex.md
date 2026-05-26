---
title: "bn_bn2hex(3): format conversions - Linux man pageTemu"
source: "https://linux.die.net/man/3/bn_bn2hex"
---

# bn_bn2hex(3) - Linux man page

## Name

BN_bn2bin, BN_bin2bn, BN_bn2hex, BN_bn2dec, BN_hex2bn, BN_dec2bn, BN_print, BN_print_fp, BN_bn2mpi, BN_mpi2bn - format conversions

## Synopsis

```
#include <openssl/bn.h>

int BN_bn2bin(const BIGNUM *a, unsigned char *to);
BIGNUM *BN_bin2bn(const unsigned char *s, int len, BIGNUM *ret);

char *BN_bn2hex(const BIGNUM *a);
char *BN_bn2dec(const BIGNUM *a);
int BN_hex2bn(BIGNUM **a, const char *str);
int BN_dec2bn(BIGNUM **a, const char *str);

int BN_print(BIO *fp, const BIGNUM *a);
int BN_print_fp(FILE *fp, const BIGNUM *a);

int BN_bn2mpi(const BIGNUM *a, unsigned char *to);
BIGNUM *BN_mpi2bn(unsigned char *s, int len, BIGNUM *ret);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/7117002770502179457)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CcIK4mAQCap70KKbxjeYPpKqasA-oyt2ChwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3AFP0ArxhIdgX7VbN_wxcFEzOL7Ab4oWIz3BSBqhp3en-7CbX2uCcdmSBcLI4rN75lblo9J3yw4DSuoaygAb1q55kBxE4Lqh4sD5yJ0AKqJyQ5HbRPyir-BYm2YRG_mlWG87kPLQTRGdBjZLzUtS66fEkAOZjGxstWgxPAs1XeuM8Gn1cz11aGhHNQ_jM4k5Motylp-PxMHQpvfOFaR3LTUn6TQYkeeXJ-SFQkmOS9LE-a04UUstu1m94Mp47Jq3lkfRlqvWB5xdDHwH4h3Ps4POhnNSwtfpZRG8BNkowAT85OaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYvoqK1dSxlAOxCVcpzJWdtOaIgAoBmAsByAsBogw-YhkKF2NvbS5hbW9tZWRpYS5tdXNjbGVtYXRlahkKF2NvbS5hbW9tZWRpYS5tYWRtdXNjbGVzeAGIAQGQAQGqDQJKUMgNAeoNEwitporV1LGUAxWmeMMGHSSVBvbwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsIjxQBIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInqCK1dSxlAMVpnjDBh0klQb2EAEYASAAEgKeevD_BwE&num=1&cid=CAQS0QEABaugfYJNTx_WQ3tBu8z_J4JlnLS-hadQ-8I03jN5068Rbs3dve5goALvOj1PBivADq6Mglp7SYDSWpfgSBufA7lAoFwYIQI8LR29dEZWj_rTGFuULJfTC5V3fFfI-BPUhzZi3LacU8XZvLzHyUX0tylfxCStfTGTZC0TsoXa_cY60dr3g9UND1Bp4sv_UmHDwdqc0T-342TDxhKEGcKvw9-lLphS1hh9pFxAhmefjO8UbolDPfV229yDD9IWNH2XcQhWBfTdI_l1KiXKQjjoTxgB&sig=AOD64_09PjyDffzRTpvzy6Sc5t8DEhxt8A&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMInqCK1dSxlAMVpnjDBh0klQb2EAEYASAAEgKeevD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUczvRQNW6flo3YWxAgyZj5pwceOwXtK8J2H1zVU3fum8fClbGDU6cCeVrEjO3_Q8oIJ7fwuiI9vOMLMvMouJcaFtHTLOWSVkTUPPNni9qHEffxRTx8iCL57xyHilvD5BJrvXNZ1yHfwsGqUUMevLOpwjFHnn_Mv6t57YC3KtarrGuZ3JHNYDels7R8sh1KIqVbdovtkuH47Y3i0VudgZ25v2DFTQP2RLuEP6Ml1j3bjVXhiNHEtxb1SOq-NRLg50qZjwaWjzcE55PUu0i1hBfxNzOfWli5T6tJKQC1mSfbZrV86uqzCxVrb3574RG07r27C2xYV8shyyXtCTf6I7AHajXxQ4ayJAuyn9vDU8HQmXLjG3kr__gipfCgxl5YtFmbeXTnilh1LlcDW3ZYISE4pka0YvDlrvw-td15WVLbLoycsGZs7WZ3O9_5mgHMxhBD7LgA0wZuIVYQG_cWrsQe83I-7LcmnTvdDUkSn2cBdizccwuSxBudN4Dsrnyc8VzKw2l82ZtoZY9p599bCh8ImVvvqWD4MB70qak7Ge5ET-U6z5HOLC6mXL-utfy-V-L_VSaldfXisBLhcCLb5gEa61GCV0Fi1NYrW8EyJ1hLZAVbnzik7abzudke-v3CcZ949fOVIuu74nLTnlXJPSQ8zL5jMpCJ1A27dUFykAD3gbI0sdHITl28k0SIYJ7W1xLZH528VmdBRDucqECk9_P2ThUi5muQSgxce2XJ6zoFZhpgFG7EIDChOaxxOhCenk7-Xk2WgVZ_nTf0mkMrpKiTbG7IK8ImQzNtYFxeK2z5nykCJ-GqcXMgHG5L1XXNknFuEMeyqXev2oTb1k8DUd_-YE8727Sl-p3TC9_lQk-NOwCEvZTQs-mtDhALQMDspVPinvT7KIszKYlpBid7OjHOTBhGUc5I2ocxoZE6fXtxqp81IiFLl_tm5IUFZOyTCOICqouJHI5ufq8F5Albc52x0Cn1N9bW1homOm6tCBnr3Ksc_9elzPdJHpLuf3-vm06KiSadJT1NZ2UUIUfFOZ_5FO-c9wkAHznjAiuRSA2ZUTF-wlTmCvXwdi_CcgXilqO8jxOH-ew4TYG8m7KDvOHcUb1s1feNjPklFKXDiIKU3s-p1A_CQun14FTZJV4iSY84BzhlILWcjM4WGO4LpNoxGdwvc7JF1U_F-EUtGlr5OsgJlDg8FgoSWihEXoy7x7oxCfcuFoEGWXFczZ-ZPOorHotJb6NTjm4ZtkraGeVQLryTBKqze-BKGkJT_fNxwVTON--SfmOzzW1uCjVs-K6ukHx1LP3KCajtKPGZeAPYujnzfbX_KsdiDyw5u4FWBiPgHtG9YhLA-jBk_014N0Ru_hc8dzvpbC2_X27CKxenhdnC7Ersi34ndWvZLSAgfNrxoE4tw9PX1j8qhgp-ftyRATEjt8O01jq633mkLGFqzuy6SyzF95_S5Bu725ejr_M1Uv_hj9upxr1-ZEZtSg3B6fd4pTSTcyaQ7z0LDjLNeA-e09t1Ttj6LD-YPSOKJWTUrXF71qWPqa-PHmG46jFpEr-uPEA0fvVbhq2Yg27GasHlsVDm6hxLkRG1XyIWBZb0F9Rw5HgEq8IbtJG1-POTsiRf82cw8yeFKy-mBex8dbATdE5lZ9ayfEIhWaJQeadn3XtXuAjekaj0vn8NUU_6KbdKJYy0f72vsdvVQwYIE5Md02eCdDcCpu79x7ZBEqU3KbVXerhAO157opY-4fdBng18UFw2hFVsi3xFIRhATM1mhDcdHMTOVtMDDN8MaQ7VFORTFRzGSbO_OOOiTJvftxzjEpvuetknSFP-0yWU8bxfm-argp3pMs0sBOl0eVFoRcIdnV_zftgFANIZtVlkxMheGKvGY6K4ODi4WvZmx4PPjVxoRIQfTgzkObX1nlLewj5MLWbLctmNC6tuPtKYJG4jRuwL_3GDkqLlY-rD5ckgmw9ad4QCtQ2GyUbQtt9cDrY88z390LOj1OZoVC3wRsgMAtgS0X3gmG3GP7TvZXijoiIdjORYLhMFDJNzU4p66MFhYV3Zt_S7nIZScpFHCc9NT3Gq9bkfA1vTqAL_EMWwACr0ZxlqBMAA0PhQBqKkKGxA4q4ugWQPzVEALNpAwjqoQMYff9MObiqal96Ea_NrWrF5A-5x2iTXYOgQUi7bPsuzMFNs7vyy4sQPzW4XaJxJyhNrZmTZHP1VMyUJ493G5u75h42e5QWvfOZMKLDHXTSsv8xikKU1nuauJeIOznNrdyI2SOt_KN0I94sg_-kcLco0SeunWyq2VOxKC9YvDVICH9Qu8Ql6eQbDMmIvZ_nz8z2DeJRQ8N_1ZqiapBuQKmAHFqo_dp1umEVbKabSRTP79csTyGZrAeEqwy0sF0WxPiHvMlReVlsf8lGuJ-bYhgKhyXBqsDzkYZpHkW15jiKgtvsQqD_ypLBKNus_pQzK7Qv1hGAsysnM8n-N1FDBbQ&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQYpJCrz65186eShhH19UhThsmLvYAKa8ZnRrQ_Q1QoaSE_Dh6A2gP3VoNIJAgfLti-89Y32reuvubYV8NUQpUSFjBtGw)

*BN_bn2bin()* converts the absolute value of **a** into big-endian form and stores it at **to** . **to** must point to BN_num_bytes( **a** ) bytes of memory.

*BN_bin2bn()* converts the positive integer in big-endian form of length **len** at **s** into a **BIGNUM** and places it in **ret** . If **ret** is NULL , a new **BIGNUM** is created.

*BN_bn2hex()* and *BN_bn2dec()* return printable strings containing the hexadecimal and decimal encoding of **a** respectively. For negative numbers, the string is prefaced with a leading '-'. The string must be freed later using *OPENSSL_free()* .

*BN_hex2bn()* converts the string **str** containing a hexadecimal number to a **BIGNUM** and stores it in ** **bn** . If * **bn** is NULL , a new **BIGNUM** is created. If **bn** is NULL , it only computes the number's length in hexadecimal digits. If the string starts with '-', the number is negative. *BN_dec2bn()* is the same using the decimal system.

*BN_print()* and *BN_print_fp()* write the hexadecimal encoding of **a** , with a leading '-' for negative numbers, to the **BIO** or **FILE fp** .

*BN_bn2mpi()* and *BN_mpi2bn()* convert **BIGNUM** s from and to a format that consists of the number's length in bytes represented as a 4-byte big-endian number, and the number itself in big-endian format, where the most significant bit signals a negative number (the representation of numbers with the MSB set is prefixed with null byte).

*BN_bn2mpi()* stores the representation of **a** at **to** , where **to** must be large enough to hold the result. The size can be determined by calling BN_bn2mpi( **a** , NULL ).

*BN_mpi2bn()* converts the **len** bytes long representation at **s** to a **BIGNUM** and stores it at **ret** , or in a newly allocated **BIGNUM** if **ret** is NULL .

## Return Values

*BN_bn2bin()* returns the length of the big-endian number placed at **to** . *BN_bin2bn()* returns the **BIGNUM** , NULL on error.

*BN_bn2hex()* and *BN_bn2dec()* return a null-terminated string, or NULL on error. *BN_hex2bn()* and *BN_dec2bn()* return the number's length in hexadecimal or decimal digits, and 0 on error.

*BN_print_fp()* and *BN_print()* return 1 on success, 0 on write errors.

*BN_bn2mpi()* returns the length of the representation. *BN_mpi2bn()* returns the **BIGNUM** , and NULL on error.

The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[bn](https://linux.die.net/man/3/bn)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[bn_zero](https://linux.die.net/man/3/bn_zero)** (3), **ASN1_INTEGER_to_BN** (3), **[bn_num_bytes](https://linux.die.net/man/3/bn_num_bytes)** (3)

## History

*BN_bn2bin()* , *BN_bin2bn()* , *BN_print_fp()* and *BN_print()* are available in all versions of SSLeay and OpenSSL.

*BN_bn2hex()* , *BN_bn2dec()* , *BN_hex2bn()* , *BN_dec2bn()* , *BN_bn2mpi()* and *BN_mpi2bn()* were added in SSLeay 0.9.0.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMMG6XcVZyMNsg-ziIF0LJs&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -57%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)