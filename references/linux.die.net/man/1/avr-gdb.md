---
title: "avr-gdb(1): GNU Debugger - Linux man page"
source: "https://linux.die.net/man/1/avr-gdb"
---

# avr-gdb(1) - Linux man page

## Name

gdb - The GNU Debugger

## Synopsis

**gdb**

[ **-help** ] [ **-nx** ] [ **-q** ] [ **-batch** ] [ **-cd=** *dir* ] [ **-f** ] [ **-b** *bps* ] [ **-tty=** *dev* ] [ **-s** *symfile* ] [ **-e** *prog* ] [ **-se** *prog* ] [ **-c** *core* ] [ **-x** *cmds* ] [ **-d** *dir* ] [ *prog* [ *core* | *procID]]*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwN6g6n4Batm5JZKdjeYPjv_MsASepKr8hgGYu4eh8xO_h6TrlQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_QpxP1G6IFfEhNzlhLJNfFW8xrE-4qiuPJDLJYj_2CjfNP3TJ6GmVi7kM5juimLyk9K0TLMwu0YBlERXKYPFQV0tb-UqN333rcSooNw_Xq2iJU0p243U-_KrPx3onlE0vl66LQH1P71LVGRP13haCi68ib1P7ibdI9wL1mLdDGQ8tnEADT8LN18t3joqs5MVna7m1UVNFbGZxf5WNhFHNg8ErrAi8AIodIfzq2vRDdR1VKrzKmjuqgdz38g_lm-933dRdAdlhMQdgcAz1iBLJx8l7_-6ITKYzVcIAVgnlqwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliiwdyW1bCUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwiv3d2W1bCUAxWSTsMGHY4_E0bwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgEL3QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE&num=1&cid=CAQS5AEABaugfY-XLB-lLicc8fGGBV0ah4QU180Bu7i3pFPQrwHy1aULp_69mCcFyEvmujdotZby2EPwDYh689Lb-Sngs0486JZsWTcTNBqWBXN_0x80PnZz_5irRc3A-lSi4Ov3awZ9hi_bQFAZj_qmRxLFNESwpGNglFeMeyoDYHE96AD8lFUTsj1ClT_VfemUH-sm8vSCiUOpiBayyEnMfwxzZqezmGUBLp_BHVt6ipSIyqD-6RCjzzHpyMN__cG_uAn1YcXFwgbxXpFI2F9RwwbusZ8wmDVAfkZOJpCtKMBuPpdkm9oYAQ&sig=AOD64_19FikWmtuJOwZLLJoA0V5OHPARXg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE)[香港、美国、日本、国内云服务器，  
裸金属，机柜租赁，一站式选择您所  
需要的产品。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwN6g6n4Batm5JZKdjeYPjv_MsASepKr8hgGYu4eh8xO_h6TrlQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_QpxP1G6IFfEhNzlhLJNfFW8xrE-4qiuPJDLJYj_2CjfNP3TJ6GmVi7kM5juimLyk9K0TLMwu0YBlERXKYPFQV0tb-UqN333rcSooNw_Xq2iJU0p243U-_KrPx3onlE0vl66LQH1P71LVGRP13haCi68ib1P7ibdI9wL1mLdDGQ8tnEADT8LN18t3joqs5MVna7m1UVNFbGZxf5WNhFHNg8ErrAi8AIodIfzq2vRDdR1VKrzKmjuqgdz38g_lm-933dRdAdlhMQdgcAz1iBLJx8l7_-6ITKYzVcIAVgnlqwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliiwdyW1bCUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwiv3d2W1bCUAxWSTsMGHY4_E0bwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgEL3QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE&num=1&cid=CAQS5AEABaugfY-XLB-lLicc8fGGBV0ah4QU180Bu7i3pFPQrwHy1aULp_69mCcFyEvmujdotZby2EPwDYh689Lb-Sngs0486JZsWTcTNBqWBXN_0x80PnZz_5irRc3A-lSi4Ov3awZ9hi_bQFAZj_qmRxLFNESwpGNglFeMeyoDYHE96AD8lFUTsj1ClT_VfemUH-sm8vSCiUOpiBayyEnMfwxzZqezmGUBLp_BHVt6ipSIyqD-6RCjzzHpyMN__cG_uAn1YcXFwgbxXpFI2F9RwwbusZ8wmDVAfkZOJpCtKMBuPpdkm9oYAQ&sig=AOD64_19FikWmtuJOwZLLJoA0V5OHPARXg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwN6g6n4Batm5JZKdjeYPjv_MsASepKr8hgGYu4eh8xO_h6TrlQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_QpxP1G6IFfEhNzlhLJNfFW8xrE-4qiuPJDLJYj_2CjfNP3TJ6GmVi7kM5juimLyk9K0TLMwu0YBlERXKYPFQV0tb-UqN333rcSooNw_Xq2iJU0p243U-_KrPx3onlE0vl66LQH1P71LVGRP13haCi68ib1P7ibdI9wL1mLdDGQ8tnEADT8LN18t3joqs5MVna7m1UVNFbGZxf5WNhFHNg8ErrAi8AIodIfzq2vRDdR1VKrzKmjuqgdz38g_lm-933dRdAdlhMQdgcAz1iBLJx8l7_-6ITKYzVcIAVgnlqwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliiwdyW1bCUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwiv3d2W1bCUAxWSTsMGHY4_E0bwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgEL3QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE&num=1&cid=CAQS5AEABaugfY-XLB-lLicc8fGGBV0ah4QU180Bu7i3pFPQrwHy1aULp_69mCcFyEvmujdotZby2EPwDYh689Lb-Sngs0486JZsWTcTNBqWBXN_0x80PnZz_5irRc3A-lSi4Ov3awZ9hi_bQFAZj_qmRxLFNESwpGNglFeMeyoDYHE96AD8lFUTsj1ClT_VfemUH-sm8vSCiUOpiBayyEnMfwxzZqezmGUBLp_BHVt6ipSIyqD-6RCjzzHpyMN__cG_uAn1YcXFwgbxXpFI2F9RwwbusZ8wmDVAfkZOJpCtKMBuPpdkm9oYAQ&sig=AOD64_19FikWmtuJOwZLLJoA0V5OHPARXg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwN6g6n4Batm5JZKdjeYPjv_MsASepKr8hgGYu4eh8xO_h6TrlQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTgAU_QpxP1G6IFfEhNzlhLJNfFW8xrE-4qiuPJDLJYj_2CjfNP3TJ6GmVi7kM5juimLyk9K0TLMwu0YBlERXKYPFQV0tb-UqN333rcSooNw_Xq2iJU0p243U-_KrPx3onlE0vl66LQH1P71LVGRP13haCi68ib1P7ibdI9wL1mLdDGQ8tnEADT8LN18t3joqs5MVna7m1UVNFbGZxf5WNhFHNg8ErrAi8AIodIfzq2vRDdR1VKrzKmjuqgdz38g_lm-933dRdAdlhMQdgcAz1iBLJx8l7_-6ITKYzVcIAVgnlqwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliiwdyW1bCUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwiv3d2W1bCUAxWSTsMGHY4_E0bwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgEL3QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE&num=1&cid=CAQS5AEABaugfY-XLB-lLicc8fGGBV0ah4QU180Bu7i3pFPQrwHy1aULp_69mCcFyEvmujdotZby2EPwDYh689Lb-Sngs0486JZsWTcTNBqWBXN_0x80PnZz_5irRc3A-lSi4Ov3awZ9hi_bQFAZj_qmRxLFNESwpGNglFeMeyoDYHE96AD8lFUTsj1ClT_VfemUH-sm8vSCiUOpiBayyEnMfwxzZqezmGUBLp_BHVt6ipSIyqD-6RCjzzHpyMN__cG_uAn1YcXFwgbxXpFI2F9RwwbusZ8wmDVAfkZOJpCtKMBuPpdkm9oYAQ&sig=AOD64_19FikWmtuJOwZLLJoA0V5OHPARXg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI2dbdltWwlAMVkk7DBh2OPxNGEAEYASAAEgJS2vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW0e5NmZQgIuIEbwuggcZrwTPT_T_274kRY0Q4rEAcuVTT7I6tRMpzi2WJ6XXfT8b12tw4NW2xQdo1TTmb4CLtP8-xtkduK7sO0oN4kbb1e8isa8nXqQwEdn8B6yefEDi7rOwmRgXCMlq4Ng2o8a_mGNWPJOh1rSfdrYwIIlFolRFRMxDio8VazYu_5kAX4wMGQi1xLN19TeYd0xgtfyxi7NJGK1sZ0aNTMgKj9aNjmt712_cvy0AoB4gp4tYM2d38GJNYlSIM9bLzbM3k-M8n-pCU_PApJz96Dsn5sCJ-gV62lZw2LVF3guKGCvxRBAVyWYGpRFYmFSc6FPHXAZ4_0-eNzUfuVw7NoZWX12lbQr12ynwvXtaTRX6qnShg38pPZnNy7jdaYyjo4OqHAiZA3RQ6LG3s6Mxg6V5NADnmHVwWfpxG2CX2PFiEIfbFgpRa9HGulf62F8EQhsJOgQcE1YSipUY9are7Om6CQG4rU4QWb7prKYMNRg4o7AB1sgzi70G1sZuNrnPZ0hDZhvDtNYnPyN037uXHAY4XBb2W3T1fIqhuYYBMXA0Gzw_ljvtZ3Fa0tXLIEfPFFnmhGycQppYhCAUlX9eTvKUnIDbkD2TMob0xpEAI_SgfbxxKGQh4XlA5BgORuFdEW5yf-MQ62zWx5M1y-LO8kSRVBwGDkIZeqoxypGYRJK8wOcDlQxaI_a-aIkrDQ3prc0BFAvxaYedN5wRDX8Na6dBzirzDkiTxG_isoloNgM-6G_1gmj6zDrJkVOuImgXU_W5VVK4d0F9TSST6iaoS8eEgOiYrzvdGdmqSf61nndElGuR5roXhmhNbg4iBZ6ZvUdaLnxMoPFix8-g9YrxIwF5LEl2K4hEH-3aY_gPaBDj67C095Rncm9SoP02PuMWwR9USEm19J3EyQGKKsATK-Q2HdXd_ZF6a8ylZMVzriyYRo_UulWprZAHgNrjoSKBV8IbtRIlsTvKL0N4FF6oxxEqIIO8TrjXtIdSqb3z6ztfNtzA8dKk37HiA6BLTNWvOySU1LZBilB02Y19kFNkfwD3G49zfbJPPEGq4gCA0ixasNvbgwayMsmk3TURVQdek2EDThcuxCWYmBXlNEmQgXLFO5yFTF1f_G4WdGNvRPcWHLpCi70J10NsW4RBktFw50P2hkVDhDTprb7rME60qW7MoZrNwp3FPFSlba78nfSXmgF2QPqNvoiZe8c6Jyc3FJIygPj4wCB4IEKdPdQdo5wukC4p14QZc4w1W1yfoojHSW5ZonL7480Y7iNVvfx1NOP7CgjAXG4f1aq0reAEDiLAeCHTlsSx4JwyfXSkfOggm9c08dMtSp6cyfYwLX1PRS6vMc4zQ_ppYT8bLXHD8sO376dlPcCQsIk_9DAqn1jDt1zs-HbNIbeD91gaLJVrgSvpR5CkhSYa1AUhdYzuYxDZgHP94GjJHQ0icgQWo7mDEaLi1NLaS8UKPWWACuHZd06yX1KCgR1B0iznlk4NwhpI963dwCAQoesQbVodgej-nDJekjiZ89cvZg1PZSdrDib3CgMoF8rcuxZjihk35J5y0vJ_XM4f9IduTp7qfS97vEyacflfIBMBfdD-60R4_Z_5SpDfeCdkFpopXWR8lHktzFzSj_W6rMZjDjJ2_UHY_5NUr6FAuaTV8es46TJsSD7EqPFA2Z6WiC7pADy6b1BJXGJpyoDtZbsMb3CC1UsNUOQPjtfJTvbAX9R89JpKF7sc1dKSWsyVTmGZIACO0hKLN37IloCsXT8hok9YEIF0GEFIyOnZFjx7MlcFonG0kZfHnJ43NVKM8LBjWNxYtLqBPRgKYj27QVK_ICHgd-8h0KiKrARfHurN79wcwJbP_fp8hESVw1caLSvKNnTzbtFPWfCdSCxc9tPeBh0VxwOQLLQl_NRRSCuOpvpCExGO7wNDJLI7vzVDGstxuGMTLgow62PpMYn3Fvmah3d-Bg_H9jOZ00L3z4oRus8uVAAlIXb8tuWQbicJSkAmS2Mb9YmDENdEf8xgKtIU-t7tIt6AnZRo6RjMZeEURtZ_0HhdV6zQtOkJz8tMnuEHJtC6MQy6i0Ikze6r3OsdGmIes5N3ms1zCRfT6cqdMWDCVp2GKDJbajPJwwd9y0C_B9Dx19rUMc5Yii0HfXFgM77TPMQveN2CwD3PpwLJzHMAKvjxT2XHxGUV6eNQ8Pdf2Tu09PgFqw7UKmki5oxaLLcEI1hA_LhOrnENTWrbyLmY9yFJqqbTkbnDgKxBaLDSh1r4720RlZGeXcaFEqcciBZDe2miAPdH-YI2eZ1SJ4jTcsTGImElekrT0ryT2Xs8pmlEiJM-ig9_GUFYvm0uPbsnMnmTBno3TkSHMOwTk8ixALNwL7T-H_gbh-Z4itppe6zGGlxtJ51O3T5YqYGEJtocr7NHT0wmPENpV2xvJ-HrRRuWyAUNWRS5wnfQg2lrKbR8l1a24aYCLyJijqzGmrs_auLYyMSqeOwBhonbrpIuSGlTtm-P5FfolGdeEOHNsgBaZIed_n8XdOz0h9jmaJf1Gs6yeslm5El-nqcok41KzQz31n2NifMWDjeBUW9Fl2XrrWj_6Jf35l6UYHkg0UtHWJTmT6D5dDuc-o8w-ciRcnRu4la9BNmSc-xhqZQPNtqu4ILGx800JQtjHT0GXiON-2bhsSyr9HFMoSMWNIkLw-mqjm6Kdf3rkX4eZfrko4KwfSl3QmFv1KJBtUJ8x9kW-0nCrWCmIKqyBOpsghTAC-LtgB2fbhZg&opi=122715837)

