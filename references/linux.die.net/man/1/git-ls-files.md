---
title: "git-ls-files(1): files in index/working tree - Linux man page"
source: "https://linux.die.net/man/1/git-ls-files"
---

# git-ls-files(1) - Linux man page

## Name

git-ls-files - Show information about files in the index and the working tree

## Synopsis

```
git ls-files  [-z] [-t] [-v]
                (--[cached|deleted|others|ignored|stage|unmerged|killed|modified])\*
                (-[c|d|o|i|s|u|k|m])\*
                [-x <pattern>|--exclude=<pattern>]
                [-X <file>|--exclude-from=<file>]
                [--exclude-per-directory=<file>]
                [--exclude-standard]
                [--error-unmatch] [--with-tree=<tree-ish>]
                [--full-name] [--abbrev] [--] [<file>]\*
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C0-18UKgBao_GLJWZjeYPiKyIuAGSs-f6hgHo27LC7BWeqaPXgyoQASCHifUBYJ2h34HYBaAB9oHCtSjIAQGoAwHIA8sEqgTjAU_QgQ93tORe8r-irxlO8VOokgrLVzG3rlFsZJUsC0jsEzD6S3VMhyX4X4vVNkjUK7juvRblUECtVpSX03awT0WfW5Moll80tb9flqCunyVZJhbn098lvKHBUwZ_9PojdygVPNCavURjfLoroakgqMEisuaioeX40yU3swIpAu9UmxTnmswpTNfYdKsps5Uw65c0mpc49_sTU1Z8yh05nPi45qIHGfBN7-_hQ6yd4h4MAjlXuya_0Q1O0CiPkmBwQAY8RDqaMhPN0g9tlJ-tKTpca3kLOjOyMFtit0kZxiSCiuI7wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8I-m1PywlAOxCVZ0Dz651jongAoBmAsByAsBqg0CQ07IDQHqDRMIiLGn1PywlAMVlUzDBh0IFgIX8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAcQxFBEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE&num=1&cid=CAQS5AEABaugfSPgBuVGPYrmHrPlN92GKjV3Y-wiPaFwQIhjW7utj2YduroPXF5axt0_PHSMcOTDZzFKLc2k0Lk-vgZESeWVodFMJhUQmT5Nabdex5qhpgKP887D19sxprTg03kOu9lvN1wnuH76Zj9_pjLIbPVzL0tOaLq_hbSl6hmKgJH0tYPyKucWV4sZNMvK7h8fcMtx8xs2Th6B_P5Mz8aGUnGerhV7rB1qfixTL5a2TmcR8XG_GKqVyt1k3lOj8wsiSE5qDz0GLNVW7RT02DpgsMBve73qILaYw89C9AesChDeJ7oYAQ&sig=AOD64_0vv3Y5yLlepOXF5WNrIuyT_MWqAw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE)[No waiting 5+ days to withdraw. No  
scaling plan. No delayed support. Paid  
day-1 in PRO.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C0-18UKgBao_GLJWZjeYPiKyIuAGSs-f6hgHo27LC7BWeqaPXgyoQASCHifUBYJ2h34HYBaAB9oHCtSjIAQGoAwHIA8sEqgTjAU_QgQ93tORe8r-irxlO8VOokgrLVzG3rlFsZJUsC0jsEzD6S3VMhyX4X4vVNkjUK7juvRblUECtVpSX03awT0WfW5Moll80tb9flqCunyVZJhbn098lvKHBUwZ_9PojdygVPNCavURjfLoroakgqMEisuaioeX40yU3swIpAu9UmxTnmswpTNfYdKsps5Uw65c0mpc49_sTU1Z8yh05nPi45qIHGfBN7-_hQ6yd4h4MAjlXuya_0Q1O0CiPkmBwQAY8RDqaMhPN0g9tlJ-tKTpca3kLOjOyMFtit0kZxiSCiuI7wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8I-m1PywlAOxCVZ0Dz651jongAoBmAsByAsBqg0CQ07IDQHqDRMIiLGn1PywlAMVlUzDBh0IFgIX8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAcQxFBEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE&num=1&cid=CAQS5AEABaugfSPgBuVGPYrmHrPlN92GKjV3Y-wiPaFwQIhjW7utj2YduroPXF5axt0_PHSMcOTDZzFKLc2k0Lk-vgZESeWVodFMJhUQmT5Nabdex5qhpgKP887D19sxprTg03kOu9lvN1wnuH76Zj9_pjLIbPVzL0tOaLq_hbSl6hmKgJH0tYPyKucWV4sZNMvK7h8fcMtx8xs2Th6B_P5Mz8aGUnGerhV7rB1qfixTL5a2TmcR8XG_GKqVyt1k3lOj8wsiSE5qDz0GLNVW7RT02DpgsMBve73qILaYw89C9AesChDeJ7oYAQ&sig=AOD64_0vv3Y5yLlepOXF5WNrIuyT_MWqAw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C0-18UKgBao_GLJWZjeYPiKyIuAGSs-f6hgHo27LC7BWeqaPXgyoQASCHifUBYJ2h34HYBaAB9oHCtSjIAQGoAwHIA8sEqgTjAU_QgQ93tORe8r-irxlO8VOokgrLVzG3rlFsZJUsC0jsEzD6S3VMhyX4X4vVNkjUK7juvRblUECtVpSX03awT0WfW5Moll80tb9flqCunyVZJhbn098lvKHBUwZ_9PojdygVPNCavURjfLoroakgqMEisuaioeX40yU3swIpAu9UmxTnmswpTNfYdKsps5Uw65c0mpc49_sTU1Z8yh05nPi45qIHGfBN7-_hQ6yd4h4MAjlXuya_0Q1O0CiPkmBwQAY8RDqaMhPN0g9tlJ-tKTpca3kLOjOyMFtit0kZxiSCiuI7wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8I-m1PywlAOxCVZ0Dz651jongAoBmAsByAsBqg0CQ07IDQHqDRMIiLGn1PywlAMVlUzDBh0IFgIX8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAcQxFBEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE&num=1&cid=CAQS5AEABaugfSPgBuVGPYrmHrPlN92GKjV3Y-wiPaFwQIhjW7utj2YduroPXF5axt0_PHSMcOTDZzFKLc2k0Lk-vgZESeWVodFMJhUQmT5Nabdex5qhpgKP887D19sxprTg03kOu9lvN1wnuH76Zj9_pjLIbPVzL0tOaLq_hbSl6hmKgJH0tYPyKucWV4sZNMvK7h8fcMtx8xs2Th6B_P5Mz8aGUnGerhV7rB1qfixTL5a2TmcR8XG_GKqVyt1k3lOj8wsiSE5qDz0GLNVW7RT02DpgsMBve73qILaYw89C9AesChDeJ7oYAQ&sig=AOD64_0vv3Y5yLlepOXF5WNrIuyT_MWqAw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C0-18UKgBao_GLJWZjeYPiKyIuAGSs-f6hgHo27LC7BWeqaPXgyoQASCHifUBYJ2h34HYBaAB9oHCtSjIAQGoAwHIA8sEqgTjAU_QgQ93tORe8r-irxlO8VOokgrLVzG3rlFsZJUsC0jsEzD6S3VMhyX4X4vVNkjUK7juvRblUECtVpSX03awT0WfW5Moll80tb9flqCunyVZJhbn098lvKHBUwZ_9PojdygVPNCavURjfLoroakgqMEisuaioeX40yU3swIpAu9UmxTnmswpTNfYdKsps5Uw65c0mpc49_sTU1Z8yh05nPi45qIHGfBN7-_hQ6yd4h4MAjlXuya_0Q1O0CiPkmBwQAY8RDqaMhPN0g9tlJ-tKTpca3kLOjOyMFtit0kZxiSCiuI7wATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8I-m1PywlAOxCVZ0Dz651jongAoBmAsByAsBqg0CQ07IDQHqDRMIiLGn1PywlAMVlUzDBh0IFgIX8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAcQxFBEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE&num=1&cid=CAQS5AEABaugfSPgBuVGPYrmHrPlN92GKjV3Y-wiPaFwQIhjW7utj2YduroPXF5axt0_PHSMcOTDZzFKLc2k0Lk-vgZESeWVodFMJhUQmT5Nabdex5qhpgKP887D19sxprTg03kOu9lvN1wnuH76Zj9_pjLIbPVzL0tOaLq_hbSl6hmKgJH0tYPyKucWV4sZNMvK7h8fcMtx8xs2Th6B_P5Mz8aGUnGerhV7rB1qfixTL5a2TmcR8XG_GKqVyt1k3lOj8wsiSE5qDz0GLNVW7RT02DpgsMBve73qILaYw89C9AesChDeJ7oYAQ&sig=AOD64_0vv3Y5yLlepOXF5WNrIuyT_MWqAw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMIj66n1PywlAMVlUzDBh0IFgIXEAEYASAAEgKfzfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVSBIW-wMlUeu3T_si1YsVF2iOc5lja4JClSL4TT6LFAP3S0NLnMvPoydDJg0Ho38mhiFJNZRigH3-2wss2pEv6gaqK8aobN8VyNlzTN0W-GDyyijcZhbiHrSiSAeeYJX1dzpK-izBNS4h-D6szG711WfotQC555c99zf-FGsqwBs1CYB_GPO-BQbVeRNnrPh4jhG4RjHuT7koLSKHuQJkwkxcBtD-e03oe4GgSip530msmM6c5zA0fodZ_ub1Ub5QJfYSvlFYB6kn1m_GzfRR0kF8xUy7w41cTYnr-FiBPSkRGAGeJKIlCpL1GQEWx_w8A8YL0b8H3aw3y7ipedCqCqWXL_MO5eKEGcvkyZJQIzOhRoi7bvm_d_imw2Lp_B_LNy3HOnHLnT5g5nIfytTkwnthVYI2ojKcUobPxxsf27kdYW6dqFJK5Ee98LnP-yx2Lop9kzL74VwPzgbWAKbJ0hTMjavVkROSwt8Hv7ZtyLd3-pcE9deHhKnQxNJFbKZ35AdrSxogxJHOMGG25UiKmmE8R41WkY68ocjsZg3oaglfVMOmMBkiqBqaNx0QviTUu2gshJr2EQPhI8cMuF9tCs6ON5tULDmxrojWSEeDeddQrSyb_xIhaYOGJCfckRLnyKaQo81Wveg0Ci_UgN5TAjeZZVmD45llckb1F0RgGYzRZCmonHZHeNYukcPOKrOGYmOq7HzoqmtKHnwXm_yqNGcZkzH9tf2n8mGBahajkTGcrKCW9E_J-TAMSbRBjRPRQQFHDQy7Tnsnl5aWaG4sEsKjd14AZMdfMJn7KiOZ-Hcs0DROrWxF1MG-C33xiMsj37ReMRCcnr1tkFOfr5eJ3P-TPTnZXxZoUUDhoX8-h0wsYmAhLJhdC979Lq45dow8BRhQxBGgPUcjBYCyuQ2lALla35O2QikQND6yJd9qMV3rzxc8AaAO-dhmq5j-f2BhfEe91BWgRkbpz6iVJLwkJGLUyXQP3BQh7bTxEUYyP7CqETNiEMvxhe2cFIz2iiEMeyFUd_EQZX79PAXgA4ajH-01ArWgK1-eMlbe6Add-emdNa3gQWy5Jy0hpzzIZTHzSh3dfEDgy7YDDt9yfb_vCK5eS9Lt4hDqsurrsrMZRI8jchXLYvg91qIZhgfOaHyEToun_X_IM5S6FhSIageD3NLklG3_YA5P7BOt78P2z9ay8nRHWwXA_5dc97LWMm1jJIVaofw3zZ-PO2lO5svsKwOnNMN0H8IP7PVOdYR9dUxI4wRe79INdDQvHLyHyRRSkfr10PXd7d1_8EPjSroo1On2tiiGD5kvpsAT93EFl2yDk1DuraoPIbE_di9ft3J3CBwva1-rgQxtTYi47SdCVOOyIYOOil5qKLKlSvpBxBTbFb4l_NGkstTIr1DvfUPfqaYuERZZ_jXKmvIAyvInL9O7z87GMMPJEsRvgGoyi5N3-C7nC78nGJuHyT_dfltHbfPRMpweEiqiQE39w9oPVDo0KOexpxZcRfOWLrkI4-qasXjKDUgyc1DljnFB_KG5X9OgvMFSngSgzRj_rpQei2bqTfKQdxJFikSMg7Hwk7YAuf7uZIEQ2kwZWLul2-_F0r8AzSqz_2HlUl-wvg8Fdz19puC7R7mfoCwnlUZFohkZEyAZC2CyXzw-B1I-pWDcTiklH2vbHMqmQzityT0sXPwFH5VBetHP1MaWe5oa_JiGtZ7ieeBfefp6al1qc-qk_m9Uz1fLx7z_phtBTnkhCvYwQXlacVdoQ3BypUjjOZyHQPINVCOWEEY9R_sFFDapY9K22YMPFctZIi_Hp2b-KH5_DEHpS9Q_Io3FWGnkDInteZG96wwpr8-osslMtcDcGyYd-tUCAkGgYl7biqoHys-vzK-7Sx8tjqv7p67v3VIaut8lw-8QWlp0OrW0_8r3ZrA5s68DobmEZ0umZ7YeA1f5Esa8V_G1jv0vCFJEE9wHhBVWRBLzddfiq2nhwJbLzMQcYJ_I1dFLVNTHZo2hmB8N1_dQTDUqG0tRFUTE4zLc0_zNRByQUEyjGrBhGWg8x-7b59Uuykc6J5LSI6owV9ZrrDzrG0c6fHovwdrtcWEi_UK-vLv0NrgLIsnLNp1gm1SP5U1VLxRmDwhAQa2l-0HTutJuyOrXUlxstfFzP2VsmQ5FBvjXVUxZb5i7Yeqr2-zBWU9XEDspHBpDboE-BsWg_qDHllVlZeJAmGCyQrYpIOw3arxWas9v-B_s7zdf0YYBbPKRFU1mpeaoGCI1oDLZcPd7zsc54LsuTgqGKaaSmuRnWDbQuMGPMUetDI5ZGxQZwmkDCpPjKzQ-wSNuF0J43JIINKygWLYCvZR3vZK0wOEu8t-66VVyC5hQjPUasUP46FvqaWMMD_ELUmZq2S1w81PH8hU6QFl9nG8RJULxX9KUHI4t_AGDe_JHLiC9s7HZ5_lDppt3cK6xemfg8LV5C-FolibfZtMhrBwvEFyHV09uWIYanapLzNmEbupTIoRloTX2VMX4MBo--2qu0eUq99J4WD_JmNM7gms-1qAPaCzspV6TfiUsO6XWRHDWGjM3b4sqyO-TZYPYh7yRKH042VYQCeQsC5qaW8H4d67DbJ8pDgIoLh7BbAaUbU4WXfs480OrykRrpfCDSfcm8LCl4Pi5alZinBqpoeAm-cZvGLDMHSpmFmrCiGVr6bfcykBI0zIYB6TCr-XKg0fV0gnwSj-WIuN-FJ-oJtJ-tAPt2cW1STUWdBu8S3JeVhVHpYkPrBtdHb58P5IJOEu19xJj8weIC0jzQXqYSxaXhE4D6HTo2HNu8W3SCaN0&opi=122715837)

This merges the file listing in the directory cache index with the actual working directory list, and shows different combinations of the two.

One or more of the options below may be used to determine the files shown:

## Options

-c, --cached

: Show cached files in the output (default)

-d, --deleted
: Show deleted files in the output

-m, --modified
: Show modified files in the output

-o, --others
: Show other (i.e. untracked) files in the output

-i, --ignored
: Show only ignored files in the output. When showing files in the index, print only those matched by an exclude pattern. When showing "other" files, show only those matched by an exclude pattern.

-s, --stage
: Show staged contents' object name, mode bits and stage number in the output.

--directory
: If a whole directory is classified as "other", show just its name (with a trailing slash) and not its whole contents.

--no-empty-directory
: Do not list empty directories. Has no effect without --directory.

-u, --unmerged
: Show unmerged files in the output (forces --stage)

-k, --killed
: Show files on the filesystem that need to be removed due to file/directory conflicts for checkout-index to succeed.

-z
: \0 line termination on output.

-x <pattern>, --exclude=<pattern>
: Skips files matching pattern. Note that pattern is a shell wildcard pattern.

-X <file>, --exclude-from=<file>
: exclude patterns are read from <file>; 1 per line.

--exclude-per-directory=<file>
: read additional exclude patterns that apply only to the directory and its subdirectories in <file>.

--exclude-standard
: Add the standard git exclusions: .git/info/exclude, .gitignore in each directory, and the user's global exclusion file.

--error-unmatch
: If any <file> does not appear in the index, treat this as an error (return 1).

--with-tree=<tree-ish>
: When using --error-unmatch to expand the user supplied <file> (i.e. path pattern) arguments to paths, pretend that paths which were removed in the index since the named <tree-ish> are still present. Using this option with -s or -u options does not make any sense.

-t
: Identify the file status with the following tags (followed by a space) at the start of each line:

H
: cached

S
: skip-worktree

M
: unmerged

R
: removed/deleted

C
: modified/changed

K
: to be killed

?
: other

-v
: Similar to -t, but use lowercase letters for files that are marked as *assume unchanged* (see **[git-update-index](https://linux.die.net/man/1/git-update-index)** (1)).

--full-name
: When run from a subdirectory, the command usually outputs paths relative to the current directory. This option forces paths to be output relative to the project top directory.

--abbrev[=<n>]
: Instead of showing the full 40-byte hexadecimal object lines, show only a partial prefix. Non default number of digits can be specified with --abbrev=<n>.

--
: Do not interpret any more arguments as options.

<file>
: Files to show. If no files are given all files which match the other specified criteria are shown.

## Output

*git ls-files* just outputs the filenames unless *--stage* is specified in which case it outputs:

: 
  ```
  [<tag> ]<mode> <object> <stage> <file>
  ```

*git ls-files --unmerged* and *git ls-files --stage* can be used to examine detailed information on unmerged paths.

For an unmerged path, instead of recording a single mode/SHA1 pair, the index records up to three such pairs; one from tree O in stage 1, A in stage 2, and B in stage 3. This information can be used by the user (or the porcelain) to see what should eventually be recorded at the path. (see **[git-read-tree](https://linux.die.net/man/1/git-read-tree)** (1) for more information on state)

When -z option is not used, TAB, LF, and backslash characters in pathnames are represented as \t, \n, and \\, respectively.

## Exclude Patterns

*git ls-files* can use a list of "exclude patterns" when traversing the directory tree and finding files to show when the flags --others or --ignored are specified. **[gitignore](https://linux.die.net/man/5/gitignore)** (5) specifies the format of exclude patterns.

These exclude patterns come from these places, in order:

: 1. The command line flag --exclude=<pattern> specifies a single pattern. Patterns are ordered in the same order they appear in the command line.
: 2. The command line flag --exclude-from=<file> specifies a file containing a list of patterns. Patterns are ordered in the same order they appear in the file.
: 3. command line flag --exclude-per-directory=<name> specifies a name of the file in each directory *git ls-files* examines, normally .gitignore. Files in deeper directories take precedence. Patterns are ordered in the same order they appear in the files.

A pattern specified on the command line with --exclude or read from the file specified with --exclude-from is relative to the top of the directory tree. A pattern read from a file specified by --exclude-per-directory is relative to the directory that the pattern file appears in.

## See Also

**[git-read-tree](https://linux.die.net/man/1/git-read-tree)** (1), **[gitignore](https://linux.die.net/man/5/gitignore)** (5)

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by David Greaves, Junio C Hamano, Josh Triplett, and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

## Referenced By

**[git-merge](https://linux.die.net/man/1/git-merge)** (1)