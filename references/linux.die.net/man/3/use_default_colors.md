---
title: use_default_colors(3) - Linux man page
source: "https://linux.die.net/man/3/use_default_colors"
---

# use_default_colors(3) - Linux man page

## Name

**use_default_colors** , **assume_default_colors** - use terminal's default colors

## Synopsis

**#include <curses.h>**

**int use_default_colors(void);  
int assume_default_colors(int fg, int bg);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cvmu4TKsCaqGsNMzy_tMPop2WAdKos4SHAZys9IyjFejQ74CZAhABIIeJ9QFgievFhPQToAHss_LAAcgBAqgDAcgDyQSqBOEBT9CXQBoU5NcBlawgYOXje4F0ffKLV8EnJwv4wde1c3DDa-lNulwghyqu1GUM6STrGIL6S5LqjJtiKt-aiTLytL-yXVhW5IuDcMSCGm_lrgtLVhq8tThAd8ifgAP-WmBcL9EFvhuSaHlAOtiwD_iBqcku0sMmln2LqiVkJwPhYqRzWBEbvakRp4DWqaT8lrJyk3Cux-Wqjegp1v0SafKVx5QGP6WRtThpR1x2hofW_Mbo96Ih3yAtFVufNBLj6ezSAYtZToo7dBOSpFgImT9nCgMpQ2shPU-hsJfkf4daaPfHwAThi6DMywWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYiozT0vOylAOxCVapuMwZBruYgAoBmAsByAsBogw-YhkKF2NvbS5hbW9tZWRpYS5tdXNjbGVtYXRlahkKF2NvbS5hbW9tZWRpYS5tYWRtdXNjbGVzeAGIAQGQAQGqDQJKUMgNAeoNEwj6htbS87KUAxVMuX8EHaKOJQDwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQDfsQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIoYLW0vOylAMVTLl_BB2ijiUAEAEYASAAEgJlYvD_BwE&num=1&cid=CAQSjAIABaugffEBKSWs179sDEvmnFv_uSCBwfF4sMF1sOcNqJz0zQjKe_OeCVdj7--o6RCbQ2YsrC_4k7pANjQy7Rx258WVVvPmS2qu-xYy7y5vXPA03ys9WBtBRzevK9H3uufxRj_hN8ObRmigYzg5SRth3hKI2viHG-_YXlnrt06WQDXbMwHcLofjiO7uRX9t4G6K6gAVijQ-PpQ9YLIK64xI-hxXb6sxlRJOrUqN5cJdO2bD0iAq6p15uDDfyjMBMVudR3Q5bAtepfGnUuxBw2_By8Ag_gcWl_5f5-QICRhVBd-KXmQtSzUbOIu5BfMiB2oSGNrDofKkKZdGjAeBA__XhNwpFmzvPliQRRBuGAE&sig=AOD64_2w7p_fpFfNshvata1QfVSaOOz7dA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D192091260385%26utm_campaign%3D23535535876%26utm_content%3D805209126155%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIoYLW0vOylAMVTLl_BB2ijiUAEAEYASAAEgJlYvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWbkN6-3r1YtiPPEDLdB91SSgE6b3o8M4-DxKuHX13Kw9NrymFq9L3BMg5uPsZIajagnzCfzt--JD-YNrQ8oXD1u3Z9pgLnGt8TEYh0IqB54gsiEy6GN9e8hkLy6l5UafaiY3GYgsdscNy_BWJ82uSmQoWqSWSA3OMq_4rP4wwQeluFeqW4UeF3P8DV5rR-mQuQxv6M04406ku5CA0BSEf-lKEc7Onq0bXpe8uqFMahjRkzepT2Z2SqeVUFmy5j2dZpA0MS0Nj68O8c7BhT2Nuuz3p8m4ixIzgy5mRl84uAWJd_oqQd3O_YkhdHmu5W8_ZkOqUpLLWZWiPAACDPNnznsFGqeJt2BMHD0cN2B4iqGPM45Nh4k4SCvOKRYSAFztDtI4TnRYR0ucMl_63TQpUqnxwbo3foEkpRwj4VTFp51eZHNuhfKSKzSu-rwBNm6hqTJ9HfdooCdO_ViITps2Ld3j-eCZGPGD4zUz-rK7i59ZNWLYCZRcG54_gbTCRzlYnfjR20euFlT0WEjYQAgL6kt7jv-RJfbQwauoXJwD-A540zVasGOjNGkUjErO3C4dWOIbuxX2xiD7SUYmkgGcdoLu_qUV9A1RCd9jaXHc-mI-RNFunD_wA0FH428M-JEn3xF60bnSsSb-N6ks--w48d3S_H2R8HPByuLcy8HQA_5HzeZTY2keuAEsrcPIvPPUCwl47-uLVfBxnopuWjYBRGO2ZN6Qj8SXfnSkuK8qguMydfa_LkVCKOd0DTQZUWehFc6F70R2fwaUIKd4WRA6PVI3dqoRlhxPhBrQmfWdycof8Vu0PkqcIO4-5tBYuKijP27_Fq6gy0PwirLLT_o4YXWKqcJ_6hjSxUlQX4kJFCIHxgO4hd8i6Y_fmdv5QPoAGq7MI050qnzQTSuI41mcUNV6PeazUXh6F0zEA1NpQP7S9TWOTRtCgF24pvHoVXdyAP7hMZ52iQIN5j_Qo4nRSl8NPJrRcjOR6-pVMOsy5-W0eSAcKoDeCnBycQEOjSQ8FUI3wRi5GIQE1ALfS5mCJwNPcls6KJcJYlPD9mT5DYewSIo2qWxGVpo-r0tsqWH65J5EU6IY60z2cId3Xt-YtSa88lxEbyQSc_K7G0OGcoT4JvxJ52ZbtuJsyBJDfrQPvFXPWJRHwmdTfjq0DWW2dUn9Lf6MX0hSifpih7Z5JlTOoY-T3x4huQU2v7zm5sbmCZCEaTWJ8yVG3tY9Ld33ad2bz5t5u4gWLYoxnEC43K52J23MqQYAjpnrWiccyeN1PXylYxpphce6l2atNoPRoBe0KeFTBTuXqhWhusA8TQirBxeGvwcvDIoLCx6a3D4ibwphBxXuzxXM-BRBYTN2Ik2QoVykIU13620cXt_YYGrM2utLdlzQrHau_HnhymecuC8RKJGyOqZWwK2cqxeFxzlpZYoOtuRWvrm0aqS3B0Yu9wGrgZIJsblFMiYvee7N0ryflnGNnBiOMbJiqKRpet_xoNjjtrgB3MF_YAfCxhfaUOEzkpd9TOITIrEbcOR4haleKLMi50T0Axcoun-ruGr3MAvXmj6U2MiSz8FR6NxdMm0qf_tD7QuMzpvLNpaHOOr8JWKcxY7KL4P_nmoO0LUsFyHr_dUEkqtvo_bZJF9AckWRg0udJsUNOiJ2HZ3LAP-hnDjidAftQERqFkGFL_EjXJFzkK-tfdBKdnoQMB9PqGriClOuc3YCkTIHqwFYHR_3KiJ9xIUJrNTZrmh7iqEJ49MotygwNJAQlBT3eGZJ27IJmOw2iUryt-0rZXszu5S02gjg5IAknupM7-bYd9g5ASW-G45Y7btVJ7ReNkGBPRMLPCkQ09yz5yL_xrKgvo4hUseXvwJbl-5qz2mUzbaDw2d9LfwvTMa9g83CWpKneDY4cva3ROFzd7BqP0qvu544CsNQEbd2CCSHrRd7URm3zZ3LsKcqMxwycmEd0C7OUhaYqcQ9HOeIR8AVege-DNgT6n_2zlxiHN8ptBMwLWdjEdEtKC2CpHLCzz9VrzQrqfK-OonGZmiU-5JHzSJPYPJsNqkKLGN0WO1jxkCe56H2W0dtEMAbrPSGKWEh-y0WTIinK2SiGECAIhni0--eZR_M6jkB_coxM-re1GQJVWEbVptgkEk7S4f5N3HQsjI7O1rJa1XDPyubyD4I90MwRm_O3Bz0uTcjAMJDD3tm3OYgI5hDOw-nPUfLtPR9YqybZ6n6vhZO96Z8e6CjS73h6Ck8CY-0sM_wsuu4cYJWms1IKWRJAmmIMsbpV22qz53kcLFKyej6dSGWejdGbOjYesAA0fdVPJEfrIttcBLFQ6Nd6TYmwMTyYfYusGmtYa8Nj63-6In3aBB9ZaWiuriG3R6VrSdXx_lN4P2bjUhViCtqq_QBUGVeL7FGdly6_qs9dT_52Jn1GlxTnwk1OuGfgA9RZ19tu9Y9fX93hNcpR_yRClDSZcb8BVaD8EaS1c2WR1tjk1Bc1h3hFTdhE0LQ9qqfDi2nnw71RbA_k38ka4tqVXqxiVhSxAEd4O7yAdlKi-CmuHHyRJc15mScv9SbAkctN2Y-lde1VDILwnnSmEwIi5SkUyHD8S84U4knu9pzk5mg&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSzlbALDFp8-6jxMSgpBQX3H35JQ2XYfQ-8pwfTVzouBVuo58ZCBtYyZrV2QhfAzRnhneGJ4YPbx2fb1_zG5R11epKTrQ)