The purpose of a debugger such as GDB is to allow you to see what is going on ''inside'' another program while it executes-or what another program was doing at the moment it crashed.

GDB can do four main kinds of things (plus other things in support of these) to help you catch bugs in the act:

: 
  • Start your program, specifying anything that might affect its behavior.
  
  • Make your program stop on specified conditions.
  
  • Examine what has happened, when your program has stopped.
  
  • Change things in your program, so you can experiment with correcting the effects of one bug and go on to learn about another.

You can use GDB to debug programs written in C, C++, and Modula-2. Fortran support will be added when a GNU Fortran compiler is ready.

GDB is invoked with the shell command **gdb** . Once started, it reads commands from the terminal until you tell it to exit with the GDB command **quit** . You can get online help from **gdb** itself by using the command **help** .

You can run **gdb** with no arguments or options; but the most usual way to start GDB is with one argument or two, specifying an executable program as the argument:

gdb program

You can also start with both an executable program and a core file specified:

gdb program core

You can, instead, specify a process ID as a second argument, if you want to debug a running process:

gdb program 1234

would attach GDB to process **1234** (unless you also have a file named ' **1234** '; GDB does check for a core file first).

Here are some of the most frequently needed GDB commands:
**break** [ *file* **:** ] *function*
: Set a breakpoint at *function* (in *file* ).

