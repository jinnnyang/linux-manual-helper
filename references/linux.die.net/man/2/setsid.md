---
title: setsid(2) - Linux man page
source: "https://linux.die.net/man/2/setsid"
---

# setsid(2) - Linux man page

## Name

setsid - creates a session and sets the process group ID

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**pid_t setsid(void);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Ck-RF3c4Bauq4OpGT_tMP7vOcwQaKlqf2hgGev5KS1RWhpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTfAU_Q9J2gejcTE1HVsbkO7mzgJyBe8uCn_YjDZdatMsHrT7wLmmzGBEEQGUT_MBhMuMz1LZ690y6AYqjdwfdl8ULnD5AbfrwCW3xQVK8ruCdnENw5Ag0wCuQw34cwi_ucw_rCcWGNtvLof5v6MNNVfVAdu0nQLf6jtwAvPhi86wex_GSbYTXODxa3TItBhrYSmix2O8o5zVuJ4XfpB5VOpt2cjq4o6-_InHyalrndUhLvnuN-DTfYTRHbSYON3Tqg3abCLsxnnQdBIik1tJwU0ewNbP-v2XfYldb8UlvfjX_ABNeRmqrPBYgF9KL90VegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliEqqW2obGUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwi-n6m2obGUAxWRiX8EHe45J2jwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA8D7xQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIqpuptqGxlAMVkYl_BB3uOSdoEAEYASAAEgLO6_D_BwE&num=1&cid=CAQS5QEABaugfaa6c6Qyrz75hCQawJUa9miRQWfmAV58eup0iHaKS_pG6_aHLUi2yaNIftOsc4ZfkgCkZwTMd2iRDR6HLhvispkOQGjwiknWgroTgcYzNeXJBAkow1rj0XGJzHq--3Ss5uAEseS757FiXlDfvqmJlXDhmVv49aPTx5iIMTeSYZgvpFSWUZ8iLy2rk7k-UtAAfmNLCZaUIXTCtEmyXVrcZa7uc_M0vIBZT0j2u8gl1SeLXdToq5-XnwO8Cx03aHc5OsYhr5nFoebAXLt0v6vFvfTUs1d62xPZr5-IRwyO-1ELGAE&sig=AOD64_0zv1Wy2Yrd-W7Jl_Eb1HODH_TrqA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193093601495%26utm_campaign%3D23525806452%26utm_content%3D805209115628%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMIqpuptqGxlAMVkYl_BB3uOSdoEAEYASAAEgLO6_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV251l9AJEby74fzWE08FTmuiAnOWePr-QW9F2iSY6zTOXhxUHgzYD_61igmSpChJ3cPgdK7RJ7TPAvEOX8tD9z4jFkisJ8pY5rAkoGi_iQe1Hzq47IQOMH4iLQl-S0Z2M-fdCVPKD3Q1jywM19zglzKuKeRT9RU22SX_PqAE6MvvP-f5F26sfsDYMU7UmF-8Xrofnd7HIMEPnfT78GJOwMWly0NyKKR5lrJM9D9DYl37OJ1yggKzgGmtUFtnvmgnVJaR9HfdCXaGUy4OSiMpNh7AgaIlj6MWUaYJLa4Tuq07hlcFrL6NmXN88I35chSFf6Ufe86OV1X-jD00MV54lfKftJo5hqfqLGp8Uezw_ds3Q9gRrgY31M0L9ICe_W_OxBhi2ihNvl556P-9JS5ErCzspH0cH7h3Yrcm3h5Bd77Wlf_AVrrBBYKoYe9BsRQXg5NRCtH6-lv25asKQ3YUmk9pPud3cN1y_iKnMxTyobTjAo0lQMYah0ji_fzUIBQzXeI6ihxAhTczp6JnuEkMIrAAGnpo--esJD-WzLZ8n5f1vI55RtdidJo_JNKz5BqtVdWooVdHodLCQ9bSheJc30yLk0X4zC85SQKriu6bntV1gXCPBj35Z2z857SeiifV7ZL55V4CuIusDbdPq0AZOpgRF5Qw8hlHXceS2dY0Hxh2tv-aBz9qEh7PRsVf2xTjFZgXoSVtxHjnAoYCPNaMnp2oBvsxKe3NH_BFbCAu_uiaNrDRRtHTZnxhCQCJ7_hmy5dSqYTKbYILFoPfXUEGA4o6ow89wKVcuWQN7vrybF6TAi-g_N-M5gEJp-65OjbeY8EE3RSWHhNnnkDowUbmBf3NN0sYqAIOewBe3rzRBYcpm4Qq614R5OG5hIs-kVczq99im0Jn-laFTa9ddbA4ebuZ_ShPStRTOzoH9SyBwysCWHz0L6gTTpzbdfPJxnHJS1nPGYOSsjMFtPE5tKwdJAMXN7n6OG_w1QlYbXBBHgh-riGhat3_dikSnaObrRnwGkNd3KeXia6s6kpxOkUlrAiXjjxejlJtO4bZYIxMOw5sR0I-Gm_10wQW8nlzbDbYh9cplRSDcL3yFjizjre9yjEQxCqfsGDaHPKd0f-OxP6MCxlCt7bmki-YgkeqeaTaUACwTkfbnJuKqkQ4YxoTpxF8kbgs8jQUc1gabgTjDfCJxGf_Rj9wfrDX2YyhQbbRw3vNgNdOMk5Me9SMRs_fYUceESjmTtHJUKbbsnl7RujO2RmZjz6BfrPHBmGvX_lFkzsT827LXr1Qu6wJX7TM-3bW5cmuRB-EiaOK6BT5vInNPE1zPCxW4h2r77dEJwfXpi4xJopACHuYaSrbC5c460IplvmxO-EZGL7GjrdbKEdeFFugZ4Uht1tGf0G_3Zp8OBPRFxOtpHU5VV03AvJjtCa_UiJrdSYGnIcFMn0xCjq0mRumw-d85_917TPgQKHVV-9m62utKqVCuvZlhbSS2UhKEgbg-b7lPfRjvOG3VgA-r7zk9zVeN-9JCqGDuQ8L-nlauNrg2ocN9pK-wZHG4fuvZEoYA8lQLRPad6WrgzY9zHJYjX3r7wdJ65ce4sRa2xUmlZDTGFb8xyCMYV1nkSt3v_Lds1INkxwi2bh0NWUjvFYq7pCbD9RpeY6utW0NLuQl4JBHUcqsaFw2PEnz_3zlVAyPyBqtXZdz0r6k0UOQ5w8em8N3BepLeRHOajeRIPBcoUQoAUp8WBSu3bJspm88SYFbSFC8OX8zZ4-OzwKtXldZypGxEtzj1q2BKBaXVSedJhhbfB6b1WxPfq43PfRXhLnMrPvO85j3mUM5xwU6CnkEWTLpsJa69X0wWskEJNanOtkIxSNpCnmLL8hQtZhRTrHTi1k-bAZrXdNO_t_P5y5D5PhOTAaRUgnyWpE2wgHrG1v_F0zspT28BVbl_aoo2raH9iGy9n27Fz6chtUqEceF-xly8DoqGPHBrfpF0EODW4LtR6G05PphkEWkNudPjEhJCEevc_93T3vqzVIwW_-dOKSzRWbfbqNOOfWBeIeVAkyeW81_NAI_pbe-3_B-aZcqiFD73t7rpHEHWQ6I8SNY7H76Xin5vW1iMubqWlBHY8rjCpwKjhqakMSeJKcmtRFhkx90UjAy1LEYG0QqPZkMvPmgKUFbXAqJLbUb3-LyTOONRt3JWW-NAUy4p3ryJClTyrpzpW-FRs-9QXGr416pU5RhgrQbHX6jczNgGVH8YL1K_ndeIG-7367lHi-QE9bKysinLaNpBxyhiUBw-hQgBt7_jMGTdUXYKitV-FWR5WKIGotRQCZGx9uhFq20jExl2hDKjmUrfKOV_776z3BDdkFQnC-PZBQwVEQvpp8Z_93Bwhxn3krye3W4rTpyqxNyzLm9ttECAIu88e5m0GhUNeimXSKzx4S0mQAJ8USi0haxZt45JZKCHl_hSpevCruwghpq1Thj7TxeNRu7bUDIVaotghYc0-I6L_qkVeBxprVZFMLeIs7p-2SIrA_5dgqvqB93_3_qa0kKaFOu1kGXqZWh99Cl7ah6JH7Ephdnqgv7_sGsNfP4zX4OMJcu3AYzWrjMFH8w5qT1eFSQPQneeBtMhwreddt2S39nwD9oWthTgkuXxlYj6wcef02DNjA4Cg3jcIbCllYYY0YcUlZPGFhJ44cA6HQcMBXAXFRr4u6FztQLp87Dz800-kzs_udyM7HTXGeQLP2wI2CMk7-DTq7zY7_vw&opi=122715837)