The *use_default_colors()* and *assume_default_colors()* functions are extensions to the curses library. They are used with terminals that support ISO 6429 color, or equivalent. These terminals allow the application to reset color to an unspecified default value (e.g., with SGR 39 or SGR 49).

Applications that paint a colored background over the whole screen do not take advantage of SGR 39 and SGR 49. Some applications are designed to work with the default background, using colors only for text. For example, there are several implementations of the **ls** program which use colors to denote different file types or permissions. These "color ls" programs do not necessarily modify the background color, typically using only the *setaf* terminfo capability to set the foreground color. Full-screen applications that use default colors can achieve similar visual effects.

The first function, *use_default_colors()* tells the curses library to assign terminal default foreground/background colors to color number -1. So init_pair(x,COLOR_RED,-1) will initialize pair x as red on default background and init_pair(x,-1,COLOR_BLUE) will initialize pair x as default foreground on blue.

The other, *assume_default_colors()* is a refinement which tells which colors to paint for color pair 0. This function recognizes a special color number -1, which denotes the default terminal color.

The following are equivalent:

: *use_default_colors();  
  assume_default_colors(-1,-1);*

These are ncurses extensions. For other curses implementations, color number -1 does not mean anything, just as for ncurses before a successful call of *use_default_colors()* or *assume_default_colors()* .

