---
title: "openlog(3): send messages to system logger - Linux man pagetemu"
source: "https://linux.die.net/man/3/openlog"
---

# openlog(3) - Linux man page

## Name

closelog, openlog, syslog, vsyslog - send messages to the system logger

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A1EhhdZgTgo96wnEUam-iiIxm_jP9dcEREBhNpwNWrwqMSR94_u8I_-xPI4iwt1RaOa-lIZ4_1Xmpo59irpoMOZGAU3ec5aIK8DpJr6FoPjNYuOS0)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstTS6Z74PPyP8NEblBU5g1y42nIgP4b1GhAoIteTgEO6TsDzOqo92Zz_EyiLCXKxL5i-z0KW3SBHmGwhIpI3nYhguZAzZet_xeHaL-ZmT6_LZChB5XwVCN__2Tqplj74EzmH7ePW_lr-WdWaDCDZydQjwoSpPBKXp1HspgT0caibDkVvdEhmJMfTDxvn4hb2nQ8S7yd4hWbwnhy6SY7U0GJ8342fgiNQXm1hkCmiW6Qckp8Lpq5CZejQUopEpG3An3YbiHEE4hwH-NvEQg9KfOUoxGfwN3XBAm124uaxXD57OiFVkhBJ7djgrM5iFmEqcUaiAv5lqY2ktNLoLxf4vxZXIDJiAZXY4eMVT9kthRz-SEuKqRV_hN6qT7vn0es70KfosAQ2DfOBGTAsjzfAtZaLZCnPmp7T4l-UOJjmfAQ7-uakE_RZ_liPLXzXKkZc2fU5qzFNGqtkehRd8c4FOwK2ccEgUsJmyjKiVUx_UITXnCgETdEJtRmifmBRbh6tsh_8kMiNG_hqYoZJj_XlE6U3MvyTG0s8rSa8k1hzHOxJr6MjIGqHVL0rf1wDTNRBjkm3hfwdlHAuiIMF6hz04hQ7z73HU63Q9CdMMisp3DRFtmzFsq9lZRdXhW1UfrKt_Bpwc8nE216FL_17aIb9Er9ariBpM7Jo3uoRgOLAfHzTOICFb_vGpWi1j0V5xM1trCHYDeBpIP7XWjcrUQbmo_P_Y0cS267q5iVwL8v9dxQJoyAccm0dlDT7Z9F3b7nSl1_AOZdXlMgQurzaWUh5sHAfxjOD1gLgK9DI__NsyOBB4ciSZ6aWU-ie2FY-DQmLZz9KPYI6xD16WY3sIi3iTD5Tc5NnxjXYDxuyKnSyl8RFzCFjqfeh3hmm20ZBSmP0qU-bRPKVEQfxtWPuqIexbC248zI2j-iGpxcbHwl5OaQwTrOOugWub7CldLJmVq2aokEau1_Q06u0z_TklXtZ1yKqCCm2hZDU_k7R33B3ChiK8_x0ydVKioiVJLfT5AMk0aB1Ybo2BG4IJYpDQ4M85Kwc-gTzYOKOMZiVlYXmOces7YXYGZEcJ3jZeXv6QTOCqM1h2cs0_04gHGRlq5XOpxPIohvcOhnkyr_m12lCOCOiGG4Wbs1xDyTyrkhIQ662OfPME0KW96uSgGS95BBzTQRYo6g8qIKQ00u1kuxvbO_z4eaKfpnm7sGVdF6JrmIDrEB0CUx_S5l4YVoOvOIw6QJ18EiSCrVrfEqhwWJ_B0JqHsOLQxWrxE1xCg9Ie8cvtZFem_OD5BWJQjiVyXPX8Zwx8siN4f94YrL0CyOapF8DUwBbai4FhHuG3lsg8ygrXW6RQYPNMyR1CtfCHjbEYhPpBUJPGlenSLE9UPVH79sOpQJFZBqUwfhf1IavL8EAHrjJNUBoWDUZepWG9rmF6TstCe-Ip4hSduj6SaocbcOKZMbzoLMnSIDbZ-x9UjjeOOlHxWLxgtiYugxwoPkU2wIzYxlZTfaD-cw6EEpbbYOBUq8pL2UtMs36jSxg2s9hZVoWmbAk5qrMu9u1a34kXEZs-1nZ4MRk1XOA_SLSUqq-UgxuHjpa-hReEtFFKi6QeSGGPqAsD8R_V1jANyjj_zQ&sai=AMfl-YTpwwXtRh5vKJ-BpL1kH4thhZnPrpIdRi_HOtR894un9MbbAmxL-Ijvbr9vZgKP67_uvAEQIqwT5TrmW2Qxt2QDKzO3Em6EFKtxM14JAY_XNXRI8MLAnyKa9VRjZvaQSU6gxADKuo_vwz57T_AhGl9vwCXooJlDFZVj8oyj8m7QKlHK9CucbFBIHAFTCGk52bxqPRn5i0SM3q8OuVzeym2dLq5B_1YHbLrTnN__x4FmV-sgTi1nh4K_Cz4LGO8btLjpRSMGdcJivmRABlVyshfLBj_qOgAvr8xxRVH6sc42b1rx2pKwsmy3nuQg7acgBLsviSxVucb8I5dS9R63Z0lg6PLJ9Xb3_pfGSUfiy-h7lQbKcbiquE8zOOxVP86NXtjlrCMd_l1bCH7hGkA15Rval8_t66lpYKG9Aw2rOExoFVcMCmJrP0saw__FadlzWKfqyTacG4fPmIu_CQtH_Hdpb7QFhmsiTNBmSXf9ViwLgx9fDo96UO9DnmKrb2ZvyNINXvKbl1I8vKdTApnhGkxbBd9fVvE_u-HwCGBsE5ntV734JBNUQ1tagvte6xOTkEe189Fs9vJuNoohPVobKqYmpgb0nY4wPzz5NKY9FR1lbvv8gHXRH3W3jCmdxf8KGbM-3ji3RNzaVhj2_hW6-i5vKx9G46i-8YwDcELMDVkkZEmx2VVRrOxEcY5YqTNlTIUSvovacngZtVbcGvNRJtKQd0_lRBNymbrGDTAmJxhGbnwPaJwaENTKloXdV5iPuBc&sig=Cg0ArKJSzLezMhR53q4c&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXlmVJh2Mp8gI__qJmBRBf3IhP6zQsaqvItnUhRvE72Eq_I5CYF5MSJu4ZRLVSFpKjgZsH7AgDKHR-Dp5LGUZelakMn-4wOmpVONwrxNoMJmOz-zK_vOMoJhzuocQohuqeFJ3k7Lg2-l38wY80a_h-8a7lf0BSTtlE1Si5ApJtW0ZWdTmznnh5yrHtQkHstO0JMIFVzeetELFwkHw0rEdOr41iqtCV8UeTOdxIdkYLGIVbCZN_d0uehA7kTOH4QBoP9zfp7hP9sh4oGj-fIXZYeST721Tcnt_OBA8dd8ie28Tzh9zMwHb7_R4u3zeEpHGWxa63QXQAZ_EU8RAxUPrxQXpMuPu1An1QYZmLVFWxtK60O2frYUyiswPReqn4FIhfuCx093O7G-NDjZ0X67VWvOx2QXD1EceH_W5cLdJBqQEP2DGq-BDpaYcteAaQAQQoSWEGdYla0JKqRdhAkmgyPCiQKyJLzfjlwBSIQs7ee_d9I9Ly5aQxKB-o_hiMscat1cftQCjg30qwRLnZMYUq7yz1k4ehknyP9z464xboS3Nb58GEZ33DNgmqHK0fSTOfRwMvcLda_k21S99teg4-scXgYzVnLlPLJ3BfaWDVA6SZ0aMoelgMGTvxvXkUFm5x5jmbhgFaVXp5d3DK7ggJZ3L6YqnxlzX7ZYivhmLpDHkYzVE9_Gu0vndVgsvBizuAYf_0ui-Z8QGDcwPvDTQT8ZFGAoqzqWcrB4P_jP9l7KTkEDSf3PjMr1VGrADAqQAKGjXXqoned5-yz4wjgE8bojpEHaVTZGOfn7OidFJqaMfxUyBTYJlEeeVoHLbgsFJca_rgQK-Y0c8Y0pe6fD2PVudmG5ZsGKznmoOMMVljVr53L_rvrjbzZ0PJ5erHw_fv4MfARJfkIt79I_wPjRGHNzTTCciah5akAyAbIn8JblUsQ6qf33FP-Z8Juy_oywYf8G26ru9iEBh8fJGr11-h-vrT0gzrlPZB06BMYR-fGUmhz5qbYNat_EP9uyKCRFD_SjUlHEz8WmqEghM8tFIa3jkj-RQ3ZaqhxT2_LkFOlJ2ATiIjwhvwat5DZ3mgi0V28S8qwBAKILFVMV7bUXq-czkCV2DSFPH5LBtCjLR_ieVqaX2hH8u5kRwsBK9nPDEAvpuk-g_0uPck6xDBW3R-q7pFxZDBtJ8OzEoCuDWpm2dWKGgKF_GelpQU9Uk2wEZNHeUwIV41A1HtaWibpvm7yMS1FhjrYP5a5d0fGTzPvXdgxqQ3X2FLxaB64c7q8vX-XNjq4DsPoovye8bfT76CG-5EEFeL8R0AjX18bjh4iUvAwQ2WIEWCzXK7SoArVQtOCPUQ3rNxOtHt1ZSrxDYlr7ruptyg4Ux8YZTWRDCCNm8uW_SH5u7DChLRTUn7d64ZsqvZ81Bq_WYFUHvcxA4uhAHY0OZhrwiqcaxDVyan6JhILCu20ll5SO4YHtf8n4fF6zPqPRwOKFcwp2TGcb5vFw9ew1zPD9QYPyLbB98Z9TiqIlIAb99hRl-jnXprr3G1E8omsMJEOfMDdrY4b7A9YBh0d9pGhE5om9t-bPRhhfDURRAHFocZnPfGijZhKZMrgmlO77GDNnerKEBvw3mijUAMcku2HrpjDCtV-3cGWTu4c1vqer-tNwDH8r_R4SFNA3C4wwmy8t9WPHFci9x2esp3VQ2oBwwqZwZypjEtHeHrfW-awlB9UzeTAH-UJI0cJwwjNSGF_R9tzSOGEegWPEhuoAhEQXpXuCe9A_2jH_NY1nMtEZY9T9X6TuWRPePKX5zTK7J_FimsxFNehyQSKDOGk74zlSZmN6QXf9n3HBHEVKeQEVFcQ1SGDJeu1I9h9xXSameg7SdZ068zmr1L_kfHgTkS4_SardTTPCDFDIcTqdXviae1tfFXnsYSQ9XF_MXXJmziaZa1ROkvqOQPEE6vfA4GR-247LtQk9W8b5H7ObP4dfre89I9F0HNCw7R8uekghbPprWw3FhjnPvIedzb0EE0qayeLHeuqHAePG-pSTXUQ2TE5nAL2rk97DaR4T5nRK0NKWa6s8ao1b-LkRz46gQqBQbaaL9G5pGiyWeWpJq0w0kU65dYdC7DXSQozXXjIQSI3X_yKjbeUcHiJNE4QAV0FbKl5IOU1HVvnH0ZaNOLf_gvR2D6oFKGfXkCDSflxxezU0cVWgjz6kJCa-voqcLDfbwB0BzPCZuul31v-O7A5S6nrnENi-vIWpCYYB26ACOmewErhZpjY3TeRu11IxI4lBYMNGmVeso_AeK-f9fJZ)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQnOjcEyrKv1KppKqsEpiS5PfJASfdB1rfBNLmgK1inPJu3qs1Sky1G2vCgkD5MiAFlXksuYG03bJJc7coQWCDhaBnF9A)

