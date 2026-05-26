---
title: "getgrnam(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/getgrnam"
---

# getgrnam(3) - Linux man page

## Name

getgrnam, getgrnam_r, getgrgid, getgrgid_r - get group file entry

## Synopsis

```
#include <sys/types.h>
#include <grp.h>

struct group *getgrnam(const char *  name  );

struct group *getgrgid(gid_t   gid  );

int getgrnam_r(const char *  name  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );

int getgrgid_r(gid_t   gid  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getgrnam_r** (), **getgrgid_r** ():
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _BSD_SOURCE || _SVID_SOURCE || _POSIX_SOURCE

## Description

The **getgrnam** () function returns a pointer to a structure containing the broken-out fields of the record in the group database (e.g., the local group file */etc/group* , NIS, and LDAP) that matches the group name *name* .

The **getgrgid** () function returns a pointer to a structure containing the broken-out fields of the record in the group database that matches the group ID *gid* .

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char   *gr_name;       /* group name */
      char   *gr_passwd;     /* group password */
      gid_t   gr_gid;        /* group ID */
      char  **gr_mem;        /* group members */
  };
  ```

For more information about the fields of this structure, see **[group](https://linux.die.net/man/5/group)** (5).

The **getgrnam_r** () and **getgrgid_r** () functions obtain the same information as **getgrnam** () and **getgrgid** (), but store the retrieved *group* structure in the space pointed to by *grp* . The string fields pointed to by the members of the *group* structure are stored in the buffer *buf* of size *buflen* . A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in **result* .

The call

sysconf(_SC_GETGR_R_SIZE_MAX)

returns either -1, without changing *errno* , or an initial suggested size for *buf* . (If this size is too small, the call fails with **ERANGE** , in which case the caller can retry with a larger buffer.)

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cd7271d157d124f69459c26ccd7fa5d7&acid=30919&data=zhtgJqM1OPfeWY-1uvXgPu_CCgEkFutlE4HdOVKOu8bQk3pKHp2b1gjOl59caRHHunnM4D2wu520vkGWIsD_11HXwFiuhbQQr2IF67YGS2KGaA2EKaRe3Tuesn9RdJccAAk6OWkGBWF0S9ynSeU6Bubm8nLzqH4Q_uYaLn56LdYIoCny6lkNEdOcFsaWYANskJ_9O2PbofOz42JbUprY0kmJFwMmt7J6Ultqr1ZdxbRJUI7slbIFUUb9hKeuJh42Oq-W57SB5eO7YzQFuks76N2__MiWoleRhIF0dz5nsu4cXQta9vgNU4EzbVL2qxLsTXtS5lWgDR8CKpZgc7_Wzj7CmoCPSZFV5U3_0NfPN4l8kcbspbUtP7GA9PYeSywzEJu1pBuri88hibV1yZ0c_yby75bCmM1Xdm4PEdaf4gPfKJHU4ehFJDX16Ho--BIPRGuYHIGP5EoENyQpY85gx7-eUrgTdTKk5MBeukmX2T6Xfwx-dJFlGZv_f3KyHYHAWLZV2aGKYtDlcv29FpF4uP_nH7g_6azYmWU9qo9QFhrwDugAovqghDPqoc993eWQv4YoCbkBL-PEciGhH_PTJZJ3jCBR4UsoroPx-PNM9cowTw6xiDCP07LqfdlQY-ZVO-AJZXkGdxnVuLw3_f71zYdsxZMdJjIjxRdfAlJ8SvEVUzCazGqU2DNknAN0Y97oYmIY6ejSJskhviq1Qc7022Q23GXlyBqCsDdF2VE8gDus8lsXJ7YSPGHuk9uj-upC9MPJH9bFaHS9uMzktBrg61x84EsE3wUxdqNeD0miLnS-5UMus3n5PfLhRahDMKYF22i3kwBwoh919si_uS__9CJdZDFoYTFSrzoN2QN08amOCd0plzHOi5ZIly1weq9fz9iBaIEjrWt0rO-1X2BGY_8--WQ_nQW4RfNx2xZKlqhczL-DxQoZ-wk8z1D7spPKTuBQzC4kSbs1AYO15EA15xNtWvx_465O7iRn7emlALPVUA80kj8FpfiTz5rnHq3zIR_ZzKfC7glrmdstAYpZqENjN5KkQ40jXSJxQmBvHS-4BRaTDn59wOyv7MbRz3nGOL9PyFuEtyxVeKaw92sW9_DXDiuVgjgsGpN9ccoFDLcQCA3CurkFnkJ0zWRaXv173JeK7z1c9BrtQSGGf_I2nYBvGJ8Jadh0trlK5oTgxbNj3o2z-VrqYs7j0ZHOAQ7WJwoSAjZDDYkfrtLs7j894Oz2AngJXDH3wsbcAofitj-qw0Pg2pp-wEhRVJzSbdkBYpuVhRHlXby1UFsBDiX7JNYZqY1Ji4ORSxXIXnQIwv4WvHSnWwO-FX87AKLXu4kgiOR1rQ9ecaMbFv5drom9KMNe24N7W_jw0zOmsBSkiAzoRR6SCgo2qXPTObiyOGgpz8LNVpFpOgoIInkJU0uzEdGBfqA0ZnHPJCGBFE0v7zKqrgwvSw_9Dk660IPKC2zq0KlngTmDnZJb8tTTtjohAuCZJMd1DgYdL7u7-iRpAXqF9fVTErZ4StG5G2ywoS26oSmLI-WRyBE-WQnGuUtdaZDyJZTf0EhtkuxmZCG6oSaZMcjVPlW97bMKRo2eo7WivG2s5JMp0BNnnVxen3AyfCVM5DjkEvQzjBiU1tgwSSq5HseLHT67dgBqPmVIaidngJIm_pSDEJgw3sqyktc0CBNzH87b0l8gPhrZYT1mTGalAkXqNtTv9geMSdBmvYS6n9WPlg_ASGN_foXLDJ3DE88ef6aPm9t9R9gTNnqEYGwWj4FIRTU2zIrRXksarXUzux3ZzCPn3ApaFtoPbWQrKPa71kGhGp-9wjqoIxP5WKtn4_TjePoXD2_VxbSj19c41vcLIy_6_NeJ_ZN1cMSWXttZE414owKwCs7D9h4zX79sZj-JbU1_vV5R0Yv5TE_KcyEZYW5dZ0WH61XBb7xkmGhDKgA14Wau0HZHapGKYGVACf6q1UibNohsXiOpuKQ9XDkA-KiT6Qe2MMlc0e_gzA-iLfVNKoGDC1g9ZcUphEHyr6UITxD5Nbq5E6q9xiKkBSO2vnCNrhLKXuwK6g3aChtvdpBSKeCY9-YAYxlnqztKUYy_7cMYlu4O6SUrg8dZDf5f2VsW4ZrlTAtanvj1SnI19ahSr9kCLTB4JuOsKIUQceK1HNEQBZpRZDVuFrG_HqMlpSX2dShJJehKUulaSeyBhZBnZbqSH1oFy3vy1tSfg7BWAdeAGctjnmkDiSnLmn6iz4TCGM64HIMtjxMReQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021082&tid=82&gprice=PD8y3Dk03LjG52Mz4nYjADPWn9i3ZC6HhCl9mTgMPRo&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCNdbFDHwCaoXEBOr3kPIP0-nroAqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTMAU_QSl5Cw0LIuxqQSrXigI_FC_C_zYuUUQUqICdemyWM9QWUbPiatkDaG_Kb5ulWtvWqwvYkdjMh6QtYlicHBLalUyiZgccXWz70hEnR5doLJKkoiRLaKgayjo77BJRCUlTTs8AMkbIRTJDKzIT1t5RBOgC7ze5313zik7x-0d4GJgyCc8tf4yuBBY0mxN4eeL0fHEv5OzE4ESEX7B6hgk5ooavMmdpTEczlMrGkYIOltFEfKwA5f3usJlAFkhAJRi5I2AaM3cA1eW7SXYAGnOmf4tzHooM0oAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY3928ysaylAP6CwIIAYAMAaoNAlVT6g0TCNWAvcrGspQDFeo7RAgd0_QapIgOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJ6iYxCARo0EASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_1pnbXows23QTn0jMQO7sBwrSqqkw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cd7271d157d124f69459c26ccd7fa5d7&acid=30919&data=1dFl483qqlfORD22JGzdAFCfhLUF-ogb-l7gNG0ikq610AaQLMHDIvwxGy2W8RLSsKCEIIsydDEXB0ak4ymwvvmOXuvALMbhf96l4dHZfhydRg1EsnYu09iKX58_sdvtjplbL3AD4DsVgkfhP_83CcdhhSUIw1oeI4fBU_mCLmzbo_V2Tj-W_dkFJOK4oKH9XE7gtdVSxePWPHSwH1zXk7LkUsUdaP_LsysPlckmH2DrR8SegHan3XeDxYoB2wFvbRVi0crIYTj1EfSg6toKi71FSX8LaPXz-QY58QVB5s5dfUHW3Amgv01BBLVVSUHHy_2sycN_74ur5fzttqBHD9-pwYf_vLF_hmUC2SOcEH5LKi0LYkNyFWxpJgAvnvwyv8IdYlsQXzlSN7pJ3aqNvXmtDu28PxKdnBOHw0v3aBh9cezoNWp4qI4uegkmYU-CoraA0SAMLucxn507Q9bCxITaYFLQ-f7kfY4rhS7duMqXOiWhKaiR4zLAlDg-vFFqvu29PL_8urQx7nx7RR5OW5ZiNW0G23JLDJzLR7HyXQbgHHxi-6sMmxW4wkpUZ97dGJJFruZK7QeAa9U_9QUeTlDjwz9Iv27X8xXYSIsWD4GvU4baPeoKS_CLE0bBrvMB0eMcqWE8U5eal6mhBqiHGWsatllCeqp6nY28VrTHOqmTIL2Y29gCS2K43zpIxv0Ro4l9Wk-bYlTR28qvy414HGlB-ZR4Wd8yBzax68n0S6sGglozN0rtMBQI5ekzf_1jnB7v5fGyt-NdPfIzgDiGKLP1hV-DniuILwmGp6iewszRtOdFXpY2kutWG-DAI5qWFt5VZixINtcX4T8FoXNg27lMkOpRbSRgek7ihHDnLh7EEUNet-n2w_frZhI_4qp0aJWgcPwqlK6-XWFeAv2b997ZGfbfeJiAuMpVfsYO-nc2f3xfdlkY75XSl4rBWv8WYY-SSNEQ0b3v9ba2DtzvykWwjPMGxp6t50JLootAGzw4uNaCWkkIC6AF0UzFJ1Z_qwFi-ECdXzOS-Kj43Hvh8s2Q25U6QW-CTP9sFQzRsT5sKSda71sUDLOBspZWz8MxoE6sy3V7KijmXbj5yCR088_ONXM1oQvbRSHQd14tFDp2l0iOcbGln7f5XhnCl2B_y8CJ1eC-NBY81JhS6DE-e0bB9MubQPQhFKrIwp0Dgx7q6RV6YwMoTVu-PdwzXS9yUEs4OBWodwyTShA535MkBZJmb9ECgCibqY0Zwq-M2h1lj7LnVys-A7pYGiMjVC0Dq4pcSCwBli5fwPekY6_TccdPdCWt7hH-7R1HDmqLTU7WMGI1VMhiB9yxoUnQizODSdFSS-yD4L1DfOvY8ryDL0xTQtHUxXqNdplx_-x8JqKoVVZe-VRY3I82am6N6D41LMV-IG_doziF2JqxhUXem-vOmNlenKTf87zr8n4dKvZhVPMbvGujLJKTH3eXVyxJRCioa_pDZkS644xmuocH4iTFuDmJTMV8Y-ODH63S6Upu6E5KZywuQRYuBHOcA8eMlPaek5hqmrnGGD5vU4-6LkrX4d37_iqw8VlvpvRuJORUDuFdY4Nu5WfK9ft-hA-1ciCBTxT_PzV2s41iMlprPbUTV01j8CHYFRAO9baPTrqrVyA12K_5rfZkRGtBHH4uMsxMzShwRviUL2hG4xReiZsF3wkMniqeCzKhwhAHGUecyQqqPO-WDn1xv7In2URvJBuf44qIyFmYXiVP7zvGCg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021082&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS3iAL86YTeCvTDS70k2cu1IkZQX_gjw7dXYVBED9P1lgCE39jP5FR02LEtAooylEgh35nzfMPBA7WicT7pLqWjf1gxwg)

