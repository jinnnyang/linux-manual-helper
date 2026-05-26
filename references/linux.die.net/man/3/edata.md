---
title: "edata(3): end of program segments - Linux man pagetemu"
source: "https://linux.die.net/man/3/edata"
---

# edata(3) - Linux man page

## Name

etext, edata, end - end of program segments

## Synopsis

```
extern   etext  ;
extern   edata  ;
extern   end  ;
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CCktnWFMCarSQIbaE7OsPo77E0Q-C4viDhwHC6u3S7xShpvjz0B0QASCHifUBYInrxYT0E6AB7LPywAHIAQKoAwHIA8kEqgTWAU_QqS10_dI3bDYBREWe3jlqPO_mf08udFVlgN-VMo8dCwy4b6ZEo6z5XUc1RDLBqr5RKyxty-HQNEdSvbiDjjCLkQg0Mk6jRe1ibOxoHnea7CqWW4A-2RLb_wWglc7JOgRd6oqS7EZNyiYcUqcmPJyA8gx06gHGYMdH4RyZZjoM8TEuo9ClMAQSo1MOtz2D75ErtMF-jaK1bzmYLRV426KHIjd6Rn-fqwbRw29wns_LWaEPYQgup-tUMcBB5l7jm0BfLorml963qT37saKFAy6uGdn0sfHABPu3-qvZBYgF2K3n_1agBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli3hobin7KUA7EJVqm4zBkGu5iACgGYCwHICwGiDAsqBgoEluKxApABAaoNAkpQyA0B6g0TCN-hh-KfspQDFTYCewcdIx8x-vANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADQRfBAEgoxODYyNzc5NjQyGAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMItJyH4p-ylAMVNgJ7Bx0jHzH6EAEYASAAEgJLZvD_BwE&num=1&cid=CAQS6QEABaugfVhX3iaWnLOi6LK9B2Mvl32p7VYjlejf59wI1i2OVhyhYGZ46STxhc6-BX7VoF9CVqPQHchF6DcORjF7MZBm54Xawop4XTmvjWIO-lsmsJsDlSB_hW2l6GYhqs_jY663xcV-CYFsgc9Szv-FWO5eWbdLQ0MOAhCkG9PveNDgNQ0CHBYngEF_twt5VOtoev0dDSjaWHj27Lh6xXQgs9jngIpOG0uLWke02LswNyfkBd7Zvz5CwXSwi9i3tUMwskENlIykVeZRworNjrWd53NdAzdmngxYHk3PSXVbChI3sznxZ2dWSBgB&sig=AOD64_2Ac16Gj9o3AklloCMew1tU7PwOog&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195781630971%26utm_campaign%3D23353480920%26utm_content%3D799220720767%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMItJyH4p-ylAMVNgJ7Bx0jHzH6EAEYASAAEgJLZvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV1wWtBr0RDl6ckCnTOO_0wXrWUqV73nZCk9e6ugIU8OBqXSzUYKj3ndBTe2NXTJelrycQ3pL6lmh1eKrbm53l1h8uL0_m4Q6drTSOYS23aRpbJuXHsoqEDv8a9xOhuQVL4pyjUw48-oIwjScU7ZB-VGSWmOgUJH3OQI073x1KYhpKDLJjJEWztwx--0Jj2CLbQsVa_YVLS7XRnAIsYkXDlQG9NrkM6Qqd7AqZw3ygwWjYrFWeSezhzckUmVnqA3_CzYzTpYvtu_pXsnOsQxFZuhqstu6JbRUb6wJoOxV5K6yQbFqjX-yDOsz87YmD3qzBcJoLVsc_CeyjwSy4kLh5B4a3KODljDr41OFRdJuCWbM6-hEXdxBdZQJ6xiI_do7Qaxupj3RKKWaAJ-VNttwK8Sjbg7_-c5NplSJgyDnahYkPPp9GUdwxzOR9OnMTKp-5lb-yUfYMGrS2bd0_Gl-QDdltOVMlOVxynLVaJy-8Wc8eyZir6k0vNBpPTOOwnzDiwx9pkno7saWgmtfToGo5DabHYaxnyovSxxPBMaatU_bIhQZvPe74Wwl93_Pc84HGlV36eDjxA-sPthzcAiDAIJ6koJllX0OLLM_DTQGtIE5Gyt-jFfh18HPWOtEagTAeTksXrK8XRCvtkPQsH4tVJcySJBCqAWG8u0K3MmyGi-qh8EnoQegDcRtrp-Zk_vstrt3Go_Q_Pu3LjwMVa1hxSJwRVKQ3H1CP8mpAHM_RkPw2ya9XlRhtgKQXWxe2U2JmuOgynFq9o9HyFvfYs9Aw_DbQMUxW3G92GWTTd3ZcBgkm3HuLCVS-KeU6oDz3lwfPIFL4aZxnWqII5YLbK-e-1ljXHaxdaOHYg_jn73cSq9A0s7cA97_bxP68HBh11gN0Wvm26ycKWV8shFzHZNnJljj7WrX0YfVTzUpCrB7RsgC8HZ2LPnjanb8R27NMzoeFH8rT40g1-TAcMH1IbqRRpTd6mgMrPR2RbbsBQ2EnMju-LtH3Y_adoHXbh4dRQrx11c0M_TJb6VisYkxgeUbqzVOX4rb0keLe4G8kCmEonsyAtRZRH-jOQpQw4abGejKcc74vNTmP1BJu8Wdy1Yeq5vp7kAvYeejKgovmW3EgSDXZ9XZgw2_dlMZIrbPp1FMLir3MPUfKnj18pqSFJ8cml-paKyD3NX82xvfv8II1lYDrBn858D_3bW65aKj-0gYlWmlr8Z1DJ1lVd1iKeuwTevKpLLSwpt998pFllfx97xSeOngwdX-PcNOKQgyEmsOELZ7GjEnC0ewk3MjT_38h6RI_BB9cu2EKzugErB9mrU65wYyfRmneJeM3VXLqcV0fMkNbaQiqK5-4X_bjw9Bro5qmyHMi2o7afPYyLL5-ivswep5QoNbPZzjyHyrbW0RayY0QByiLEIa1dzISfKq6y-lPaRt5ZGFSyBdlKWQ1FmlRfT6IpBgX-FHZ2dBVdB3yhqIs0I8gAlzlKpyjvWJ-Hg63lRd_7kowxvsFpttaJT7a0lrzjsC1Q4Hiaj93e5cwgp9uEQYo545pCtZkiSyaeJq4sE9DMjxmFvWkcyQQg2W2jlz6gYQ6gVSUzlgoiDG3ZL8riNAyJpm6_jsTHx6KjY_d_pYUKKscRKKirAoHZeZpvVe6jovkgmd7BZFaR2G9wisBwF9VcT2EIUitraK18OvtUuSiwLSymfIGnYfbG-ISg0BYclYyBJK5HO49NxqepNBslucEZb3Gak_eKVkqSs3HzAJgK0B4FMtqYEXwmpAZtMO2-noV6evu5MSZ1u7Um7SFbVf_oa3JrQgfZ3UDEetDMe4tbLHr9E0v1ZEtfJ_abRrFsHUxpi9pNe78T_n9WpgUtyya-DM17ZH_LyjBZOGuuMTExgTBmpdRIzobuphC7PRuzLHWCY4vjf17t1IQf-2JvTgkHZPGYKRbPXxnDuUhUrXJ7TX4io17Xu5Ysw8i7kIJwZOlLzatyKwDYuvFIF7k7Kp23uiB1OAW2UOuxY2XauLE2_5u678lrCQ3N368AZeoGw7fg4eM9o8Jg6kMnF-DnRX4eFTo5Pub9j73YJrvx6G3T4GbXB2N3cE85jUL1FwUBWUk3U91-S3zWTdojkUYHD4v8WV9PbIFh2GmkBAAqpuB8HFWTuT6dKvNbIoZ1wgpdB4AW_RosPX3fdWIzS6Oq2sKl1WVJTO0vt2zW_WBeKpfFseO5NayRVUoc8Q2X74O3yzNPVGnW521xn0BSZg4relmm8uRO3JmKmkXmL6PyeCQOFLxZpMx_4nf6LhbP-_rxbfiV141rNsSt2g8phBPTRiy-t5yn9CmPYiR0LLDXkoCRc7NQqxT53zCeRCm2AcXKAiq8GNsLn0rLB98Ph23W6DmRufYht4Bz4ramp9tagTT7qbD2aTiEtQXteLj0R4KWjdONovePQwGq&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ32UAx66hYTLbCBuXn3fMRcrKD5RwcSBO9l8qAPw4R4h4XFKCA4Tti23I9OTwPX3TRaQ_OPWEG0hHmW8dR2XAePpryFA)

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO8EGSXoKck3mWNwhSZ68Pc&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)