---
title: lppasswd(1) - Linux man page
source: "https://linux.die.net/man/1/lppasswd"
---

# lppasswd(1) - Linux man page

## Name

lppasswd - add, change, or delete digest passwords.

## Synopsis

**lppasswd** [ *username* ]  
**lppasswd** -a [ -g *groupname* ] *username*  
**lppasswd** -x *username*

## Description

*lppasswd* adds, changes, or deletes passwords in the CUPS digest password file, *passwd.md5* . When run by a normal user, *lppasswd* will prompt for the old and new passwords. When run by the super-user, *lppasswd* can add new accounts ( *-a username* ), change existing accounts ( *username* ), or delete accounts ( *-x username* ) in the digest password file. Digest usernames do not have to match local UNIX usernames.

## Options

*lppasswd* supports the following options:

-g groupname
: Specifies a group other than the default system group.

## Security Issues

By default, the *lppasswd* program is not installed to allow ordinary users to change their passwords. To enable this, the *lppasswd* command must be made setuid to root with the command:

```
chmod u+s lppasswd
```

While every attempt has been made to make *lppasswd* secure against exploits that could grant super-user privileges to unprivileged users, paranoid system administrators may wish to use Basic authentication with accounts managed by PAM instead.

## See Also

***[lp](https://linux.die.net/man/1/lp)** (1)* , ***lpr** (1)* ,  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc. [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU1y1yu2BTuhc-NGGgvisGLERbBTOMPwhpOxj-tA7TMuhNo_NBUkvTXwGBQd0pDtnw5nyYXVKNXEhTHePi59JJjEhCtjPAtQ70y-AbOuUMHKs81J2HIeVFROFdA1GHzh9jAXdvLaX-FBfIVWIfZABz4H93QxvtqEozxr6o1JukWli-fEhnPx-RGEsZN1snKlyrv2HTVK1eKY0GBAOu0iakniqPrh-B0PdwEimaNPOvKfLE00GPJ39l8S-6lLu6eHn1ROk2GTvps5J_gxshF2IxcmXgGtYMVzAyRQ8QyycL6ydCqiPWHLFUVrRUYDX1KG-ebRVbaBcKRTjZswhQaJr-pHFgFYqYtOA6ZgJw-S5mA2WdYIfi9OL6yJRt_cYcjfrJ9MY_tZ08CSkVaRFQBOgIXAaUA1_MOJQCoTRH1rsst5k9ehE3YPjVsfqbb-bzsCoHPXI7l1eXQB2HwHmB7ry2ydFjC6xFRc18cBbi9Mmkmealbop0Kedv-ASmsjLgnQxCps6QanMDAFCKXZCCelKg9ecGp6VZsa2GWIOjRIavqSiwLz2iKvr1QJDU6jebl9HlqOf2qWcx0cHWTSRVCJszPkIu9CV5WyrVlLiOm84nGkFy7D_L4KdMa3yk3nanGki4oxpx_A8IY-BUgs-A74qkBjbgDJMvvUAHwGq_U14XTLyeNVOp3u4gjZMj5RB8QV3lk1zXb-Ajoc3FCPMKWAB_CcYJznD7k_RrbakyWR-77YWiHX4QCKESpHavQhmzLPrcn_sCh_OCf56KkQe2MnQaDlgb5Tz0oK32T5j2_KfS9Car_CQOcUjHtSD3wNr7DinvD_x_riBASvnqCsjAae3UhTgmd7qTuvwRBWdn5--0qEqDTINAm3koC6bLf9mclhHmZYJocBp42lpDYTsq1LhC8Mv83g-yJnlP_8hf7jTm1wyAOSEIfhpYXtNNwcUrMx7-s12hWZR2nl4a9EvX2AmbiTdStDPxTy_QbqqbLtjvzHMyBA_tsVNk9T2FDVXK1lagjOjbt3gRBGN_ocHNDEHS6Z9E-zM6h36n5atNsA78LOVFp3ZOG7bXz0_4olm0NLjkb-PJdgqWYW1IEnvNnn7Yk0yuTTA0nyeSEjnQET2aNrXNO6W0WZqDSzsdHZMlaa_ChjBmbHT_k943D-Jk9eqdsypxsncmBbfCHb_ugyYKmHQyzLUCgHT6eA4z9hZ9BkxeSws4nlXAUqr_kyXoS2gjXLvgRmvB84X9JXKYLzfp0cWk9lMuG0JCguP5S7L1C8EwQEEmgb3CUPmTCJtyo_88Jis9XbOGnbJ9R4ZwfCllnYpCAqa2dEJ5m6SLdl-31eQFJNrtBd6SlXYp7MlQ_UKlAoRyLpYA2uCjltMzDStECHlqRoylMsHP7et3YiJA4RkWeOj7OfA6eEAeLAjgmLpoEXuvmtcPUfQxPzuzXzNbIlOPSVs38K53rfswwhovTJ2Lwb0vVRVpY7U7EnHgdg9dyKaPq2gwNwYN8f5_i519Sg0vKFBcq5N22CIqfF_0gcLiH5MO-IC__aWNl18XlemoyfybHI33sFr44kOlkSw4OKWKD4R0_knAjNMGkF7bnsbLVUnuJThQt4iVWblAR-P-LnuhiX1rMNggQcaGxpTnqSxAlgfD4hXvHSjv4IGWs_cLVSg1oB74hhVQH2xZV8Zq9320Ni6s_xCASaeD_3b-EKGL1Z6OAg5iXS5G44kWqQ34zSDMbgB4O7-UALJ0N4IRjYSz0y7VmzpyufVgXO5-O5JdmWWYZ8hI4WGICt48JjimXg1MITd2K4eyPbYh0cREuycZvFwXHXrdXPAbKYH7-hspxoeJUwgWZot1cOyfDDoGwAwDuxBul4jRg7CTtift78LV-T3PJcgTxgDfkEtFXZhDsjpR03RfOMvp7F6tMtfe2P1nk4K0sjOvBQ29QhCJfwv4ThiaLeHJ3vFi7S0MxBDp1XP4D0uWWY4abkjx6ge9XkXZILuap44uEJJ7UcoW6YEkbBAIlB_PoUE8OXUGP9YdMs37w7iUXtfPuV06jqgRaXOJKQfEMRkL52f2ZSsaWTLA2CF2ko_peY7MVL492ge1w_K8MqSHw0CnL3_BTDgh6mhuhsywoyl5rNMUDMPIU_A8NIN0_BVgVBiYZSxJ2ALJxbbyMq7NpE5l0HGbhlQbL_hQoFa-wBDuKvEV6INrGPGzipIfWnxOH7QxBrA1-GxydWW6b2yIABRcK7gZgcYKZveenqvdVH5DX_sVnc5kZy5RGsn11j979_LlqEqUOP-YR23KSUa7v_1DfhL1_dDO3JEqnEDOfL9tR2N59OQd5oEw2i8YbeShAlWf4OdbQEha_S6s0Lj5NQaWkfaJx0lQBEYMqmZijDbNSOyDDSE69yW9BIfr1UioImf9xbTwnp_2BPjYKjDh34WPi-U99Ih4v0rKX7m9yUyZuAQisekCH&opi=122715837)Learn moreReplayLearn more