**run** [ *arglist* ]
: Start your program (with *arglist* , if specified).

**bt**

Backtrace: display the program stack.
**print** *expr*
: Display the value of an expression.

**c**

Continue running your program (after stopping, e.g. at a breakpoint).

**next**

Execute next program line (after stopping); step *over* any function calls in the line.
**edit** [ *file* **:** ] *function*
: look at the program line where it is presently stopped.

**list** [ *file* **:** ] *function*
: type the text of the program in the vicinity of where it is presently stopped.

**step**

Execute next program line (after stopping); step *into* any function calls in the line.
**help** [ *name* ]
: Show information about GDB command *name* , or general information about using GDB.

**quit**

Exit from GDB.
For full details on GDB, see *Using GDB: A Guide to the GNU Source-Level Debugger* , by Richard M. Stallman and Roland H. Pesch. The same text is available online as the **gdb** entry in the **info** program.

## Options

Any arguments other than options specify an executable file and core file (or process ID); that is, the first argument encountered with no associated option flag is equivalent to a ' **-se** ' option, and the second, if any, is equivalent to a ' **-c** ' option if it's the name of a file. Many options have both long and short forms; both are shown here. The long forms are also recognized if you truncate them, so long as enough of the option is present to be unambiguous. (If you prefer, you can flag option arguments with ' **+** ' rather than ' **-** ', though we illustrate the more usual convention.)

