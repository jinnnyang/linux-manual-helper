---
title: "getttynam(3): ttys file entry - Linux man page"
source: "https://linux.die.net/man/3/getttynam"
---

# getttynam(3) - Linux man page

## Name

getttyent, getttynam, setttyent, endttyent - get ttys file entry

## Synopsis

**#include <[ttyent.h](https://linux.die.net/include/ttyent.h)>**

**struct ttyent *getttyent(void);**

**struct ttyent *getttynam(const char *** *name* **);**

**int setttyent(void);**

**int endttyent(void);**

## Description

These functions provide an interface to the file **_PATH_TTYS** (e.g., */etc/ttys* ).

The function **setttyent** () opens the file or rewinds it if already open.

The function **endttyent** () closes the file.

The function **getttynam** () searches for a given terminal name in the file. It returns a pointer to a *ttyent* structure (description below).

The function **getttyent** () opens the file **_PATH_TTYS** (if necessary) and returns the first entry. If the file is already open, the next entry. The *ttyent* structure has the form:

: 
  ```
  struct ttyent {
      char *ty_name;     /* terminal device name */
      char *ty_getty;    /* command to execute, usually getty */
      char *ty_type;     /* terminal type for termcap */
      int   ty_status;   /* status flags */
      char *ty_window;   /* command to start up window manager */
      char *ty_comment;  /* comment field */
  };
  ```

*ty_status* can be:

```
#define TTY_ON     0x01  /* enable logins (start ty_getty program) */
#define TTY_SECURE 0x02  /* allow UID 0 to login */
```

## Conforming To

Not in POSIX.1-2001. Present on the BSDs, and perhaps other systems.

## Notes

Under Linux the file */etc/ttys* , and the functions described above, are not used.

## See Also

