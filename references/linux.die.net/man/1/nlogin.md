---
title: "nlogin(1): Cisco/Foundry login script - Linux man page"
source: "https://linux.die.net/man/1/nlogin"
---

# nlogin(1) - Linux man page

## Name

clogin - Cisco/Foundry login script

## Synopsis

**clogin** [ **-autoenable** ] [ **-noenable** ] [ **-dSV** ] [ **-c** command] [ **-E** var=x] [ **-e** enable-password] [ **-f** cloginrc-file] [ **-p** user-password] [ **-s** script-file] [ **-t** timeout] [ **-u** username] [ **-v** vty-password] [ **-w** enable-username] [ **-x** command-file] [ **-y** ssh_cypher_type] router [router...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BfH3dM6siqnEEX2i90w1EzAlt-VGkKRYyV-7TVb0lh7Xx-r9VF7B68WWNI0-2cnHhm33b44ptG8Wha6sMVhwRUITgTICNg41V3QlOSW9238hJ8T64)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstY2WXjK8M0l2gpq2BLQP17ZS9KWkAzcXl4B7A9rLgb8_ZYTFFi719TZsRVWWGAuCUzAQfE7PA35qTYpVBEN8cob0WcWiyqKZT3pAUqQyAdb29nOIjvHwrlHImJa1Qts1Ceat1sHoG2B63yvHVR1VkZn77ubWBCFAsozyAEqKd8gAzuq7CjghkZqGRhfB7_e8STDYQDKfbA2btVi3_-3-lEeh6tDZj8Bda4SjIgMYdRFdD-j_Bnl9ZQYaqAxtKi6diJDtGK3xHN-3QLRwdBdOFol-VjrZeIhT3LJJiMpVmTqlzUUg4c8-JMEZX3axI5k1vP8gzQ-9uNGPggrRx0uhXFRzX5hUsLDrFHWZ-42MT0UE1HyZSzMoCnMIb1ZTRs5dTNmsYRoxi-3bv2-b1oTrY9CCgov56B1gN7FQ2ejmV9y7aHgjqgBPj8ci9LxLeV7Jue43_irOTN5nFYFOpcQx3x88ydlCqunMOafU4A5D0RoYpf03mtQgiYWZ8MxUvjrVycCtYs6NuU0G7coBvPWRoYcykfANhScZ_NSOdx1qCaQ_1TUXKOueySg7HeNnKlM_ZQJGofgaPoSPIl4oTl8o-5PNuP6NF9yLTyIv7k2mf2IUViBQynpSHnmQrWXzoSfQcz32B6Y-mrq8r3mwDg1c4F3bBvoqnyyl8HT3I2vxtMEuvMmn7wo3fKihLQwkIT894WuRbhfVE6LWxHJ9-v0jpdn17FZTSxis_OLS5MSYU6aUKrnxBAqD06t9bAuxnTAHAR5_vANt2n8UqqfE7yddSKq0M1TV05GwsLKm3tttOELSP14YaDes8WqEbkzXx0bKgeN-d_hALxnj3sgpB2yaVQrEgJ68mM6axjPpfFeg4MzdNkDtUcjsqmUva-j_Jvz44fMS4icjTwGdLpZLokxf_UKjcbCWYqIL2yrpEr_UqFuaVrZ-stZYgoZrrDFzdVoq8e6ZdHa1IIwRLIcPm4Ycpm0H_bv_3DlS4AeS3H9Mh6b8tECQBfifRCkl8LWOtD1XWt2NfXSjD1F7bHUusypaIIoG4W20PBr00tXBa4JwOaYG5aP08dnq_2hhHpY1ET6vXuhrp0mDj1DpUQGOVFuBhId2ev_zL2Wi4Q5ZssoNO9ffmgX90vXWYMaG-k8aPju7cqAcXyMU_2JkGLSLQsNTZ7Em5eHcxZrBfrAv24PAygAqujY67g0eaM16T8UUUl_2kIidnuiQct8K1w81QEEU1lgICkfA5tC09U5ex_UxLQZ5YFHuVy9Kyn8QYi0V5HtLk6xNFdEaM5i4SOoOlbU-5awGYgzl5rQ92w1OFyWvhg5FIZvl_g2yABCq5ePgb99M_jjQPL0Qdp1aYcMdoZb-fUamOXuZVzw8hzTtIiajb7LNhHdFKnrys_Xy0RxdHuleqTZPUvPFtbMIHZj_kAU5ONK_51GG6ddiFlMYTOVsdu66BQWCOV5tbWFEe7z18wVo3Orh_xan8GaGd_EYnAGjquFfTU0O3011Zg9q0EVmB4yF5Da1ZWrNcKNnDfc5IAAuIr4bJUxniEaj90w0UZiZ72aJB3lJpJ64aqPrGU0PTg1K0qMzPjLSHFlpHYwkdtQ4o0WhmIvBCPkG55b7TTpdN2uvgAokT66alun-JKsfCnzUTSbi1KDF2tJA5-WCvvTokfSNnWHlblmsteAc43SVTRtZ-oCBNa_MOdIoTCZ-haWvCFkvExIA&sai=AMfl-YTe5djACAtI1Qdp3a6KBKfT-Mejuqik13NhLUQ3aYYmhHP-MQ_QKYbKtoEJuWzBTjVojvhCZIEIzkWxPS0_StvGYiM9vm8c5ykHoT3Npjh-_beX445vB7HsbJGslBxWr9VmlAAX9ma3NbleaT8JOzdzS-PYtpXJGPC1fd15LGdpmse8fhVhCpKZNR-uN3v0rnBN7UOkceG0Om_hZyI7GO_OdchoWjF1ySbmqRkj3V6R2er9CzVjXhRDLdQmiM8xxPFZWejavqF1WnnXEZ4RpaCQu5_JeahtrKr18yu2TTY1c4EyUAbJ9H-NAsAQeQzNy578fjgiSGGeSmJVZKZhi3Lwe6AeBZtUpa25c3Q5_uZL47rp9OqzsAkufcSVeu5vDzk3Xb15QOz578Or-2njUuAwb5R8LY9KrDJpYLhHEOIv3dmHEyMXjp2ROXyqczCkMuu1X-2bHc-Qdm4D4fqxgJsfyM5lT5ksb1OxWngYr2OKGL_SbYQeUNe42503M3i3DtXAmK2SmjckbnG0FPeGP6hFdpuZRkgn4NX62XGg0QfgyfZrnpsEJ3u9So_r3R4xkQRzJuKTbs921Cpi-H0S4dFeKGZr0A_XBMGC8ofoHRrLcpb9U-Vv2LGYOKSNtu-8xy5x0yw8hQa8F2YfQnwJsZN1jzxVjn_wADlAfQgPkWn3QH5eiGSafC7dQ8wWvrETVGhj7wixphVHWTBFyKlFrT4B4pWKTzkLw_FEMNg30SsJxYIOzushNWXabN3p&sig=Cg0ArKJSzElkpqaZ6bb2&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX2EAHBcIlLdkhT9pyMYZiO2NtLliqh5dXGYHYTdW9MRBduFxJImj-p5A2iww9AcfpIP1nNxu2BQaPxdmHH-BAJI9CayINxV7mK7KDD_yNl0Btegdci7PPpIE9mD0yHc0DcUdlp5MDqBJke4jcgemcDY4zoD_2sUkCWgJLyz35Btwe6-qmHP84uVUB5Ob6PhOr1PO8F8EX_Qe1H3VTkFn-jKqxqCnWG_V3zQrAzUosFphaiIQcrHgO7cGNsQVv9UDAL4nPIvK2hFpBJg5VlX8G_umqb_fystJZB2EhES7MZGMrnQ-hj9BjfIH-dkDbvdjy0cAWYP9-h7Sk-EQ4KL7rN9A9wuj0nmg_MD_JRZdffC04MoWBNmsEJF_O1FzTlX4ndvbbDTsc9heyv0qbp9LimeD3Q70lOPRae1ufNwaO63uxgyLIp48UV_vgKqT0nVDMZw889kDNwz_ng_b6vEM2M097P5jsIg9N9A4i-R7ql8lzjHOzu7CGqyv3sNPjbb-hkksg8l1p6_nXJ0rRlI-aLgrOsx1OFbgN6vuGoOeKdH66S6WFaKWwkBs5sZynDF77MOg4QjxfkJ90781ZTb62HhLYCk8J1ah1l2eKUSf26PsWu7CObNrb8Ru1Dtk8hsZr-K-WbWa9W-opdPxi1zxrFMDPSua6LV1LgZqzdVkVa7cJE26k5g2UqbMJJVgql6meGXGtPpjjVZ8e0eHQBfLhiCCquVR6_fi_Tz5KhAMKmr2ETmTwMNNX5Ikd55h9PY2aPycTW9wc2psiVNO8EC8IDibZl1aJDoGgnaj3OsihLkDb6XI3s93GC5cMAiLf6oHQtx9nkunhRvGf-pl9fSr62jj7nu4Zmu-_3iUV_55BfQPPVPCcJ5SRWoFQORPM57ptRBla3nXBZbCNxPinmFilVRQf3L7JFe2z4d28Ig0djvsCK_G2gybsB0IWxJZY0BQ36_w1D_hQluYqQc9DLTiRLZ-c6hXP2GrT0skmqGijELzWQOIq0zhhgZwoKQC9W9W-Ckz0DLhgFYBBJNiSRzY9tnb6Mqn9El7WIzTDh9TM1Ff5QqqoCz5BsM_koBW_6KMCM2JfQqC2Wt-DhVZcLFKarLw749lY9nSm66aEU3pzj_IItMZtF9PnG9V1hcgPDj6iuH-FSLWGWnZqMXdHj8r_UPTIeE-8WqpGLHpLNdKzultbHs06HN1zsB67ZHskwRA_NVD47cDZDi7o45yX592zigfJ1RyA1zOZTyeYzSR2I83iE7l4qdq8NKqEUTAsv5CQbNuXT7A8miPCwJe8tkLmLJGqPtzEwu4g6p6E8F3gC6pAXir9C5mjhW7y_WM0HBRFy98kylMHZDl3UgDFel3wNq8eKW4n7Rbodrh8ep0mx4HtIRoUNKVz-gDpweENTanTWJSiRLeJwgDnJXnnsoweWMDx5_0JeRroN_Mw4uzmwQ8eFpDWfTQLeFdd8AEnSh7Ziaq_-aIQk5wOXInMqvB-V3XTsu5sXuB5hjVZBuU6fuq1f_fY6VJQb47Qm7z1mc-aKdqOFYHuardTiLsPNhgKMIUAYfC2u7uCNkGJ5wW9qnSVnKwWvug9ovhF5A5KxZeMmmWgGpw5wDLMiyRfY6M8CmKoFvtyeXuv1_x3vokpbmf9FDmwMBuCN5xP4t8asptU7zHwjmhg_VPCVECxHuHv_mA0ZDEJf0cpwOmIfjw4WzmnPb5kL5MPMLsmAbxe86yQpAnOsi5WUFdbsAxjUXm5lUZYfMMiCJZF1cmpw5IT5lstfd3ZykWBV4TonFmnB8MEz7Pb-f5N7x6P3E1P4Mg5ECELN1BDZ4NjEbcFQJxipcg72vS-7eEPVDjYymXjIigTSq2baSlbLoA9-CFDvotKsY3wgRoSgAAKJ6VtWyJUoJ0aR6-LoYfWA2RJ_yK1-nmmGRsgMbvRAcuN0f7VNfHCjhaH5393XyXHkGFF1lDMJmXLIWo8_xW0qIeYerbmIRWjaoq5Jriejt_Y2lNkQdY6XS5eHawV4IVZ8Iqd9XyChlyelzuF-InDOZSf5WUlEGEFejzGxp3mgLhzvaDD40kSCUb230icjYngX-srQhqs0bT7LBHZzoowOyjHmEyRjKadcZY8yxo92_bmbssWQDrvb0cc8BPCrqb_k53GLN-B_7hj-bB3YBva-Irc7O0NR-VJycczcMqvcNwq5cIr41P7QsqgPSplHFEbcephzl4vmRCeCe8Vvgj2gTkzjUHXOvV_CKbE2hX2IGE5SzfZsvy5-Cpx06o9ZQLktF7a7ta99akvK2s1IVdFQLY90_FSLX8R6OW_R2st6efvSwuBz1go1f1IpaYoNjRnHNxj-_eXHrrOX0mUXAa6qP_U6NA)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaScOgOly6EPsJvnjxLMllzrKGa9hqnCi59hyNE9DzIqjkSpuY2GS-bhMHjTxeypiRy9l0v4hnqjBS_rphdNiA9h4Ullqw)

