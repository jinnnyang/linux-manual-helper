---
title: "setgid(2): set group identity - Linux man page"
source: "https://linux.die.net/man/2/setgid"
---

# setgid(2) - Linux man page

## Name

setgid - set group identity

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int setgid(gid_t** *gid* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C6bLDM84BapzVJM2__tMP0sWxgQKi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQJgK_S_ir-DPqgDAcgDywSqBM8BT9DupQRnwFpWS1V2uWVwAJoK9J6qpwL6Wjk-JTWezVnh6z80bpXC0Lkdsi5xcHSa0vkPEkTs_7uj0rzV8zkR-gqceEDTaIJ954TqF8ZlAYi0KCnvZbxiGaFgz87khMm3QEkg2ruC3INWfdbGKsOsFx8KYTWA8aHMLIxyBUCGcQxih-KQqc34fr05jBr5twcba60KWG-wkTvNkMezThY3mLUE5YecVAkLKunbJDqQnyJAo7bJNGadFJI0sW-BhqcCA__khDW_rXjp9PDpZ50fwATO-IWl9wKIBY_5neomoAYCgAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY6ceH5aCxlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAaIMA5ABAaoNAkpQyA0B6g0TCPjCi-WgsZQDFc2ffwQd0mIsIPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABAU_lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAIiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3LqL5aCxlAMVzZ9_BB3SYiwgEAEYASAAEgJIsvD_BwE&num=1&cid=CAQS0QEABaugfSFHhml9End0a1v2YNx3vnNAg-Djf-dujljS8DTQsFj0t_Ev2YAIp-Ga6_EdIsDiZmV8-zV41c3DSMJ7hTunLEgxdRav_9WeTpN44RFR6a5jfORyuwpGKmxjQaiTO73HX_SLyEFF9t7vHxMeDlBPmdKaN7tbqjJB9OC1Hv6dpHZcAmM1M0U3ajb6dHOFD2VCLM2RKZYfHwFUyVmnzHkMwT0l5G2WfkjUlauuWwlcyVas-buEuNGJfQpPcYSlYbebr9O2NMbKunF9PSpiHxgB&sig=AOD64_0NfuNiQOhZb_5LLCgBeCsMGpTFCw&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI3LqL5aCxlAMVzZ9_BB3SYiwgEAEYASAAEgJIsvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXicdsK-gekXgcG1jqkL42ZaneBCpvS2QHaLyZIA73IdROdB1e8-x2_mInQHdDf6uQRhQHESSEmDqvzZFnspEnCOIF8lCBGio2NVltY5dSzWxhrHNpEIyxAQBSWPQI0nZSwb8iyw-OR1yprsJF0rYO7s0UML3lW9Ji8uNjsxQuC6cDdEFGEvP2xJ_cT7DWpRz8TCIiR8RtbEigB8HuHgiIzPvLn24FBoCpSC7ql2lF9iaeJ07ky9aDnCkSOAhR9wojS73wO5MNL8QoRaRRfbp9Ef0XCzSBQKO7PUTRuEn6GlaJOIiFpzbK8WNkzMxJtuHlJFq24vaofpGT4O4_pd5nVT2y3tH5c_hUrlVKWDRnPeeiCbOCgm2hIr7uPlMhvcswWQEDlKwmL8CkDqzShCnj5bgXQDVZySkjvSjcS7aUxNnhvOrpCMtk8cSi2xbKGZo_CndyyHOt4XC8_0WBVOqErETITDfLserqVqjx0q04pC_IOVuGYoxvFFywHWBi-jqxOIIASkEZkV_HpbvKroYt0xLM6q5E4zWURrErZe6e8aHoQb_ecS5NYNGLx6HxPrZYeBBkaiNc2vHyRwjuhgnL4wX0AQPT2_AMXYMma7lzSsh8WIgeC1KgPlAdcWIVbc6dG4e-ofqN2zGzWMcBA1QxZn-AOEdIw_40W-laP6mjxtr1WRVfWXk4dUtIM9mZoZ8pY2o6KlMgQ27Dj3PRT1fSQtsU3iWu6W3Bar7OFc3jg8C8g-onHXA_nmRAint78bPBdrZHGoK_EPGXfhXqKeK00AfRgj51rsmoLX2Z4-g-5NaxRQNpIhjSE3M-ytRlJbyFRp01g5Etihf7YQUpMBYa6wiFymyF-5HGYcnapb0LndSszfbuRUKSQsnL6z9JEiqvq2GHD1Ewytks5ynWOc7TXvj7sE4Jagu4-1U3KUQsc5ko1Dc5gFzzRZ3ha1HxyUNRMw39KF1g6yeTiXhLsLYDtTkztb31g7F0ZXThEUQJtoedi72On9w1Kp2Y_eycASA-8XF9cnA1mKDo_FleZo2hXBwnzZfqtauhQJfsJSdzCEOiA70euwwoqmPS3jKfu63Boj5YUDszzklQNsOFHMQh7yI2PrFniGDPl1Z5Ckn3dpvd8iBRGwvnufJ0ZU9gHVbaP8lW1WVArz3tES-JL-vmV0NF0JAsyavShESWMNmgG6Dzg319eoWTwiEW3XmiLe5jMCcHB_7nNSXbdqz1JQIl9QwW8We8a7fozpc2GTwMTlhLdDOXZfAxnPdam8Rz3Wtu8oC-8BFBL4FsqkhJ8AkVsvXaQqJzaHevr4GmAzbgIy1n_CySWteqwLkxLcUg5uCF894vnX5tH_uQZ9ZgmEN3rXCuQUABMJYP_zzzt4G78hx7QbDbnsboQwuRvHZnVjwLeZC_ub-TZTvM4mJAG88sitkH9p3TU-4odxgZpmE3EY3qrviciZnblwLQJQ1rVGi9pInA0M48obL6xi8xVnmhoeEBP9KVLzC7B8HlvS_9HqBMbIyULDAO1L0l-9-maxB6yxHPBEdEiHblyftgVBvzTRrQcWzxsYWuj5-xELmV9Aijyb5RGB7-D05BrTBMFMr4Cx2kgyw7eIbWwkaPqJExNYRHe2DzXUH8GFZu-lAdcBkOf5HdRHoE_iuUV60d426rgc8h7T09m3-k6y-r0-GwMQxH8PQt598l7nCnf7QwkgDFznaKERXGuOqmrNbbIsoILUOeSwQHCtU_KOwXY5FrfjMxdmst9N1rMt_h0Q4DfsQ_3_vjRveyI59Z025M3drPFHcX100XcWRrWuRIpfWPTNY3p2eYJB3vx2lKhjPBP95d9J92rnXOWZ-hADXCoPx84OMPGJAe4oZywD7inQ973JOosYjD2mcHJbpgsRqxurYXgMD0LTVZ_ZpXnbiCuAv6d0q51C6GUY7_W2YPlclXdjhYiRpq5CuZQ6SGo4MH51zIRd4lAfBH_AWSpxvfa6t1RrcAfHaehhNto6Rl4BJzsiaatbCaxIo0lfGL-C7b8cPrBszZPLAB3_tAnjZjjbTDH4ujdV_RLyX3AJsHNAN-M-xdVvE1EPr3uMyOkPGZDdSx51q93dsybMElUzUv7O09L5kyG8Ow73Z40wnqhHM8zM-9nBJw6K4pgc-MyIjJWfKvdSI65pmH3ZrqSOhjl0p9AqSyWrWgcKJqD-AGUTOp9TGbfAhCS2f7hDyDH1LMN8Y7lospnveS_hEp5lRytl-MtHYdirbGYU-Iwzvh_HQpPDxASPdXEgpUvnH78gWBksbWL-bpgvZnFRoNI8od6ApByq-5uHK1ZDGD9FkSsafjCpHSge2A_exmyuUEqwxJSVh76P_aDl-SZ504dwT45AlCc3zAGtgHXY6m5ZnVim_d-SkCB733gcfhcceLYVTBKYNRvXXQPTLQ6DsP2R-TqxyQrA-Os-VBu36mLqFcvu1Lnj5ISlayYQRsn-K3HVAcDbzeY5-st9khqHQfuNV21j01WqfLc5TwoHNdlM7tOhY5L5HZI1GA-CbcH5GgOguSfcKpLJLz6yyVAB7_yti-l-0wgIOGNZ1niqbiXVghBpKb4v9KpLg34n4J5goFYv5N3qA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQPqUX8-Areo8sO7hTI5EIwpJGSCnY_yTy1ksnoq5p5lq4ar06cfirQ0UF0lqGnt2QfL7QwFl58mLXOU_7e6sX5bhScA) **setgid** () sets the effective group ID of the calling process. If the caller is the superuser, the real GID and saved set-group-ID are also set.