**setsid** () creates a new session if the calling process is not a process group leader. The calling process is the leader of the new session, the process group leader of the new process group, and has no controlling terminal. The process group ID and session ID of the calling process are set to the PID of the calling process. The calling process will be the only process in this new process group and in this new session.

## Return Value

On success, the (new) session ID of the calling process is returned. On error, *(pid_t) -1* is returned, and *errno* is set to indicate the error.

## Errors

**EPERM**

The process group ID of any process equals the PID of the calling process. Thus, in particular, **setsid** () fails if the calling process is already a process group leader.

## Conforming To

SVr4, POSIX.1-2001.

## Notes

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits its parent's session ID. The session ID is preserved across an **[execve](https://linux.die.net/man/2/execve)** (2).

A process group leader is a process with process group ID equal to its PID. In order to be sure that **setsid** () will succeed, **[fork](https://linux.die.net/man/2/fork)** (2) and **[_exit](https://linux.die.net/man/2/_exit)** (2), and have the child do **setsid** ().

## See Also

**[setsid](https://linux.die.net/man/1/setsid)** (1), **[getsid](https://linux.die.net/man/2/getsid)** (2), **[setpgid](https://linux.die.net/man/2/setpgid)** (2), **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2), **[tcgetsid](https://linux.die.net/man/3/tcgetsid)** (3), **[credentials](https://linux.die.net/man/7/credentials)** (7)

## Referenced By

**[busybox](https://linux.die.net/man/1/busybox)** (1), **[daemon](https://linux.die.net/man/3/daemon)** (3), **[daemonize](https://linux.die.net/man/1/daemonize)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_setsid](https://linux.die.net/man/3/explain_setsid)** (3), **[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[pty](https://linux.die.net/man/7/pty)** (7), **[setsid](https://linux.die.net/man/8/setsid)** (8), **[tcsetpgrp](https://linux.die.net/man/3/tcsetpgrp)** (3)