**clogin** is an **[expect](https://linux.die.net/man/1/expect)** (1) script to automate the process of logging into a Cisco router, catalyst switch, Extreme switch, Juniper ERX/E-series, Procket Networks, or Redback router. There are complementary scripts for Alteon, Avocent (Cyclades), Bay Networks (nortel), ADC-kentrox EZ-T3 mux, Foundry, HP Procurve Switches and Cisco AGMs, Hitachi Routers, Juniper Networks, MRV optical switch, Netscreen firewalls, Netscaler, Riverstone, Netopia, and Lucent TNT, named **alogin, avologin, blogin, elogin, flogin, fnlogin, hlogin, htlogin, jlogin, mrvlogin, nlogin, nslogin, rivlogin, tlogin,** and **tntlogin,** respectively.

**clogin** reads the *.cloginrc* file for its configuration, then connects and logs into each of the routers specified on the command line in the order listed. Command-line options exist to override some of the directives found in the *.cloginrc* configuration file.

The command-line options are as follows:

**-S**

Save the configuration on exit, if the device prompts at logout time. This only has affect when used with -s.

**-V**

Prints package name and version strings.

**-c**

Command to be run on each router list on the command-line. Multiple commands maybe listed by separating them with semi-colons (;). The argument should be quoted to avoid shell expansion.

**-d**

Enable expect debugging.

**-E**

Specifies a variable to pass through to scripts (-s). For example, the command-line option -Efoo=bar will produce a global variable by the name Efoo with the initial value "bar".

**-e**

Specify a password to be supplied when gaining enable privileges on the **router** (s). Also see the password directive of the *.cloginrc* file.

**-f**

Specifies an alternate configuration file. The default is *$HOME/.cloginrc* .

**-p**

Specifies a password associated with the user specified by the **-u** option, user directive of the *.cloginrc* file, or the Unix username of the user.

**-s**

The filename of an **[expect](https://linux.die.net/man/1/expect)** (1) script which will be sourced after the login is successful and is expected to return control to **clogin,** with the connection to the router intact, when it is done. Note that **clogin** disables *log_user* of **[expect](https://linux.die.net/man/1/expect)** (1) **when -s** is used. Example **script** (s) can be found in share/rancid/*.exp.

**-t**

Alters the timeout interval; the period that **clogin** waits for an individual command to return a prompt or the login process to produce a prompt or failure. The argument is in seconds.

**-u**

Specifies the username used when prompted. The command-line option overrides any user directive found in *.cloginrc* . The default is the current Unix username.

**-v**

Specifies a vty password, that which is prompted for upon connection to the router. This overrides the vty password of the *.cloginrc* file's password directive.

**-w**

Specifies the username used if prompted when gaining enable privileges. The command-line option overrides any user or enauser directives found in *.cloginrc* . The default is the current Unix username.

**-x**

Similar to the **-c** option; **-x** specifies a file with commands to run on each of the routers. The commands must not expect additional input, such as 'copy rcp startup-config' does. For example:
: 
  ```
  show version
  show logging
  ```

**-y**

Specifies the encryption algorithm for use with the **[ssh](https://linux.die.net/man/1/ssh)** (1) -c option. The default encryption type is often not supported. See the **[ssh](https://linux.die.net/man/1/ssh)** (1) man page for details. The default is 3des.

## Returns

If the login script fails for any of the devices on the command-line, the exit value of the script will be non-zero and the value will be the number of failures.

## Environment

**clogin** recognizes the following environment variables.

**CISCO_USER**
: Overrides the user directive found in the *.cloginrc* file, but may be overridden by the **-u** option.

**CLOGIN**

**clogin** will not change the banner on your xterm window if this includes the character 'x'.
**CLOGINRC**
: Specifies an alternative location for the *.cloginrc* file, like the **-f** option.

**HOME**

Normally set by **[login](https://linux.die.net/man/1/login)** (1) to the user's home directory, HOME is used by **clogin** to locate the *.cloginrc* configuration file.

## Files

*$HOME/.cloginrc* Configuration file.

## See Also

**[cloginrc](https://linux.die.net/man/5/cloginrc)** (5), **[expect](https://linux.die.net/man/1/expect)** (1)

## Caveats

**clogin** expects CatOS devices to have a prompt which includes a '>', such as "router> (enable)". It uses this to determine, for example, whether the command to disable the pager is "set length 0" or "term length 0".

The HP Procurve switches that are Foundry OEMs use flogin, not hlogin.

The Extreme is supported by **clogin,** but it has no concept of an "enabled" privilege level. You must set autoenable for these devices in your *.cloginrc* .

The -S option is a recent addition, it may not be supported in all of the login scripts or for every target device.

## Bugs

Do not use greater than (>) or pound sign (#) in device banners. These are the normal terminating characters of device prompts and the login scripts need to locate the initial prompt. Afterward, the full prompt is collected and makes a more precise match so that the scripts know when the device is ready for the next command.

All these login scripts for separate devices should be rolled into one. This goal is exceedingly difficult.

The HP Procurve switch, Motorola BSR, and Cisco AGM CLIs rely heavily upon terminal escape codes for cursor/screen manipulation and assumes a vt100 terminal type. They do not provide a way to set a different terminal type or adjust this behavior. The resulting escape codes make automating interaction with these devices very difficult or impossible. Thus bin/hpuifilter, which must be found in the user's PATH, is used by hlogin to filter these escape sequences. While this works for rancid's collection, there are side effects for interactive logins via hlogin; most of which are formatting annoyances that may be remedied by typing CTRL-R to reprint the current line.

WARNING: repeated ssh login failures to HP Procurves cause the switch's management interface to lock-up (this includes snmp, ping) and sometimes it will crash. This is with the latest firmware; 5.33 at the time of this writing.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU51MJPWNnt9sIgA-UEcnHjol1GqhCvgGZOtp0IUHgK6a_ghJCWLBUuMdm-Wof4Y8bGzaFkvaop-759pcXw_0KNRykIZaabOChlbNVokEtLwCFCDYrf_lJyvldxB6PYzMFiazr7lIMOwiUS4j3Tae47SlDStwKa-poYp7cTfcniRh-jK3MVEB-UeeGYkZYpTgccjRXYOB4G1ff1W3GWEvU6Cc9RZxUbBeCMy0ji_mS-P0pNJJ_GqgqCfmu5yDkLp_I4ikCUieRwnAaY-dIy62SS9pDsezCmMUCAiZP0QSTasjR7M_3HkF-zcZ4W2hGT1lrjPo5KaQEgc1DLGrzDl45sk387-UC-d0pc9k6LC07sHFRfT9H40XmPdyC62fG7cHXvFlvHLCUsjLpQxFywhSW9fk-dv8icbcpJGdMWVZR28dKrxUOUl32P-LAzI32hIRqvRYDIOpgxwJq1D8hu3H0KADOPwCA5jKKG5kdjDJA7g5yKF73XTExL_QrP7ep3a8UbM6VPZ2NZXwWGC4cK6eUXAcESZLq9_SLRBWAeq6CsZAIq5E8gonIwinSgtFoorW0aoMnge03WjQyY1jszvxCho0weiecP8AULBSDSJ8B-hDuCnIUtFCHEtz452rnp4_WGgX51ERlF5w3P2NFzUXdOjGkwXIdPYFKEHbjLn0aQkfAiWSYnK28fIH641fFXnmFg-vtl5aw6UuGqdq26f2U7EeT7FV4UPTSfbvwDgXLBtGvLauC6KMDJKiw0T92zzT9RQbUx60CQAtE--xSRsE_SqyoBDPKZQ8gwGb7DiRVtpxLUVTcIo6kyTQtfdq-bHdtc43tL8Nzpa7Vcu_VjwmBITlXjoTpEpy3DHaWh477ZyM_778w3dgKVq2495nILbJsanOoUimNbtLd8cU9vsT4YzCW1ez48n7kkrPSkvEalMwLNdYYdW-cQp60sYiz7jgz_6IgX_hdRHKI-q380BebSTOc5_O3yFDNMuaQpFprJlcAX9OxMly2DgYgEKOGu1D7_fWoY81yKmGJgjwKYJjMApAylvpUNDKm3KG1V7MAZLSojeXGs2BCipGFEHW7xZMs5kgCAusj99ZpmspIQ6eVN-d4GGpy1z6wYkYHZe3vj0xQYN19Y0lGrfUD9obVs8hBV0DaM6omwLhi9HZuIqQ67yi0JRyTy0canz8vzX33wvpTdFLXEx82S6BbTA_Wo6sqDHTIdlFxxmCTZcnDWehyJVui1ZAn7CI1s7lX6heMrVW7shbcJxhtMUjyrXl09cBk9JhuwQ8ZPct0TEAOcCcMG5h-GiAVaCD_PPwYt1ukCKBFJWZMTaBFTViWlDS0PmJJ-GQCmiHpsBGefF7Pv0egVxmTTRB59asYOuU5W41TgmZMXrsv3eAR4O8F8RVSlRKnfubqfRbsQDVkXGttc4B2jmFmsBQv-cvLlbBKPs6ZkfSkGYcy1yPrWmf4yUwCKlVuHGpgzMKspXYYc7zhLrSe3jigzzg6nFFE8mdN3Y0v4ycAo_wn-r5SwWULHlRraJB47Yk4htX1ZLUM8T8duq0aPezqaa6CMKCTqm2LTQ7TrdMSsu6PDf71io6nuobh4xFlgpTHSPG44-IReT_r4tQfU0f8VFfLIACReA9qhN2yZzd5rlGenRC-M4Vrh5wy1RPHpVQCYZzZvpCNtZ4T7Eg6EHdYI2rsCG-lTz9LMSCOuDHkCTm8ap_0_t7E-mO-A0ueMu9yDs2xVxp6p2iAlmjCdfEFSUxF3jYPA6MIWuViuMsgZYVnGP4cD5UwdR1Lx3QB3FMAWO76jtKzyKiip7OzbWIBtv7yIotsQ0nmeLnlN4ih69nvFZUzAMb89mCB0N0nvz0gj9SnfDhwfRuvFvW1AYEgHA88Mru5KxbjWki4zAFHod4f_jznLo4cLh9AurSB_kiQdknn696bFZUSucGk_tr2bbQZwTvtM9486Cej2iANRLnwpWDQrNnkpOiELWJdVz9JPPsdCKSapt06S5OQasn3nSlblck-WzyROktPaBHzyBYMBEBOu51yO4HTQXmN7gZ19kbS91wkg6P3p5SJZJLhuZ0AZczhWvg0F1zFVvYBf9x7rteBOyqv7Xmg0zxiAghWEAEiF6oaKOfoqTkqeE93ZzAGHTSyZxEXDkQ6WDeg1g8i4OPWU7kYVSXPl8C-T8eoAiG2I5wjyyq_wO6h7ZeqwrdA2nlmYPWdvvcG91Bi_tE1KSKQtXh5z4Ef1WqQe3E2OfSqjG7YjM_nWM9sErfaBDW4okYU29FLRBHp-xuyP8v5btBe54qqBFE_5lml4EUdbQY8UnC6m0I7-PIljhgrM8YNGJrDjcGP15zMW3TTJr_I5ZD26xA3-FTwzJQCejFsaGasRM42d9vmrKaa9o3FKgmUsuAlhUPfzaHXBT_lrecJ9hOMrvvKQuKpbHQ1uo6nafPVAnM0vixakLz53u1pt49DDMUUxkzgYKHXb9kuF97tpxr1z5RGE58V5lVvXoVvxcsbxVjWhSg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaROh267YjJ-j7OANHC8Jg6xeJjb4TCnkXr63i-2gZkict5XuAAsbHlL3vBhvP5CqjgVS7JDTiJeEGahbvdCyQiKrccD_A)