Under Linux, **setgid** () is implemented like the POSIX version with the **_POSIX_SAVED_IDS** feature. This allows a set-group-ID program that is not set-user-ID-root to drop all of its group privileges, do some un-privileged work, and then reengage the original effective group ID in a secure manner.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EPERM**
: The calling process is not privileged (does not have the **CAP_SETGID** capability), and *gid* does not match the real group ID or saved set-group-ID of the calling process.

## Conforming to

SVr4, POSIX.1-2001.

## Notes

The original Linux **setgid** () system call supported only 16-bit group IDs. Subsequently, Linux 2.4 added **setgid32** () supporting 32-bit IDs. The glibc **setgid** () wrapper function transparently deals with the variation across kernel versions.

## See Also

***[getgid](https://linux.die.net/man/2/getgid)** (2)* , ***[setegid](https://linux.die.net/man/2/setegid)** (2)* , ***[setregid](https://linux.die.net/man/2/setregid)** (2)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*

## Referenced By

**[access](https://linux.die.net/man/2/access)** (2), **[euidaccess](https://linux.die.net/man/3/euidaccess)** (3), **[proc](https://linux.die.net/man/5/proc)** (5), **[setgroups](https://linux.die.net/man/2/setgroups)** (2), **[setreuid](https://linux.die.net/man/2/setreuid)** (2), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)