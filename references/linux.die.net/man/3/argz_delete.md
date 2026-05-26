---
title: "argz_delete(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_delete"
---

# argz_delete(3) - Linux man page

## Name

argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify - functions to handle an argz list

## Synopsis

```
#include <argz.h>

error_t argz_add(char **  argz  , size_t *  argz_len  , const char *  str  );

error_t argz_add_sep(char **  argz  , size_t *  argz_len  ,
             const char *  str  , int   delim  );

error_t argz_append(char **  argz  , size_t *  argz_len  ,
             const char *  buf  , size_t   buf_len  );

size_t argz_count(const char *  argz  , size_t   argz_len  );

error_t argz_create(char * const   argv  [], char **  argz  ,
             size_t *  argz_len  );

error_t argz_create_sep(const char *  str  , int   sep  , char **  argz  ,
             size_t *  argz_len  );

error_t argz_delete(char **  argz  , size_t *  argz_len  , char *  entry  );

void argz_extract(char *  argz  , size_t   argz_len  , char  **  argv  );

error_t argz_insert(char **  argz  , size_t *  argz_len  , char *  before  ,
             const char *  entry  );

char *argz_next(char *  argz  , size_t   argz_len  , const char *  entry  );

error_t argz_replace(char **  argz  , size_t *  argz_len  , const char *  str  ,
             const char *  with  , unsigned int *  replace_count  );

void argz_stringify(char *  argz  , size_t   len  , int   sep  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A10a-ZXiwQinYJSSm_JqJzE5Q1ydtd8bmKDLsX5Eljm6NZ7OtKa7hxyMASWRIhjTw46NLG_gjPVZqx58vMqxqQ-0t9ervtX47-YJcia6rIXWe-_AQ)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstmVFxaoIftrM3_Ex5WCV6w2_fvsWpW8qwIWOGUlFYnt3I5OSbxRs3ic4WuafqKZXq5yVdt4Iut1Lol6OO2pm8a6zaOusfRh84HeXqSaoHj10kFFo3DrK7m0m3YYs7ZBR1vNGmklHmrD11b3hQg7JGJ5918vQf3oPH92Rppg8dqgLcjRbguDWY3teU_DQSOK23uETZKMsGPuQYkLEuYMzpFi4BAN9RR6bDRBdaKmCsblfgB0JNq1JQEOAh6ooTLV87RvXsPHs2oA4D7r29dn24-IpEYX5Vhn6Cbxymn2ubbrp12XHSJlWWJ6G8buGXmvUai-_4efPplBGkXM8hqXoKzByk26knX_4r0i-n1Xgx-0Q2WDbknmCl8cjRh6AP4SLcQXHEThoWcrkAOA9GnuW0pAQ9IyUa-Ldxi5fcl3RwO72gdfS9QcT0ZsDko8aOz-ZoRFItnMVjMJd2gMODYzB0TXP4gEjkHVUmJidKwhJZfSJhopEmAeDz-pnNwwikOYoageVxpi8HkILVgT6QgRn7JA4jTlM8-mTNvaiPqZb5Xb4caoSryrW2AgSmZyLNquWES-qbd9QFl_2pYuShb2nob5bs4E3plpmyi2LO8I9PTfwmA2VQVouorZyISVun_hAiAmcAPzVDFQdenYYJD26nFXIrg8b17fTMzLXuY9IMwzBox4nx8zF2AECWfSu0EZ1MazmDY6eiGTWWzpJkW2lrd4VO_GJslVSmMgUYXP31i_oeY6PPibvjujNb0dCOXXqceOIx6MXWEMHa-RjsfuFWAC6aH0qny6vifhz-BX4FtPOOwYA93iW-QunA7rcp7cAvfIXE-uKAAQDLetPLCFaHewoEcIHWP41yuUTL2dWqGdpLUI6K3W1gRxCP8a3tQBASXPfOteh-u8kye4x74H36HZf9CsikJFmyGBV7-rZVbSPLXa96zZP15ZtW3dY6AEukivnPgAwAVWRyalh3ptvmAZyNj5OmHIPwmHRPgJsd9Hu0Ik0TthcTUUZxWQq8lNV7GSoamdWAcI0srOi53OtLeL0ZS9hEIezp3Vf9NZlhICrs1Eyu02CADQKf7tSMjuPPYgaeaXsSd6M9iTwKM7TO0H-LM3I6GMqUk3lnhHUAnYKIt8LvvcYto46RI4MoK1nK0jTQ5Pn3W84QWXkBp3jwj2TXGp8CK5o-euqwgh9AmMupekQpHl9ySFreZJvtNL_rMBLE6QGdzrlNx9zEd6f8G2ks-q55s32s6A-o83m0pFNwsRxoRJbyrza-Ob-EBWKWYeHp4S6pB9YCwK4OQanpmhxfwIb2BTH56ToWzaWqGSX6e_US1s_tBNN3CYpXG4l5myNc8oPxA56g1Tz0A6Ot2pdqgJ8I0FP0OHeYGZD6WLKjoVgnGdXR-oCioHAJ8FhKAyaqeoczPaLeAuun3PDZYZl4Rjxre25ld7noVWWN3omBXzBuQreqzkK32MzaixoE3FKhT5xC_w6X-ocvplr4klo54PPmn5PhWtSsOeJ7Bn3GA3c-XRgivoQq6QcYMPgP8f17NfqRidLUoZHIBDCXy9b4IISWOZPUodZdxE1wc4rmsQiOrR9Ml_AUaQ4BwEk2f6im-VkYxGL3ScrnGoG819dGN-c8RdEet-ryP5TzWdCTgguiyxxUK9HXAOdY2Zd7udAWAKii2ry6bKaTQBNXi2jmk4AWki7ulufLp5kTEjWnEnW_Pbv8EREntI4I&sai=AMfl-YSNlBLBRKzxey-sZIk4zn9o2z2D_f5Ycg4VzUSyyOpp98ZgZ-Jvz_O4TaRUmfgTT5Ju_4YMgs6LKMkj6IYS3f6SfFFIvu4q_MJWaCTewc5gnybzz_X_2p1_VvKog-V8Pu7y0_E26B9tlyvP4aJASN1UbdB5es8OHJYvmVW827LLyqR5hmiMqUsyB553Dcyf3F4Vzy_G06e-kuIcgeVA8pZAz5IxuaVEnu-cOHoipnZnliOQqah8U2IwGIkjzQIyyBxfh7q1koltzUxHKivjzoFuPRWTUnjisin_3MrIzSpBxxjr8IROc8ITv9Djy3Ib7ocb8ZUU5ZgpA42A07u6x9J898NNmTv5XwlTkf14HbVEjz8pc_FdgaUF-Qw0Q73StaBLB8YZlZhk5rlcUekOqM5wPSuPf6K0WUYcdrEP-UZc4xxqSLSM5p9a0Wi1BRIDbUgVMqjV8ON18KT1UzWz3-vpneKUoNJfl-4o3HHSk5NlqaTTozaOmcAcNqtR9vqkNxG4Exz6jedi2GIiGcuTUp84yGv3ssosx2SBknx6El9u3Bqa-qTPIPa0niXmo6j46uZdCWylCaTjNdHBKzRvFVZhnBMa9Etl74iEGPia0avRpbYO7qh88UGAXYIw5dD264B14BAV1Ph_N3RIolvKa3bjrql1JDWYD4AQiCLIeLF5Vl2MFUAG2ECl4SEA5wmaGriKSku2KT4rwgaoLk_X_B8bgtrMaIla8q_tzhCro6hqQGfbEAPM9z_P5Totq-EDI_c&sig=Cg0ArKJSzBQrnIlPM9iH&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWByGN04qv_3nIbxmTbsf5rXA_WXlw-K8zOO3lkGzffgaxXrtCA69qstieYAoA-4k4qWCxK58MsTYgnMeSmWO7mh2ShMl6xFk1hfZLcAQWbi5UWGmIUM5rqckac7d_chOqtB2BoXrkr8HCdQDX3qVwimRzIbbAYPiI4_EaWHBo-2I-XAWkKnc4xahfZIQzNKHNdB4BULbOXqlTpq7NyQKJcLVWB9rhmOmuJ1qolJI8ImL8azff8BidkQtyilWPBBgS9tLvgtlZpxHfXk6W5X-pmSfRVBfGv8g6JLUoJIPojUoJXv89No-hvTvIrYanEIiov17TGQ0lkRUG2niFNoAebGyHz8VRsAhtk9UxNVAkryckFw2OLu7UCZTr6QWsbaXegvs92uCRMGvfnaP0ZxbSLwQiVR2ckdiErpcQwHAgaQprUGofYDvuq2y3oVrJ7CcaSI4AfawFoZFrWTUf2wBxzICDIhIEwwhJixgpdc4MmNeDpiU3kcDJQkY3pqay2Zl1tea5m9wJiF-D7xD-ZR5ZTrXMexrDpAwqOBMuojZbYl1Gb4yc4g8pBXZu_3wQRlvbTDoo2IslPXg3_kfQmJE1KqlXNhiMZxTKkGrIt6HdKZt6n3uMlCHigb5dB-0F51VuZSvfvSltuZQCRSmBLXQF3tsUlpslT3NhNDzI4CPO6o8NuBRaPsw_O3AJ0zVwTDga37kyH_Qw_mO3FnZL3dO-MqZhrEe7m0CqTlXeVHjuvquvRNwT_ffKDm_jRj_nlcRhhNcp4HUEkbDQHIIJaXeBzgw7Sguz-3HM_loH-wu3qDPG8NJ7PugfbouO4nR0MLe_DB8yApWZvsg7Eg4ZeIIJEkVfSYU-LTkoSTLfFKneICQNR0JpEujJROQa0WjxybqG411Jdou2ZSouxXhwGBahMs5-__jC0VvJ9fyYd0vdWcr4sj4udZdbGlNCnQgrvS_HwQvzOwwEkHUjTC_H7rSCeWC5wgfg49oUyC9hNsiAX6X6yn-fl_vqoWq-MaEN2_5xDFj_IQIlr1X9MaSCUdz1TK5D-0Zx-uFnNHWs4qRzPdeckvfRhcaXfjsHYgiuN074zbE0NlYjlPeGa1bbygKV80mKEnuxx11Sij30KS3S8Q50EOF1t6aukhKZUEdleM4DjRFWSfAKsDEGERlPas0GuWAWIupIT8B6hVAOiH3h-CqPD9cVJLXRewSmEDhI0yp9j6mySOHT4s6P7E845ZZl2fjicLNY4yK8H24Y9L-BvFqe1L192xtR4VczUf8FVrqBX1NYmUf-BxmLf7hFiSrkWsq3u_9-62_jdH2swVWbgmJo8Ru9CbpCHJNFVOGvQhCHAvkmRuprZNuAJ73Zu5I2EIaJeRlHbyJLj7UivrcRC9q4PWc5IxgXi2qrY6rL-tCpLe625eVfl0_f85uTeXe06VZdhwy9ZfBR1VDXpZ3neWodZUI8b1HHPoS1u8K5xPYergHsXtIbYcIf_83gjYCUjP-165kVpezLdKSkvm768IWO-y4mnFjr-8gC7CHVWhKXm2O4o9pFeArQB8iV1DI8XWs83bZLFUP2FE_Qc4OyWzUJ2rCCBCmPd9drGIqwfOGWHNxiSrME4p8wQQUxzbVj0H-1bqvAKlA89d81T21YX4O4qIB6KWRqMyRJ8BLvuSKpXVUuNLH1FhMNeB_hvbp7n3vlGkoxihylfo8M49IVv9WbMcYfumSIJ9CdDeLgG4ZDawNRD1vuP36wie6S0O3zVNxU3f95Zbr0h7MZEh0DQusZZRyhErvIRamA7xZAQV8gOJ7_HfO9he4dLUxYD3S62SKctix_upG8dKoV_KBAKnu27-hnj_04zs0umjQbhbObOID9aHi-secY6d05H-IePu5Pul-yTA-HuETKaKNlNBayUSc_-jVKuMBRkq9zArh2HuXXsPaWveaFluyTeo0bgOX3Oc5racto6fSxuy0jl-t0_GofyPskOMCvqsQzy6da2qXso94sHNv78EjBILlWEgBX5XZ2myhtTIuaDsZDHrsqopq7ldJsnJPYM2AFH6ti67KupdMTMoIoEcdOZ432iUUdBWH21K4uFOu8ZxLLVhwe4d7BQYsbnh7dJe6RQwsntfKxvZ4S7c1k_7lJ8uBBdZ132YWFi2hITuQUoksAovqfCnJHNeZswRyIPuNCJE3vJCTnXuEkEYj3LgmZtS2PA4vSkyvZddwoNlYwbxu0rQG1zGrsUmfam5UWIUHObllkGaj52gJFsdxdXXr8oy7zo5Yu9YJmJifKOzIF3YIARUtI1ijXmWzY7Hd2QZjuSgorxJ714rSMJWaZEdI0h0N41GtJU3NFNPZoXfAFBBp4JJI2OAVVISk1khD2S2H_LJcNnZgHYk8SqPQmUE3ju0r-nWkk)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTaQrEdRjys1dJbRsbPgt68fS-_dJSdXfsTj7CBWSMlYdePF0DMo2SDTEix8KOa1chyguuO1QjXV3dwL7R6z4hpapvS-A)

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.

These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have NULL pointer. Allocation of nonempty argz vectors is done using **[malloc](https://linux.die.net/man/3/malloc)** (3), so that **[free](https://linux.die.net/man/3/free)** (3) can be used to dispose of them again.

**argz_add** () adds the string *str* at the end of the array **argz* , and updates **argz* and **argz_len* .

**argz_add_sep** () is similar, but splits the string *str* into substrings separated by the delimiter *delim* . For example, one might use this on a UNIX search path with delimiter ':'.

**argz_append** () appends the argz vector ( *buf* , *buf_len* ) after ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . (Thus, **argz_len* will be increased by *buf_len* .)

**argz_count** () counts the number of strings, that is, the number of null bytes ('\0'), in ( *argz* , *argz_len* ).

**argz_create** () converts a UNIX-style argument vector *argv* , terminated by *(char *) 0* , into an argz vector ( **argz* , **argz_len* ).

**argz_create_sep** () converts the null-terminated string *str* into an argz vector ( **argz* , **argz_len* ) by breaking it up at every occurrence of the separator *sep* .

**argz_delete** () removes the substring pointed to by *entry* from the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* .

**argz_extract** () is the opposite of **argz_create** (). It takes the argz vector ( *argz* , *argz_len* ) and fills the array starting at *argv* with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array *argv* must have room for *argz_count* ( *argz* , *argz_len* ) + 1 pointers.

**argz_insert** () is the opposite of **argz_delete** (). It inserts the argument *entry* at position *before* into the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . If *before* is NULL, then *entry* will inserted at the end.

**argz_next** () is a function to step trough the argz vector. If *entry* is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.

**argz_replace** () replaces each occurrence of *str* with *with* , reallocating argz as necessary. If *replace_count* is non-NULL, **replace_count* will be incremented by the number of replacements.

**argz_stringify** () is the opposite of **argz_create_sep** (). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by *sep* .

## Return Value

All argz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Bugs

Argz vectors without a terminating null byte may lead to Segmentation Faults.

## See Also

**[envz_add](https://linux.die.net/man/3/envz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUDyjxaGSk6rVyc9em9POY1fhWqVB9j_HORUlu6vSQmdhoiE4PQWQqsvC3aGw5AANS-yYKV1JloG3Am3FFWc6NcTPYkEVk_meGAPknhGv1uvMM6_gEOTNAmTIQrmWP4a63j575UBamnO8KfpkGIUkm-iIaO456s7ut4UnKubITY3OvxVfP05grqbnVqQpXV7m6lKEgmtz7foV_ZU8i2aodqSbFxovE3hnC3_rqTjMGmNeEC-ni-B2vhPHqNLsTCq7c2tBusfHweLLmzrAOfNhdBEFxu3rn3ureRSvvkf6Salmb76yJoOOfwqQFgmnoJNJGue_tKtBFHPsFsP4uN82jOSP-RfMf3VSon2dzvZ3W5Uw78cOpkP5ZN6QvDjOU3sABMaARyMGkELcuIqAuV2JWtqdfD-8L6rDxTaRkf593BJn-5pafgbcH7WFg_-gP5pRdB8lf4wg4POeHHN0kfGWGmQRr8_kfFLP1JpwMA4sqPd8L45a6_qSOsNgRTBzrOcmeCJAah8sWoekP9TxyncJalxAD72d0AO7J6VWAbdU9GlXdErhhr2L-zrbNmuumQx3guFy05K2E8LYJamKsAngO9xlPeiNG4Y9np94ywmy9uUduUZe8OEv4wzFFnkfae4ZxQQ9gXsYfWMJHI3EuckxsZ5pJF0T25872wjM-Oj5pxdVzjEfeGsKFGGcYBc6jhNOy_VGe-LLpLVw5OqFGVJgrrkp1CsOrmgpL5OmB8Ju8DIPuIlyoMOhDib4an7EgcG31rYEUSixSqbo_tvTJLUaP8Kh6DW8OVdQW8s4oKTGhTQniYDRnFjGwFVQSw_0TL6dMqFU-ejekA53nbpKTJLzn_ig1jk72HmlKLnn9hItr_LkhL1JC6OSomEbzCBmqS4wSBFG83ZQDhp21cVTdNBhC5BtccQ-mBAYNKmlzb0GDX-PUgSlnmhvVYk1tmrZ_lY6fyRAxrjPhj1J_n-cBRw6UTksppd3PK0KdJXnnTLwrX18gMB-zuSipzkFoIz8DFRKnHCIKMh3V-gFq0ENUV8ioTwI5V30nhfBvTdLcgDwzv-IFZ8RtI_XJfsK2yaXiyYMLWwN9RfmIEvpDPKur7kCmrFpP6w4au8i3-FySgmEe4tz12Gl4dbCvA_plEtamEDnbDPoMHuoTUVA55XcEq-Gpkx6xYRlRtV1jWDUNwgn2s4z-_TgOb_CSq84JJ3HHQxwW23whh-pQ7x8_iBBzVSIZuy2y-YVOloGtY9TJxq27JSIq11gRKbG-xWPQDxftFBuSXLeeyfUckc4yRsV2naiWrEmiex8EKDNrgUMbEBg03kjeHcFpUAqcbPBgRjbPrdTGSTQfc80NefqFbztwcAK3ssuan8BIDS8ZJLu_WNIIbOURqBKR4BBamPupqb3BE6WqnqwWpmFkZXO_Hru-bn1vZ5FGITTlKlWuLUcyCLVBAgd9HWz0Yatg7Qi0NXkbpGdbU18xmjq4EbadtvsiEXTmUYeXICqg0-YmxRlPv7whtldEspsbvbK-emlfPMfv5oKjfqdRZ4cJHn7gH3enZlO-rGHx7qwFqyqX45XmcqGjSeUVHm_QD6Jk0ulcEyEHjs5jFZTxgqVC1lNQXuESluWXReoWXDo8E_eY323VLIvn7tPnH7F3uxKAq1RchXqVs7shYPqv_-ruRm1rB-c_QVC5T-rI5O7ArSMNk17_FwR-cTcvIAvpWfY5KpG3pURriIhQevEHTDgsOioH4x3YmtcV-2iox1J1XxeYQivwyHIbtecLuPs_A9YuacR6lDJ_4SlftyJRiuQgrW2ykAeHWzwlq1iJeBYhl9tIXui2DvvmTfp1R0sfsfbFiZrlf3_R9OhH95GZ3okiHyfd-YyyHAUJO0PXvJaOepHAm_jpyjP1MWjz_bD7-BqVu-mzI77G5nFIwMctpYAPXOpkUGuh389pJKNQqBd1dN4CNTD-KK8XhrJ7qJtiin9I-n8-yeIpoU5wAi54Z7DRit5X4bmNfLoGKwFv9m5G57hIdynVb_jhvwCyY584as__jVSrHm4LFjDNrT9pNedPbA5DovAtYXrMlCRleMrS7kHoQ7ZczS5hYV8CDZmL_rmVBIzMXJLAMEbCPE6thnKwROg3Dgp8KtAZjJXYT3OLyqUgSq7DCMIdZpiKq0ovqfwMd-TWrYFg-Wf6KrscnXQFS1YO0eCZwIRWhqfOETWDUbZV51APNQqxwnG0VW9LBHOrSkNqg7CyxtXteYevLNI4VDZaYskg9RnQ6_AEOOwwTdNtFb0vJmsZvMSF6ot24zrWoqdO4tBECWkki9cczKyEjII_1E9M57AdGWN4mnMWJ1TDZDdPhEfhj4z2iVbhgmMRBQsYe-dkA8Ag4fOKWrj6nvdBkAAQyoCwyG7QUOEoDjyvAytWwB70_uKdoh2YaX1ZkF1qAe1fF9krVYFZug9KoXbgawfNS27h5W2JxoBBCBWkUZ23zyf1zM9CGT8YYSO_HOerygOhfZgtCVQUWUgC0ZbYKZrr2sMWDI2lnK74BOp6AsjdkXTqa0czATLPFWhM6VCjqRPMcWvCdpB6Wfvq47D32pGqnPh8ZtWw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRk758wlIo9Iv5kBQRQcuhQF92IKh_goW1Nq6xaZ_It-grgVcj9RQUf3Wa3tUTUirisYjayFB-BYdgfTHHS4ynv2dtEEA)