The **getgrnam** () and **getgrgid** () functions return a pointer to a *group* structure, or NULL if the matching entry is not found or an error occurs. If an error occurs, *errno* is set appropriately. If one wants to check *errno* after the call, it should be set to zero before the call.

The return value may point to a static area, and may be overwritten by subsequent calls to **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **getgrgid** (), or **getgrnam** (). (Do not pass the returned pointer to **[free](https://linux.die.net/man/3/free)** (3).)

On success, **getgrnam_r** () and **getgrgid_r** () return zero, and set **result* to *grp* . If no matching group record was found, these functions return 0 and store NULL in **result* . In case of error, an error number is returned, and NULL is stored in **result* .

## Errors

**0** or **ENOENT** or **ESRCH** or **EBADF** or **EPERM** or ...

: The given *name* or *gid* was not found.

**EINTR**

A signal was caught.

**EIO**

I/O error.

**EMFILE**

The maximum number ( **OPEN_MAX** ) of files was open already in the calling process.

**ENFILE**

The maximum number of files was open already in the system.

**ENOMEM**

Insufficient memory to allocate *group* structure.

**ERANGE**

Insufficient buffer space supplied.

## Files

*/etc/group*

: local group database file

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

The formulation given above under "RETURN VALUE" is from POSIX.1-2001. It does not call "not found" an error, hence does not specify what value *errno* might have in this situation. But that makes it impossible to recognize errors. One might argue that according to POSIX *errno* should be left unchanged if an entry is not found. Experiments on various UNIX-like systems shows that lots of different values occur in this situation: 0, ENOENT, EBADF, ESRCH, EWOULDBLOCK, EPERM and probably others.

## See Also

**[endgrent](https://linux.die.net/man/3/endgrent)** (3), **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[setgrent](https://linux.die.net/man/3/setgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

## Referenced By

**[archive_write_disk](https://linux.die.net/man/3/archive_write_disk)** (3), **[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[getspnam](https://linux.die.net/man/3/getspnam)** (3), **[git-daemon](https://linux.die.net/man/1/git-daemon)** (1), **[members](https://linux.die.net/man/1/members)** (1), **[nscd](https://linux.die.net/man/8/nscd)** (8) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=7476175f57c9c775608a3cf33906a774&acid=35131&data=geX_uXXIYLuhuYk4nis2Pesqp5pWIZ4Hnpr2PiMHMrjNpQ6zT-1d5agI53Zl2mDs_t50TYslTO4SPIi1yVFwuBhH0Z8qzHCrFctxZrpl9IX6AweVnOBqRaX0-thdr3ShWT6lehs1n-tfW6L8VO3fQ3-Bs9X5vaB4QFckrHYGHR_SUQ1mymrkzYJ1zT_pdTak93ED7PIcJTa3ZMbcMsx9jWyR2336JzXsw-YJ_F305rhGhKDQo8DbxTsU6rYuy2A-Icj-D3jCxFQSBc0xB21Za8DQtZgXHqw-TmU7HrkyZJcDH7mkeZNGtKoc_-Mnb3Irca4AZ_ISZF4DB079HfSEMxwqm-Z_ICwqo5QS9VasNe9Bi8jhU0LtHRgmdqLH9_xwjhLqQU5XE-heNAiDLn5L8-Yx2479HV4rdE2AJU_Ddbk6BUTJgHt8diABKzDGyxOyCujNClH2qUZwgkp2p3wSfm_FTJ9onGpJVbjDOKE_gYuLyhLk4BtHeT6jkp7q2zyRRAAq2kNKUiMjOnLvvYkA6g2WMuMfVWM4m59VqPytuLxuecxTE1vRfwHSBFyaHTQbdv67tKh4gXrP3tcZyCdveb-6gX_nALIn7_8p6W3BGPh-twA_2GPV6pTitEL8odVOQYJdqtFydUyMXpFA6M1Do3PfaVTjGwRsWh4wmMU79Wdhc66OvLs9g6ogovx6vJokERTIuXXkIEW1uBWTOlivwdqeapaZ5z7eBOa0au3MgLIVbDBInu69MLrjrP7DUloKV8REKRPjyYH1T8JP9G_chamOS40QneNRJuuDO5PHAifQN3rxCBoemNDu1Urqooy0GaSOgL1b5cx1thltGV7p4Jx6u6JnlVYlZi_GOdN39ow_Ei0vZVd2v-e9ZT7zyM_VZo778HMhVqZVB-wr03GSYa2mctazA8o-CULmfBjiyXx61YfIeStAZ3xWgKKuL6tDXsTtSXBp0gdikI-1PmAlxedhfpn_mC93Odkj0_QxTPPRjFiWB4go2rwkErLG44BbwgbqLN5XNisCTVTCDz1MTLNvMSxkDOymN_WuvflnK-gPmKCUeGhyqWzHixEHJu48Zq5vr1KOVTRI3aElGNwQ3lu9HdPxE0offEEjt0JNEfPhU40Z10D221HnptXu378Avc0I5fsAFI7-7dbhPvRYtW8w9FxCfQT4l7jZ4B1iYQxv5Se0gqZziLjGCKM6Y9vd4pY3SRrDtKXAWfXvuGEf2AUzyYkyV5eq1z_1qVZsqhsge-LxKNdcJwH25QQj6TRaEmXn1qHRe3V5-HSgQ9wbt4Qq1f2uVfAjPKt7OdHiN0lP-dHc68GDazB7qrpZBzrXObUxmTWoD0WxOnd8Zn_JhQhQmcfPuVF7O2yB-fTWsvy8GnxAEVAiH-NP7EJJo8ZrO8--Kfcs6cwJ1Hky8ER06uVmhIz3N5QIFIoMAAm44Br1-X1Izls_8aVyAE0FTlyuy0fbcKz-AHue76rDO0TjnFiZj9nlQTHcGuok4ruwQn6ZzslJZosAJklSmWp_SZJUoVFRkE-2VQkxtPz8iLxIOGxYYBaA-hhVT-Qx2h0iqB1Nk1l8OxRX-NdTwK4blKhv2tzoNYHp_NBy6g0ZCPEf3YD3QQqvJvK_fLIv5au_Z4NmGJFJi9iRZbClVvUiiQbOvdZjkKSQ_mKsuBFKAagkMTlhwwNPKoMA8PxPTJDE9lWpkNdtGjQT6Vt_mKOvyy63mQSN5VDQXgXsgLT88ONjxs9qC8CDiEqj05NT6gEStU2rLIz8m72Z0_Mxn19PmXp5H8x8bEUZmdLr7erAeeXzqmjtZ5uLiFVXIWS2ta203Vm0AFdYaWi_jRVbE8Xw0wdPrNZ9r-d9zoDHlLYD9fFCZyAHviXOP4fobzTcn1iqVm5N8Gj9AAH88eY75ngnPSd4ToRTSFAquPDxSPJQxtjMjTpc8P_IN1Y2HH6eleopc_AuZ4auJyTyIutd8fiNRSiMRyOImtJMiog_6mLdVMbWfjNF_i3aQ4BmWqcxU8xjzMsgAlFn8jdeDCH2NFFMHbGf9mKSiCgVSDbMs-F5XAfvX8wiKsCg2bnAB-DfQUEXZytMiOYIRugGW8jjkEMpDLX2UYze2IEaKWYFTwmmonXn_ffMWUYlmY4VlDtqVlHiCXMg-VeKQCWoQjP-L9UpK0XYOex3bTD5vfthapnaavjpEcDHw-9IL8kmnv3Xz32PVhjfeJxDlUFn5rUjWLa9bdmTEcF26YgqCQ91BebH4GcSRQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019653&tid=102&gprice=FCRUc9ymcHweUDzlRFVPxou-PiO6alr1EvrY_iyVrUQ&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCnXq-DHwCapbLBKSwur8PubG06AultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTMAU_QSqhJ9loSvnST-zYvUeSx8Q67h7FGQIvu-kht974aWYey_avmb3evoYn34fKRqGzGCEsDCQJml3_GkOO8r5f0cUFgqJoSpylpSE4zDMSqQaYmyL20yVc1XIGizTqSKABfTZdt4ebQK4KpAX8O7HGzPqQd6d8qHAIljBfRbXX_nh3AVn5k7ocHHEcb7-DGstzZ_nDtmq9OoadjERNJUypqwERGQcxHnpnl1akNX2psSg0ai0dp6R7tj_e4AQbHH2pw6Pn7fG5-TAcK_4AG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WMvgvMrGspQD-gsCCAGADAGqDQJVU-oNEwjTh73KxrKUAxUkmO4BHbkYDb2IDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCe-nxksHsM1AEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_0vWqfIVH0pzEjfL76fxMbMdxpvbA%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=7476175f57c9c775608a3cf33906a774&acid=35131&data=23Uw4z2T7b4IA0Psf2grqjFuDw9P7a4aVlld5J__3pxnLL1f05sL0IcbiNCavAypzo3nLg-WyB3Nj9_YNOgHhDBqhj2IQb1ZP0H7bGoDbPi3F6cPpI184IsjZHELFjMgaJK3rYM9XxD1G1MOAchPbaNI-wUnyB8-7IcdK72gRqDcm13WOEK7YusQbHMul3zBNZp3n39j988XiFg3BFV80GjVdVB4q4tnR-TXW8OoQt7NA5BxSHQ7c6PikhWSOICn10D5asefBB58dy9kKFcRSpDkU3xVQuHxLjrJMdIHDuDXhe7P8v05ZVxjNTzxW7vcKRDRbIb3Xv3nBTdFxDqX_1oyK4GmAFuVsz64FH3ZINoulcFGnHmSWWcVtQkb45xosrtNBM0xzpKeK-Fy0qZLpy9IbYhH0bStQaAHgo3N6BHMtiQ8c0orLIK-O9rWmj08Og72UvZpFamF_-uvy2kLFDiPjbo8hdgpRKKxNSRciQQimY2A3Tv5DC5ik1PMUXC59zvduZredkI12abB3fShbDSyM5sLtAb5Th8qwY5-c6GIVf6htfqaPAqidGmJl0OMNFRA9EZmCeqa6NUbLQ_BCc1ey9ye1b4f8BhZ1X0fR8fKtViKBkX8W6TAbDRz9UbPyoq2wv-u-tAraa4NsfUi3DdPijSTY_qAy65ScQctWeQqist3R5HPiVyhLJtDpdRISy0GyM1Jpyg3eTImHu4ynp4XGfdrwJ2iymE6gkfOCx0vvcOxWbvLiZTJ-IfSsbOrVYFuC-yqYDVw_s48XXMqy47Jixxq9gc1G5LvU8ZAxWNwiH3JJMTSk8CtJm_RU7CKZnZL1vYbUzwbeg_GrgdrRekOU87jGDOpO2RU7QPFMaaT5E5tv7MKu80tpExQF_2Ax1MqVy7VmEeJj6auLbTUlOjWWFfsXbOkVal9QB9Q34V_wIWoaNd79hSGBj9tufDFyRXTz2cqWcP-0RxJsw-To5_yaETp6Lp5YdQ6t7gFWPa4MMiLMScycoZ91ZgrhkaocUY4kONHTXQgc8rhU0BajL9S713prhFKpb17iOU49yYGoUCyLhLKjga2oWovjaH6b6s66LaKHE2yaoaWPDmPrvGQtZSxzCvQ0_XyKJC5T7_08EE5OV6vXmESTeJ3pZ0emEzhlEN-EoPnei5BePFzGXGEaYDvNA02DFD-xQnkJBzJrsENHWwtA9sKf0wy2vgm5RccNIr15MB5vZCdXkCIeg57VTNLctKG9xo0Z2qD4D_o3r_2sGG2wEsNzYr8sXbAcRayJNSx_4NIxJ16UsFhmx5wOvUhreig8vrrf3eXeJf1Y0YSka_PDPZGx_r1hD-cZ1RixSLGPzaQzSQ75J3rfFCMHALd7C4vS5JWHKxW4sNq2KCokXOyQwIFoltLvYEGU_REs6zs8fdsYW0hCO6zvrKmtSyrCasUmBWPkxdl8PxVEiT2WScvjNioLUH6foruMZmgY7ESKM6hO-XVTBwgBAAxVbUbztZxUCDMXbYJx8dafo0TWaFd9N3me1BwTuKE2owqSfdKINvO3t1UJIki25jL2ZK9tqBHhzaJEsVDa7erHx-Aa-TJEFpMYd0fomcu9V9rjM0t6fS8MXgTYUVfTpcDpSG-tVBlHdtaXm4E66EOJwti384kTw4n95WSa66Durk4-XXIJfhStCU_-CnWAoZS4CSKbFo__NyPSspJhNG2j3HAjvhwJSIeXysb8KUnYB_4JPsUAV3eYkOtCGvviw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019653&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQspiR5v3FEzOKw67d1C5FFhr2u6rimTeOrUOllrSadIbEDbTw4UinHGNV2JvVeLXtZxRFU1-F-ZQ-R3KOojTbdhODfsA)