**#include <[syslog.h](https://linux.die.net/include/syslog.h)>**

**void openlog(const char *** *ident* **, int** *option* **, int** *facility* **);  
void syslog(int** *priority* **, const char *** *format* **, ...);  
void closelog(void);**

**#include <stdarg.h>**

**void vsyslog(int** *priority* **, const char *** *format* **, va_list** *ap* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**vsyslog** (): _BSD_SOURCE

## Description

**closelog** () closes the descriptor being used to write to the system logger. The use of **closelog** () is optional.

**openlog** () opens a connection to the system logger for a program. The string pointed to by *ident* is prepended to every message, and is typically set to the program name. If *ident* is NULL, the program name is used. (POSIX.1-2008 does not specify the behavior when *ident* is NULL.)

The *option* argument specifies flags which control the operation of **openlog** () and subsequent calls to **syslog** (). The *facility* argument establishes a default to be used if none is specified in subsequent calls to **syslog** (). Values for *option* and *facility* are given below. The use of **openlog** () is optional; it will automatically be called by **syslog** () if necessary, in which case *ident* will default to NULL.

**syslog** () generates a log message, which will be distributed by **[syslogd](https://linux.die.net/man/8/syslogd)** (8). The *priority* argument is formed by ORing the *facility* and the *level* values (explained below). The remaining arguments are a *format* , as in **[printf](https://linux.die.net/man/3/printf)** (3) and any arguments required by the *format* , except that the two character sequence **%m** will be replaced by the error message string *strerror* ( *errno* ). A trailing newline may be added if needed.

The function **vsyslog** () performs the same task as **syslog** () with the difference that it takes a set of arguments which have been obtained using the **[stdarg](https://linux.die.net/man/3/stdarg)** (3) variable argument list macros.

The subsections below list the parameters used to set the values of *option* , *facility* , and *priority* .

**option**

The *option* argument to **openlog** () is an OR of any of these:
**LOG_CONS**

Write directly to system console if there is an error while sending to system logger.

**LOG_NDELAY**

Open the connection immediately (normally, the connection is opened when the first message is logged).

**LOG_NOWAIT**

Don't wait for child processes that may have been created while logging the message. (The GNU C library does not create a child process, so this option has no effect on Linux.)

**LOG_ODELAY**

The converse of **LOG_NDELAY** ; opening of the connection is delayed until **syslog** () is called. (This is the default, and need not be specified.)

**LOG_PERROR**

(Not in POSIX.1-2001 or POSIX.1-2008.) Print to *stderr* as well.

**LOG_PID**

Include PID with each message.

**facility**

The *facility* argument is used to specify what type of program is logging the message. This lets the configuration file specify that messages from different facilities will be handled differently.
**LOG_AUTH**

security/authorization messages

**LOG_AUTHPRIV**

security/authorization messages (private)

**LOG_CRON**

clock daemon ( **cron** and **at** )

**LOG_DAEMON**

system daemons without separate facility value

**LOG_FTP**

ftp daemon

**LOG_KERN**

kernel messages (these can't be generated from user processes)
**LOG_LOCAL0** through **LOG_LOCAL7**

reserved for local use

**LOG_LPR**

line printer subsystem

**LOG_MAIL**

mail subsystem

**LOG_NEWS**

USENET news subsystem

**LOG_SYSLOG**

messages generated internally by **[syslogd](https://linux.die.net/man/8/syslogd)** (8)
**LOG_USER** (default)

generic user-level messages

**LOG_UUCP**

UUCP subsystem

**level**

This determines the importance of the message. The levels are, in order of decreasing importance:
**LOG_EMERG**

system is unusable

**LOG_ALERT**

action must be taken immediately

**LOG_CRIT**

critical conditions

**LOG_ERR**

error conditions

**LOG_WARNING**

warning conditions

**LOG_NOTICE**

normal, but significant, condition

**LOG_INFO**

informational message

**LOG_DEBUG**

debug-level message
The function **[setlogmask](https://linux.die.net/man/3/setlogmask)** (3) can be used to restrict logging to specified levels only.

## Conforming To

The functions **openlog** (), **closelog** (), and **syslog** () (but not **vsyslog** ()) are specified in SUSv2, POSIX.1-2001, and POSIX.1-2008. POSIX.1-2001 specifies only the **LOG_USER** and **LOG_LOCAL*** values for *facility* . However, with the exception of **LOG_AUTHPRIV** and **LOG_FTP** , the other *facility* values appear on most UNIX systems. The **LOG_PERROR** value for *option* is not specified by POSIX.1-2001 or POSIX.1-2008, but is available in most versions of UNIX.

## Notes

The argument *ident* in the call of **openlog** () is probably stored as-is. Thus, if the string it points to is changed, **syslog** () may start prepending the changed string, and if the string it points to ceases to exist, the results are undefined. Most portable is to use a string constant.

Never pass a string with user-supplied data as a format, use the following instead:

```
syslog(priority, "%s", string);
```

## See Also

**[logger](https://linux.die.net/man/1/logger)** (1), **[setlogmask](https://linux.die.net/man/3/setlogmask)** (3), **[syslog.conf](https://linux.die.net/man/5/syslog.conf)** (5), **[syslogd](https://linux.die.net/man/8/syslogd)** (8)

## Referenced By

**[mimedefang](https://linux.die.net/man/8/mimedefang)** (8), **[mimedefang-filter](https://linux.die.net/man/5/mimedefang-filter)** (5), **[mimedefang-multiplexor](https://linux.die.net/man/8/mimedefang-multiplexor)** (8), **[strongswan.conf](https://linux.die.net/man/5/strongswan.conf)** (5) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAOy2SDBAJng135-cbEH87c&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)