Other curses implementations do not allow an application to modify color pair 0. They assume that the background is COLOR_BLACK, but do not ensure that the color pair 0 is painted to match the assumption. If your application does not use either *use_default_colors()* or *assume_default_colors()* ncurses will paint a white foreground (text) with black background for color pair 0.

## Return Value

These functions return the integer **ERR** upon failure and **OK** on success. They will fail if either the terminal does not support the *orig_pair* or *orig_colors* capability. If the *initialize_pair* capability is found, this causes an error as well.

## Notes

Associated with this extension, the **init_pair** function accepts negative arguments to specify default foreground or background colors.

The *use_default_colors()* function was added to support *ded* . This is a full-screen application which uses curses to manage only part of the screen. The bottom portion of the screen, which is of adjustable size, is left uncolored to display the results from shell commands. The top portion of the screen colors filenames using a scheme like the "color ls" programs. Attempting to manage the background color of the screen for this application would give unsatisfactory results for a variety of reasons. This extension was devised after noting that color xterm (and similar programs) provides a background color which does not necessarily correspond to any of the ANSI colors. While a special terminfo entry could be constructed using nine colors, there was no mechanism provided within curses to account for the related *orig_pair* and *back_color_erase* capabilities.

The *assume_default_colors()* function was added to solve a different problem: support for applications which would use environment variables and other configuration to bypass curses' notion of the terminal's default colors, setting specific values.

## Portability

These routines are specific to ncurses. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on them be conditioned using NCURSES_VERSION.

## See Also

**curs_color** (3X), **ded** (1).

## Author

Thomas Dickey (from an analysis of the requirements for color xterm for XFree86 3.1.2C, February 1996).