All the options and command line arguments you give are processed in sequential order. The order makes a difference when the ' **-x** ' option is used.

**-help**

**-h**

List all options, with brief explanations.
**-symbols=** *file*
**-s** *file*
: Read symbol table from file *file* .

**-write**

Enable writing into executable and core files.
**-exec=** *file*
**-e** *file*
: Use file *file* as the executable file to execute when appropriate, and for examining pure data in conjunction with a core dump.

**-se=** *file*
: Read symbol table from file *file* and use it as the executable file.

**-core=** *file*
**-c** *file*
: Use file *file* as a core dump to examine.

**-command=** *file*
**-x** *file*
: Execute GDB commands from file *file* .

**-directory=** *directory*
**-d** *directory*
: Add *directory* to the path to search for source files.

**-nx**

**-n**

Do not execute commands from any ' **.gdbinit** ' initialization files. Normally, the commands in these files are executed after all the command options and arguments have been processed.

**-quiet**

**-q**

''Quiet''. Do not print the introductory and copyright messages. These messages are also suppressed in batch mode.

**-batch**

Run in batch mode. Exit with status **0** after processing all the command files specified with ' **-x** ' (and ' **.gdbinit** ', if not inhibited). Exit with nonzero status if an error occurs in executing the GDB commands in the command files.
Batch mode may be useful for running GDB as a filter, for example to download and run a program on another computer; in order to make this more useful, the message
: 
  Program exited normally.
  
  (which is ordinarily issued whenever a program running under GDB control terminates) is not issued when running in batch mode.

