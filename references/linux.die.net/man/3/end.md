---
title: "end(3): end of program segments - Linux man page"
source: "https://linux.die.net/man/3/end"
---

# end(3) - Linux man page

## Name

etext, edata, end - end of program segments

## Synopsis

```
extern   etext  ;
extern   edata  ;
extern   end  ;
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4441459735194417105)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdPXWwVQCauKrOtHys8IPy4q5-A3SqLOEhwGzu6_r3hUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2AFP0JZwzfbOIsVBbBGu_UUD_37PES_m21eeBSxmzkwJ__ylNJWOgF_OTpjglRPxNi04LNni-eyJJ2SuaJb4mOrlWku1jH_YXMWquvSbZJjKxjaqDKI0VWe-9egBT0D_fhzepLzs-Ni4IaURTorSowTvaIEbHgKYH-EGdaa5i1IL6GXvnKyIG5R-Q5M6y0yyZyhEE9K_dqzYfILguWM2Ji4nNAlM3kVUmzkufTY1c6VlIMxI637qic3M6y8-LzrOqd8I7dx4bmn4cTLhUiVhS3YmCaAF1BN5WE_ABPzk5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliz97COobKUA7EJ_c37TXICpLaACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwiwlbKOobKUAxVR-UwCHUtFDt_wDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA4Bb2QBIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIopCyjqGylAMVUflMAh1LRQ7fEAEYASAAEgJDBvD_BwE&num=1&cid=CAQS5QEABaugfSV4_PhgJxY0BQXSOtFonJFGGjvvQU_7L4QY_qfV1RVjfuaz7qSjN9LAyiFisk7S3oeWUAYhHHsRVD8MbJxpFZuoL2EQyIJ8c0ezBqG65f3NrEkbzvqrJdzzr0v75MxQI7txOVK4tLAG2hNt1FfOk37GO_4OTX3QVaJoO0jcuo-3Pd_s2OxI7zIF3ZJAQOZoEzcD9UCmlTXTY_BumQdrMaoW9Y5JhShZwc8ccKBx5jurc48CI_YOm6e4vvtxDLIC6hgzAA51QQ4X33eQov7v7NlvdcXDkC4uaWDqmV3EUyVeGAE&sig=AOD64_1oa0HQG2gNNX5HMVkpHhSJiE2w5Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-no-alco/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D805209126620%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(calisthenics)_tm1(alco)_tm2(alco)%26utm_adname%3DGALnoalczvir_v2_cAF_dVE_pic_MM_tm1(alco)_tm2(alco)_len_p(google)_aY_gM_336x280%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIopCyjqGylAMVUflMAh1LRQ7fEAEYASAAEgJDBvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWg75OMuPho_F6XAv2xswQYJICkllfRG1joirdWRXFeM2RgBbkWQ1sdHa7xoGhVkBa1aFQBLHYK-UQy4CYCaQYioMZq8ZyVZF-II7VL_1xuY3Oo_kQIsKLN8dna6j6dffCGn6YNlv6BWnto5PHuY6NxCsyZqj5BW2kLbKoxl572-eTfRt6rdBb-zE5yoRd1sV6zLj7OvZwU9CF5c-E5Tm78UK5sKsoSy9SoHkUjUwPccKT_9ePQ82PR-rDkREsMmzGFqsLMqqi4y_H4WSKrp7QYT4zvaywFKSYjbJbVo2MaFqqW6xJfpsOGPwSLo35uBnSqPQ__W_nATG931oBD59WCPOp4B6DiYMPsy-9UqCRMGB2bQE9HMw6Z3s7-x6ms48O6w_xoBed-LS_BmtBdwdvAFISWLPAolPppQmprVdFWiji5RmYYt2zBQkWuPcdh8yvrHYhpesGKNZXxrg3l1l_2YLXP0SvCD3tiQee-08Fai7DMPdCjrKYUwYCND3T9hN1TovZPPjxeEF6OYjwUpSmqdnozAruxO0hjshkpiUrSKp_CTormySuPrbc0UeukOzRAx1JaKhgFkY2QevwAwg3RxORNiGMA8sSr3NOhJ9hgeXopSP-WBvvqZKaW_KhlI8nKyScL2jb1mZLjZe1FKAwzvSYeiWvg-y7LnW7aErvHx91zEb31vIBlpxac-QKt2Txq-neMNnEtjvn7W4Hp1yGfHYF-tqhkrprWrheT1mBH1vf1IaNxDN2QCnLAxk7g84534F59DhE25qs8VE9FPXWelHbOxJ08eIIw1vY6Y-6U8oPV3WhGzTqsV8XBxDDDpMc8IWafOeF3z6PQqW9idJLQSQVjv_VPvJxYxgBdA0_kFY6ioxUUH5onWFGDkocxz9-61xDXrRzk-GDEP1dmGbF0YopCeGjuw_pBLW_MSHak8BncpVvjOWYb3mUKtUeMtaVch5ymc_kq1L_R-3Ek1lEqZaur2jNnOPLPxKD0C0gG-O6ezN67xKGYsT1wDiyx7UplesE948evwbpYoE_pa5ok9jYzr9qtOGGDePPpVosJHBhAnTrXyeBOo_sQC5SyxxHCdKqTebHqJ4ugjsO69_I1oaB2EhlILIRrrn0eUyvP4HuhDkOx7zzf0iq2GdzYI-mwyreHx03eAE8ZpMfkuQe00hmezz4SFnLuCF6lTmEHj6IL5TCmMGM2BPvqp_d7cQN-2Nni0Ia7klhZce94iqAoSTAaYpmoZwr5NOVx3kXd0lUD_kb9skoGwbEMmVnhLFUyuiuXwtPoDRIHf5umNOPz-lcpH_J-uNIYxLiYntoIDu0IyrpV-nq3gPyAD9q6B70-w0MFZ85kUN3BknZvmo2bXCfxg8A-a_7mbyyfVsbWJgq-E5bHUHKOOsCyHXGPAGd2OvmBWbi3fVgDsAFLi2kuoNW_-EfskExqhCFlFNzqprXvTaw6lJ0fhai3cGFxLSbPHbpklhK3IG06LCWm3JfK3klEd4OABoouKbHfR0DAx1CbAMsSgIp4LhtRZD_3wWd_GssCq5FB4fSa1LWgBMPzO2WDqNwkG5lhr98RZlsDo2gVnAx5ex_djKH6fvawNDFeeu-lV001_Au7HfKZfaqo1oauna_MiC8Lyrd_nPMgjpOLT5xWzytEzpNVftv2SUHOuwGd1H9kc_DSUKNM-ThLZgZ56uwVEv6yTisejjBbFLPAzAl-J8Nhjl_-49eaD_AsjROveW-mi4oR2ZB2qbPZfAWbnq9XFddDM8Zwuuk22MSwImoV9DWhXFlufdvd4jcX8jw4lViF3pqPaNSaDI_T3csV54-m4gf31Cv4lGZxkbPnCYufFqW2Z8nWYds9WgV20GMzAVFCHh2LMgQZOuGFYLl0S9E4Jgwfx_DdTob-TGOZetZSU7EG7XAQKaOKik3LJTo5CBIQ86mpxgSZkgXxD5zoUaEdyqZZvP4cwd96B2D3KBmNLa-i0JMvsuVKctkSPaHN5LrxxSScRzJpiFwfk8oMQVzVSLfeQmcJMlq9EqBLMsL67U56fh79g-2zp_0mbhK-iJiH95vUiU3jbuVYS8M0Z4PiyZd66AFylv-BKnEC9PYtuKiCgKhbGz3RTYs7ExoIXiGL-oWnKX7M_y7v-pJH9U8TSj-cHrJjhpi0CVtkWz_roEzeDvAoBMOuQ3-DQYJ43fCofqUVNCx3hk46cVZQmEwlyaxf9TOlVJmirEYp9YlBB7E1d1zmdYxgfsSWLT8L1e_v8h64qB0EvRfyTNZlLBdUUfcVD4YstGmWvAPDtRKaygNrldH_a-hXfcqOXBjevJ2pFmHY3bu6a9KHCBcxkdHdkO-J8eoaPHLhHuY4j-Z59e00bi6MTCFdLuKnAaBVUQapFJnHfIZSwm3pPKBBOYAxd-I0Oz3tBOqxQidGbpL6cbkFnJDvpbnAZwVJaiutfZ7APDE6RuZZCqEggWfJMPJwYdKXc8-7mC-wwnCLdxmm9VgC8vPP8xOhXufjcWyYYyZq-CO9yeXbbX7c-dDxz-7OTxOcYpX64UzC2T-kPocHFNYIb9V_a_xRQctROiI8nesAl-msEviiHFaIOhxKgqC0DV5pCmUkQ9gws3yIJlG05RslrNVE_1npsU0awic28p2giWU2qAYveLoy2GdD7mtBmnGvZhS6uS6F_3b8a1VYg_hPu1fy50R5YYby8coAqg8c1bHZTPrmc5Sxs3DdfKQN21ak-w&opi=122715837)

The addresses of these symbols indicate the end of various program segments:

*etext*

This is the first address past the end of the text segment (the program code).

*edata*

This is the first address past the end of the initialized data segment.

*end*

This is the first address past the end of the uninitialized data segment (also known as the BSS segment).

## Conforming To

Although these symbols have long been provided on most UNIX systems, they are not standardized; use with caution.

## Notes

The program must explicitly declare these symbols; they are not defined in any header file.

On some systems the names of these symbols are preceded by underscores, thus: *_etext* , *_edata* , and *_end* . These symbols are also defined for programs compiled on Linux.

At the start of program execution, the program break will be somewhere near *&end* (perhaps at the start of the following page). However, the break will change as memory is allocated via **[brk](https://linux.die.net/man/2/brk)** (2) or **[malloc](https://linux.die.net/man/3/malloc)** (3). Use **[sbrk](https://linux.die.net/man/2/sbrk)** (2) with an argument of zero to find the current value of the program break.

## Example

When run, the program below produces output such as the following:

: 
  ```
  $  ./a.out
   First address past:
      program text (etext)       0x8048568
      initialized data (edata)   0x804a01c
      uninitialized data (end)   0x804a024
  ```

**Program source**

```
#include <stdio.h>
#include <stdlib.h>

