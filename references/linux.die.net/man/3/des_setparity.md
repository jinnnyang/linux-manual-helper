---
title: "des_setparity(3): fast DES encryption - Linux man pagetemu"
source: "https://linux.die.net/man/3/des_setparity"
---

# des_setparity(3) - Linux man page

## Name

des_crypt, ecb_crypt, cbc_crypt, des_setparity, DES_FAILED - fast DES encryption

## Synopsis

```
#include <rpc/des_crypt.h>

int ecb_crypt(char *  key  , char *  data  , unsigned   datalen  ,
              unsigned   mode  );

int cbc_crypt(char *  key  , char *  data  , unsigned   datalen  ,
              unsigned   mode  , char *  ivec  );

void des_setparity(char *  key  );

int DES_FAILED(int   status  );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWprWqyMsw2zMQ6_5s7MC5-fW0dutZ9NfoH64XariR28lW8ff63-BkLL1onafcpL1BZ55Kf_P_xO7BIgnIspPEl13VGIwEPEUxu4FFwiF_QtKmWL_PTU5G-u2QsKb3asEaRIoDN-He-RP260uqk_DqHZ86BRMr55XJNMVO9g5dmuoMh_23DtZnSOxSQLq2E7qvLGJ6yaBeDZ4QTK2VRupSoa7Gx6qLO10ORopjE4fxmXBX8218E43tVU-LcnUgayqetU6QyAgvN8jFN_emJ5j68PsgKQYW6illBWyZIK46iS1GW0wCnWIo9r3Hr7WZJyuodRA6jQhYd5gAG9hMVbJSGp-MuzQw09v52p2LiwUGfQ3p3NLYRwieApD3u2-eVmmvaH8FeMB0UVbG40JBH9rjOzAAiiR3p3KEJ7S-Eh8cQG_NLJEQ4oCZdd0ypDSFV8cbgy4vrm1Sc4Ro_YZ9kQLbnm3gs66tFd_dXCqZJBBSeJrkOaeoVWwBOc73jLKx6pSHNcHsJwYtNnKXbyrW0FVSQPiQEDWBHb7bxWHmA6IoWDJYwGzEuSE8-FVcUWQod6wOI6qq8z_RnsMbQavghJdlwM-abKzZdOVfYjT1MaThTxBnmConH9et6bBESESCLUH-CPbJLOFBHRsQCPG54r5P5Zg5SQZZZ6MoKYHgnBe6Ue7ZwRR5RUMVl5I3ugcObfD5PToC7KG6gWTvhYGz1xfDI6Y4lmVwOpDREuwUuCvqSC-3s3fF2d9grncDIWQ1rgF3gwNXrZVUGnaav3ro5EPeTz3sFpt6cylx7vCK7UaCFrO0p_2-lm6Y-tN-NnxhrWsFSeAN6_xMRwbjIxpdGjRc6XAyU2g9jM1sLfnxvUmDXumYPFG3-mxvdIh30AelHtqfmp464p3iYa_Md-AO7a9b4933Hhp0cpg5PCldTF-Oem_okJVh7j8CijsZ5ppSllK4hxa7NIxMWt9eRDlrbwZelM7vsi5E4unYSYoWh3n53pqChA4Lt9GYFAim5C18j51aQSqG54Cz-2ve7HRkkUOxqdN7DeP9zOWqADUGD7GjmezN8cEHMsIPiSVWJpX9FjAhiLJo95pqoEFtmnN5FfdK33t551K4RcBeEp-HSuK-lHFJ-DNoLAWeSyQjxGsh-uORqjemsfxOx4zcMzXH_Rkfi9a9Dnvq2boeFvuW2e4ilnOPlj-y7b3jhXmcNEHmTYn8nyf9mTrNIyCTstI1BGnlu9k-LyGN7cfl8dRXhzz1xVHLvamuLX5o7nLscmM4rAz2ecXaTWBRGcK3K4-vgBiv_MvulYuVBh0ilOD26lKWb61VIxm2QjiBN79hzF0veFnbe-IcBsia7beC-H03vEz9H1lVvR3AUnYUibdklk9tQst3eNkDy-59NxAzQEJuQ7ysY1VW8Rfhk6RTTi529Vcm2HpuLtHHyXRfLAPQLD68xLWMNsUjQNKqWy4_KBC0Pw4iA5yBd1nAWriWJVj3inNMQXjWPyxZiMYqE0MOEiWr3C6GzHeMninRMFskJ3Wm77rtzxAXJk2VfU9Ra3y-ztzKFc90G1h8jNPgSCokkRUal0JmmfBTxtLq9EZKCzOIGQJ8Ox9egt84X2D61AoTGS1Ml1KAF6gnBBu-39MdEQKLcwUSY9pbNuzGy4VeRFrDSHgKyf174D5UAE0iZLB_hpU12Q1CFg8bxkrAA50hT0Mndu4wjS3wGIsBKi3mZxK02nLKHu3vUi9LWT66HmNhu33U5Hjx18dIJ26MIfuzyzJlLvoGR6NgLrjqAT6G8wbrH0RCaiiuC2XdHErAWxJ0eFq58DqpljMnmOOI24bVjUlJU0QfByzhK1EDX2VCIyfEyeV_7JNBVftMMAN2YH1w3Au9siNhlFDijmxJp_NbeeMMsRzmBivPNm9AruhwOuJo8_jJyDCVz3abMdYYsjo1MN-Tv3FWl72tfmcPn7Mbt1pDAxiFv0NnbmvYdifriWialLpirn-sR2X-_P7hoiIjj03ximoakohIxaHE-kMLcsiKMuKPzy_yg6dkTUS5--VeIIeLht_cef4hsAOdefMHgRA4HJ5fAEZPQ2QREynZ34n2on06YjLfIJQskDFwePcC6-IvXUSz_ccpxvQava5s0su_XuSmQcFXIZ9QxbLI7zt41NpTG5CLyaa_4DhJVNxJVcSOROQpDXACuihVVbYKnJQyokHyooabXAbclrGpLdE8LNzOCB0PQ7hDyL9Ay1NPmYR2T3ikmjU6gX9rVJcxv8LrLBOJNcaORSfVOQNxfKusXHKhGbKNxH3CqfpCLY45joj9AOqM2og-VY5gD1D-cmXkQHhZBAHZqt5NDww7Rd-BccfNSM4uD1fXxhPi5X-E01fRWmHukPfCM83BJH6cpXse0A8gJNJBRU_13hxDHVQJGaffvmenH3Dg4eBqCah_ziwDAHkgJ2_s78-JOzilGH5DM_SZNRCX6kNpzG1TShHM6PMBD_Lrp7IdyIhurW_FDByYJRs8B_-zR3g&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSyG9z4VNTiwUqop80QbOkNG0ozuL7ZCfHwhf9USy1O44Rfy1DpXpAW-Jv-yE8msRRCtOL6ndjPXn1CZ4p9ZLsfuQIz_w)

**ecb_crypt** () and **cbc_crypt** () implement the NBS DES (Data Encryption Standard). These routines are faster and more general purpose than **[crypt](https://linux.die.net/man/3/crypt)** (3). They also are able to utilize DES hardware if it is available. **ecb_crypt** () encrypts in ECB (Electronic Code Book) mode, which encrypts blocks of data independently. **cbc_crypt** () encrypts in CBC (Cipher Block Chaining) mode, which chains together successive blocks. CBC mode protects against insertions, deletions and substitutions of blocks. Also, regularities in the clear text will not appear in the cipher text.

Here is how to use these routines. The first argument, *key* , is the 8-byte encryption key with parity. To set the key's parity, which for DES is in the low bit of each byte, use **des_setparity** (). The second argument, *data* , contains the data to be encrypted or decrypted. The third argument, *datalen* , is the length in bytes of *data* , which must be a multiple of 8. The fourth argument, *mode* , is formed by ORing together some things. For the encryption direction OR in either **DES_ENCRYPT** or **DES_DECRYPT** . For software versus hardware encryption, OR in either **DES_HW** or **DES_SW** . If **DES_HW** is specified, and there is no hardware, then the encryption is performed in software and the routine returns **DESERR_NOHWDEVICE** . For **cbc_crypt** (), the argument *ivec* is the 8-byte initialization vector for the chaining. It is updated to the next initialization vector upon return.

## Return Value

**DESERR_NONE**

No error.

**DESERR_NOHWDEVICE**

Encryption succeeded, but done in software instead of the requested hardware.

**DESERR_HWERROR**

An error occurred in the hardware or driver.

**DESERR_BADPARAM**

Bad argument to routine.
Given a result status *stat* , the macro **DES_FAILED(** *stat* **)** is false only for the first two statuses.

## Versions

These routines are present in libc 4.6.27 and later, and in glibc 2.1 and later.

## Conforming To

4.3BSD. Not in POSIX.1-2001.

## See Also

**des** (1), **[crypt](https://linux.die.net/man/3/crypt)** (3), **[xcrypt](https://linux.die.net/man/3/xcrypt)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHXWBwLymGKyooOgKLVXX7A&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSUsiRU6hydMSwjhRQfbO5wJJRYhdMm3fxYaHyAg39jWIAjhNS2fjWZcUB34AMd6SnCR5_FlwGhYka1wN5bIdvqnJxhFw)