**-cd=** *directory*
: Run GDB using *directory* as its working directory, instead of the current directory.

**-fullname**
**-f**

Emacs sets this option when it runs GDB as a subprocess. It tells GDB to output the full file name and line number in a standard, recognizable fashion each time a stack frame is displayed (which includes each time the program stops). This recognizable format looks like two ' **32** ' characters, followed by the file name, line number and character position separated by colons, and a newline. The Emacs-to-GDB interface program uses the two ' **32** ' characters as a signal to display the source code for the frame.

**-b** *bps*

Set the line speed (baud rate or bits per second) of any serial interface used by GDB for remote debugging.
**-tty=** *device*
: Run using *device* for your program's standard input and output.

## See Also

' **gdb** ' entry in **info** ; *Using GDB: A Guide to the GNU Source-Level Debugger* , Richard M. Stallman and Roland H. Pesch, July 1991.

## Copying

Copyright © 1991, 2010 Free Software Foundation, Inc.

Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

Permission is granted to copy and distribute modified versions of this manual under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.

Permission is granted to copy and distribute translations of this manual into another language, under the above conditions for modified versions, except that this permission notice may be included in translations approved by the Free Software Foundation instead of in the original English.

## Referenced By

**[avarice](https://linux.die.net/man/1/avarice)** (1)