extern char etext, edata, end; /* The symbols must have some type,
                                   or "gcc -Wall" complains */

int
main(int argc, char *argv[])
{
    printf("First address past:\n");
    printf("    program text (etext)      %10p\n", &etext);
    printf("    initialized data (edata)  %10p\n", &edata);
    printf("    uninitialized data (end)  %10p\n", &end);

   exit(EXIT_SUCCESS);
}
```

## See Also

**[objdump](https://linux.die.net/man/1/objdump)** (1), **[readelf](https://linux.die.net/man/1/readelf)** (1), **[sbrk](https://linux.die.net/man/2/sbrk)** (2), **[elf](https://linux.die.net/man/5/elf)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CAIG5wVQCas61Ot7ds8IPpsWV-Q3q-9uEhwHhx4j1qRWhpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTVAU_QDr5Alupa1ntGOYMJjhrCiEnMwj9hFXDiR1X3cJc8iiyc76CLwb7d7uYFtGWroFTm58MZe1s0z818waiUV-Foks_CmEt96iRTdf44LVD5FwjgHC0RI59_oaCQ6PvqiMJeHiqxilfBIBD7N0f9gkTPwiekBEREJBeCKia_O8yvd2szd4rDlOMx_1VFXrIXC11m8ifyplEOChShyGfAK_g3uWGeA1ae0ueytgjJ1pPZ961OS1r31snW8IPq4LYIN_0qjfV6fbM7y5tQCJwpUiuqlyWIUcAEo9ac2cgFiAWag92TV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMmBsY6hspQDsQlWqbjMGQa7mIAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCKqfso6hspQDFd7uTAIdpmIl3_ANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjkyNDY0NDU2NDRQBroXAjgBqhgXCQAAAACAO_lAEgo5MjQ2NDQ1NjQ0GAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIjpqyjqGylAMV3u5MAh2mYiXfEAEYASAAEgKXofD_BwE&num=1&cid=CAQS5QEABaugfdUlPNiVCTg7InkK4ozNgQz60jTJaeNB8bxuSeyWxgo_EhpNvbdXJ9N0STkvLBSXAOkGOfV4DfPu5-WBe_cvuk9wZNik5ti4ZXnVvdYLW3ARqwxorkUxeR3OvO9dY6QbGhE5xd3q6xmgHM7pSWDQmmH_PCIF1adQ60v5E-EzAGn7NkaDGMmOxTWzym99nB1QW5IRe6fJOP2z38eUELUOvFLQuRaviK__aJHAdnwgtG-3NWoJO6x4NHvmfz66LNE-DYR5Rpwmy-u8Z_x1lSPKK8c3kDe_ckKYmuvZwjI0UY5zGAE&sig=AOD64_31Y-ZWXgP6t-p9cBXrCmFbSGus7w&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMIjpqyjqGylAMV3u5MAh2mYiXfEAEYASAAEgKXofD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUujgQtf9Zlbc_R9UdK3mjdyVyCk4YrrAL1MNEkKqCuEPR6h1tvdVuwrSL84yB0UyJQE8E15pkrnfthAHaf46nuiczEwrt35vtDaYpgMM0z8ky2r0l10Xob1yg-7uuyRCYnIl9sutpKqyS0_6YnN1LG8HbJY9ecPeNSKkK9lFLhILuNlBFuTZHIFQKtErPx5RiZxZtHEt249cVqeSJIJYdtFeP8AQnPiFIreqxdrdQmoI8tQGwuai1h5yAUkZh4aXKJLHpgVGn94IVtHN6HmKVxEHKUFMHc17dYwgN0HP-lvsukJ1bVdiegZ3dRR8RSIaYKT3KJqvkp7Fa_k40jgpHzuebMPqUmCVZ6xt7wn-f3ed-9wST4J2xQgWyc9FtUG3eKnqHvRz1yedpKGHV0b5MmvLAloxcITCu56eEQAuxlLazOnXEQ1DAzgxaN-AV3-lzLWmtyF5me2oQ_FywP3vYRXWyE940sI28vsYOC3ctsFGHxtIU2HBfk-D-g_DMaXjrPdNAZJPS4k2W2h53I4Xusonquf000Wt3dpIk7GYb5KIcNqSt4Or3yE6EEcVAMrczc8ENWjSUYn6cmTYFoLJil8rG2rfu6-NwU0Qpa87rYnbAlWm2Pyvegu518G4RpEnevZGsR2xYDU-i2GtvGDC75l72M9cCgBD1ejS-ehyIrWXBLIR988Q-t8-muMxPiRJjWGzwtAawx-6l4KKuwr99Spf62rggrBxAVNWrlAKHXPBVuxLVCcAfnlX3xNTu38NrIlMhGkMYscZf7gUO1q6cbCZWgM9p3NehKF-mXQCbi-lQQbFuk7567MdQjdJAFV0OE3w6XoNWRVgTET63hFxHW5IV_dvTByrSqJgEqrBtDQBDzCXpZy1JA1EG_y7fghD83wI7t_NKoO_ZDNoJMYXMb1M2Y5Ue_ywEeb1l4kfeuDpaebj_XV9P5SKxi3L0JI_c9jfXAjVKUgyXHrfXDqDskmxD4Yo27OPdRCZOCerftNFS0MmW4b5SUJ52Rr8sL0JKJMvelsiD7_xHrpmL7nm1Yf0BvUTI5jD4Eioyuz1RoFYCAifxYbBEWJXSgBwRXkC6ODjHJrsNBdPIhLCDHWF_voIlPRB1_1krXA08bVFsmRN9Fop8mrLZ2qGyTGCZQRpM6gbKG0pnmVyRO2GUPhWEpy4MT66SrHZtTXXzVZVEuZC51oUVVmfK7rXzS5ZRhkNTfnFmt-pVyKvFtBkLbBesctwrIxgSzsrT_HVW1THR26bVfWyw8eNl-sDbYaBG036zHSTPdMwMH5hWGcPwK00CET8j4jYspcmh76B4uDNlKAgIYtsZj1fjnsTXGs70JbXyI2hc4rU1mXdIwmMv5mQy17I27XfwLXwCQQp8VjXaQ2Yxy66Kb1CINkRwxqER17M3LuU6-eF_G9jfGi16T7M71rUdi2fBsXm7B-h_f8A06snxWNNN_EIkmmRn4SBKpqxefppRhUyUISuz782pB5WGzMBQhIrH5zTmbdWLvblb2aHMirV-vUR3jFCledw6NBtPX5sSaLi2No3WwoeZX4WwhgTQxR8GGQmMQ2HIAccO1yc3r23HyMMLcrC1bpiRF8UwAa6UtuLBHZJQlTNHEwiFRG6PqrxidxZnaj1o7WKgKCndIuVpaREU4CO9kjmyuak5WCc0L-B8xHawD1oyGQ9HyWy1USyKZaAYsD0GMxuFjYgO6vS-MXEcIAXzC9NZgRWz5KgYgwckdkXZ2yT5jwaKcqz2mTPYn0XhA61cwGa6XFWJy9dipVJPRXlu4cMfATwu4EgrhosaHXlXWjWzPWGBo5w1Ejci39uUbS8qE4V5VyTJ9Z4mlmDUXmNMcMZElzmAuoCl1TQ1LzggnZs3R79qusP5gc0cBi0H__XMOqBjK1dbhNNqLwB-LSuee1EW7i-5_4cNQcH3X_iZefxj_jSI9xyosUT61PkCSylkL8os1moMBOo6m5nG_lpo44EKKh8D4qJtoMQKCZA8vCaBNVKXQh9nKpZ9DkrFvyCE3p7eIEGZLZJ4-9vj7B5E9qGoNScBe1T59Piy2cyL4trKHhtMtv8OotRttFZSE_MiDYNEi1nMst2RkYqgUSt6IKtb3zTDnMIDA4qyVYzSgJ6rOPHRo9MM48Gc87AjZJVTfsYIPoRkUPC9g0oTYqRFD7OV5mAQIV0Atjn9EOdW6YPaL4Io3LFfCBg9Sg_iuWKw6xWnvO6FykDm6dg6QWoNKw1LsBloNRTjszg1QQQxwXaQEzeCanoU20HEc8xY35N4ZKEmyNfbLz5NpsKha_FbPRCWZqPwiwEGJsvFPPah414Ro9prOAvQW8y_MsInSYHqQAnCuS_8rSzWxOquYMeWgTbIMgrpvrNugito70ZG2DrpgXuukVaF44B_Git0r5UUnYdmmgQ8Z3IdDl2zxL0Cz22vw6o9MT9Vk1HMgDkiVf16Y4bbAub47wgFTMw8KhJKHjCos9UeimqujOTlmokWiRUsFCNFnbFOUN7nomJ4r2QWca74W7BCfIWLrGgFadLS9Q3tMSMddXqs_9Jki6xwOVzdfKuAGP_0TKoyUfODdmSRdNTJ6BYnA3PJQKg7nFGrSa6wtvG0hH8XJ9O5dJs1wmCedoaF9JA2STY_Ni3AfLKmdVk7IvQ-YWt4QqUqAAfGYhH6SNPOlgs7wc2d8lrh092uoipuRQlNcDviaJSGi6SNhrLO8SZKgPtZuxhb56yUa7w&opi=122715837)