**[ttyname](https://linux.die.net/man/3/ttyname)** (3), **[ttyslot](https://linux.die.net/man/3/ttyslot)** (3)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d208e928136ef3eeefe81d25ece5225b&acid=30919&data=riPY5tsANLmZ5jl8RPSwqwtgVB6X73jo1E2XxLbt9ZUH9WL8NG3qESAnOlI-VFqu2UxXLJf3K4OigFl9arvHLUgiA0RRFk8963M0cJyUAj1s5vQyaqjK_5dGjNjWzE2SYgjwsjEHgRLOk_iqMBj9EBYZsCFxU7MqewcQb8-hCfcu6g8ZxtQZnFoHxIo2Q5Lp_erdIgMHma1a9ORyguQBuWtkpCHYcX_49Aw2TP9m3c5LurEGPCuDAHKfPRP9TcyvzzcL6yupMfEJVN6Cr0CDLGu6TpDcERtH1lYDoZy1uDHmPNoZ5GZAJPPVzAROt9CmV0QCTZ8LCguEBEpV_unMtnfaFGRXWNRYHzZltkei8qTG-in3cQgHDKkV7t19snCZgRM0BqCEcxr34ecLoN40kLl5rneu_nagggf-hGW_fG0bncLhJ0o89PVD48hkexcyeTrxuUGRSmJhI7VgePXiW9jPmZPv6mGHHNHdFfNG65_eqaXszFRj62aYUPYcj_NeLA7NY5h1U2m9V0V6A_a5OvLr7K0HR_U97CW0PwhJ1VHP6ycrqurHTtQEfxs09VFz59U-FOz1lOWBs5kIB8ZXlsO9lDgLkgRvy3cvbuROZ4nAkGYwfwnTqVMbTIBs1yDaWAyKL10mpIADP08ZHwdtQPRI_QNw6lGkwwvpgKvZzHfbEtk9UIeQpRJofcD7bdb_SQ88KiS-zKQjbo3_r5CPFW9WdwaA3m4nqEuiTClxQIwdYaUoWg6jMtbYGy_LV71S4OihyDTe_chIFfDWg4p79yoI8hbm38KycRUtdWjNNuWU46_mltkJt3FFihNQEjGDGugCgACCb0lP_5LLLptr4LPOGCqLdiUPm22PcwYyl3k4nBhjbYkqxfB0GcvvCSeTnAn-f5eoHt1u2NyTJFIkyhapdVYdnIzXsI3ks0cHvrxV_1L2H092KdFKO7dzNJyFjcwzbTHyjEjWBw5ZkTg4nDy0Zlo3Dq5-Pv6spdE2X899W6HRTNUNtn5lqKsTu2WpTuBhol7Y6xc6csbzfN2Q4Fht7wFjfYu-SoBAju5LYcBIzuda0nLZ5tWx0AxH9Cz4BIRl1wheecDthCeMkM7nihUa95KQX162UnSrKzWdXhQox2rLcpffVav5r8-FebXFlM8s0VQVaZgH1SIKGYnKgRv18FLnJdd4jbcTmq8IagWkJoII-Yyfo8XwMQEPtuBFrpJzJVJxGwkbuxFP-EBuBK0870IDSydHiiEPqMm9ZvQSfAhfKV5fRGOJzOJEXKhatYsH7420Jry3aV1PWifK5uc0LToVh4tMBkwK_nDtRKxBl9qGHN4kI8tOgnJaUV5Gs-sF7ydxOdbIZ0IQzl6yclDBVqlZevKsjZnZB_chPpmzIOww_q93hU21NSwwpeAZj7H886tg9hy0wgCov-csxYorpN8hX2Yjk_HNH9eGhGH6v8-j56mgJEAxNeJRDSU9uPAkiwav6wxbN85mbntuysp5nsb23GYHo_t9PKwJCxtQtRnWxLkoorFWr18t26VZsdVKErKZlOg00NVXe5EcLBr6k41S7uaGl21KM917XBKy7fb-dTTNc9hzcFX_RaH-VXV38ZuJvwhBdBSwMEq6i0fkZQ1cRIY3NMUpk4CQ2LES92iQbtR__HoOeZIM6Jiq8BlEP-KBEIIpx3c4LY3Aa6BRAOsl9JlO1nizCOmP6CMEAcKANid5DriS80h2drjlTlKwXlrdY4weSGNpVBNn_FBMmrwXAlTzC6DzT-fNcHQiA0bCR--jSP9hw7WIjdgwA5W5avRDJNND6aM_dpMZUkTSQuxZzL2jb7R3HhI2ev3v8Smfqw4R7va4C4FNtRWfT9z6-CpH1oyK5n-RkYXCfBiRlO7D0EQlXS3GEdlomDEW6UjfkGmNnLFcWzcm83chU54tqJdGY-BbNxWtCMIj2lvHcLnE_gtMwnFALxCtZ4YuJT-Pw12JIQx6VunzkgJ6bkJ5cw_h1l98KViwHLsmCeMnxe288MeWPhEQg5kpemp9AqX9GUYP-7oaEY3V_UOkm1DTkNjmegE3mHqlYtMOdhD0MuF0C886SudeljF59VlLPXpjmdKp3pI-leuSp9VQZ7gkHj7CPdcR0CxJeR7_ZlrF3ZriGLD2-W9HsTb9LM-peXbQlHN8tLnnPIGHW_p4C_sKQ6nE7Z__Tqrgie8h01zMp3RGdpApfXRxdfaKJBpjhwIyIvdlYt4A2Mr7lWstNSsbuNzY2qUq0Gfu29NyEg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019099&tid=102&gprice=ppING06LxEszK73IRNHol66rzUD9_aoFr5wyUeipBuo&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCzaYMkX4Cas2bC_y5998P84u9mQ6ltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_QqsLnGR1MRl6vVDHiC0BaIC4o6cefVdx29PvaKEFBrE1spvJJDIb503xiinTtn3cdi-q0HxSIqlogqbj2zNfdetKhflyiHEYAZ_j4rQ9txw7fNUFGVAmxQPRHAEtSNzbFKzK4LDCjTA9ZRZoFuqomIaP8WV01yk1_fk6i7YyGgrErzSczcTBhTuZv5Bo8G5l1mlQe5iuwfnvVCsNUcE2tVoVZisPtH2k9xccRFil8t4VR64d1uSC4pEob8jes0K8mbH6iW6cRn9wcnbJzet9wZt2emRhVKyv6_MCIHPQ3PonkVNvKf1jv03RE5CET9WxdgeTnCiB5TR-xRRoGsladC4Gz0YAGnOmf4tzHooM0oAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYwZGL_siylAP6CwIIAYAMAaoNAlVT6g0TCPCsi_7IspQDFfzc_QUd80Uv44gOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJ76fGSwewzUASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_21YCfSQNuTaGHlnxOh8Yli6784Fw%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d208e928136ef3eeefe81d25ece5225b&acid=30919&data=vxlIBN-obu1pn0n0PoXPkGkTaT0VRl_ITMiQF-aiMYvu2kQppCUwSacYPlUfAlwSHQ1vcT974TE1rWPa7PZzv-tPXk9PkbdcGgnOQKn0GW1MvkPb-3TkukANfcEHQgIv-Bg5QLWxv_ZzmplPWnI_sMhD1XAfiYlDBAIEvkBT39hGKo8fcJ5SB-goDyC65KeE4SZF-ViDd-guUVWHwvye1VgDXe4EVCxzufYrEAIi14Gl3FR77Np7fgPt0vHhu6gG8T0tNckbiGfbYSPoZL5HwA6LS30AzY0NTmRcwHXrsJnCB_T1fet3AB_DUivoDLGZbUnKfSD6msjChhOxNP57BZU14dUb9Lut-n3dV4EMy9AFQpYhvmg_lxlMmWvI79nfVB6zLwIVXKmAVSqM2KhzaZTNNZ54z86dEMjsV2Hu7mNoL7ryNNRXFKNzaXFvIlSsvs1JMmD8uhFz_CfColA1HxfVpKt5t9gNYzB-oLpJKg0KyJvFXRkG7O04NcoJmkVCXEIZsIkSH4dpQn5ETrBnUIvtGmcBx0-S4q4aWTE4cmkWNVHn9GsyxyUhRMCxCxKttZ8gdXwg1Bf_LEeQYT7iajEfx2XEAQ8BK8GLQlNBU6PxHbqv0v8I_B7pxtxZuE7kQ1caO1Vd6UpvlLuyp7Q1LyCYAnxAB5VJabntUOfOOJziivRlEsQ0BFNDgxIpdS7rDEUSMCA-0VMUBNhWeM61j_iX9EOMtwQXYNDltXUMHzjcVyzC6XkuG6X2WF2wbuZAgO-QGUsXQNmFyxLhN_3CNIhTId2Pylc83Fm-CVQ4Ggzw_C9Be69N0aoK17Tgwo1kmsWWFWGWaeOvY_9BSqCFb0bTNcD4kFsavOZ4D4f2mlzd_3sgwWXKpEKqLvF7JgUINXM4DDhwkn1TjLk3iQDFbJrKZ_ojNarKHHVstY7Ok60egFvDd3etTGLVVM6O434Dw_r972n4BsYApwFEvCXlImEWbcx5xZOd0WR7BbNf6BjuEDhta9GcRdWJwdHNQZ7WvzUWKoi6ZZbh_JtNoLYNFApPbBzTSXj5O8FH69Cc_ayZHKsptyvRQRSg5kIVXY1wSPK84EQVsnPShavlkkB0-TFidcNXQhcSxTEsAcQNkZRgUlV6ThGI7bnQHqJV2mgiUBQdnkYEs81Lwz7u0W7MuhIsVFVKC4oxCMohCOS4GHrmVQmirhhYX8hFMACPUlOeV_47MXdTHSUpXmWOYS-9vzLMrFNAROiw8lrr2J7-dOMXsqcT6sSroSjTnH6WCgUcxKolLpJADPbMas176aqojPnWowypp2ql0aFUjRE8tLi-Bw2kSUbuhu4x-d3m0SbrVGJosmmI_fmTK_kVGd8fGnPsgbEuJJZUoxUhMJ7O8ThS7yo6ronNecnKDom2o5czhvN8y0ghmj8nEeBIyiYyyHFpNSVVokX57v8qH3MUg9T685NnZSaZb_tvqv0206lKdxadERaDMKr8_ghJq-rRqNvKF04Wezw7jOJyRiOX4k147f5Y4JodnwOLeJlTpbOc6toP4jACtZSnifIV6zIbf15DIU2JB5zY87rMKMJ-1LfIAt5UG3khgf0A8cemnDjRGlg4BGL4GG5zWlud7OzYWqovE28LGAy2oL0Gtyyrb8YwIn2kHUuDkuZn9HpNjxK2LpMLget4hb9NPJlrNhH5KVm3GX5QcumYHGzz8-RIFfioXVhsvO5nI_mi3bChsKjR4rmBwOaWsR5MMa56JMkzpw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019099&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZD-pSqvkwRB4K8PAXWwfq9HJ1h3NdrDeSAqfvOyHs2XOW3NYRhqcPuCi0lLhZTL78mZNqWmIOz8dwfEa0iSHv-oYBSw)