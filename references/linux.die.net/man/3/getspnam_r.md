---
title: "getspnam_r(3): shadow password file entry - Linux man page"
source: "https://linux.die.net/man/3/getspnam_r"
---

# getspnam_r(3) - Linux man page

## Name

getspnam, getspnam_r, getspent, getspent_r, setspent, endspent, fgetspent, fgetspent_r, sgetspent, sgetspent_r, putspent, lckpwdf, ulckpwdf - get shadow password file entry

## Synopsis

```
/* General shadow password file API */
 #include <shadow.h>

struct spwd *getspnam(const char *  name  );

struct spwd *getspent(void);

void setspent(void);

void endspent(void);

struct spwd *fgetspent(FILE *  fp  );

struct spwd *sgetspent(const char *  s  );

int putspent(struct spwd *  p  , FILE *  fp  );

int lckpwdf(void);

int ulckpwdf(void);

 /* GNU extension */
 #include <shadow.h>

int getspent_r(struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int getspnam_r(const char *  name  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int fgetspent_r(FILE *  fp  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int sgetspent_r(const char *  s  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getspent_r** (), **getspnam_r** (), **fgetspent_r** (), **sgetspent_r** ():
: _BSD_SOURCE || _SVID_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=3dca0c900e1f73432ddec173706af5cb&acid=30919&data=mRB2kh5cUu7FxcZW6PHRxprknioNMWQaRC02Li9o-Ibo70hg0wuBZwIhs--Fl9O7ZfKZjDzDHh1pTMPzsd6waJbcgjmH8kfTRre34d09fotXQktwk_CkWVs5c4OYEDhEfHvp4aoNxltXK1d9vqi6CEvJ_596WZ2l3ixyyAklN4w6zVulYYJYaCgJTK9nm3KcVj3nJyJLwF7nWA-Z45BimeeX5qDznLwvCAfF5svf0of8_n8Cz-oKoit_VUJuh6z16xMYnKOeGoL4JmR6GJG-An3Qr-8CrQ8uBTygxsPSC2HITYcPZmS5mzm7lxOCO-RWAkFoFTcGmNsgHpMx-GHAwWS9apuf_KL89KlP61ERoJOqLHmzmT0llrqdgJS76JdG8pkHuC9XhZ02BjPL_yFro4Ey5uVqFJumo4jAo8oG6CXFIa_DHbI9mKUTQDo2TDP5MpdaToyk9650VfiWQd9LIps_qxv8Ob4ScbL9XXbErmSUVWmCIHijYyzqJ2pMVxrSwlk-_PDCDoKUI_IOn_s1lSV49jh-2JmZaI1hyFtI_QUTfCaixDdwGyYDJo_vNOyT9DjH16RWBA8g2Xiu5oUoubiqdL4_CR8Jwniig-3nbvHIttnJOPlefc89szYBGZ8chlW_91kbk0heN5zlBobkl0aDee6-yp0xlVvJWBUtrpToGYHfa-E-Mh1CrJuWjRK2axzImGSx08G47tva0zXtVHhIbWuVVAtT9qn0oY7pebfg-EqFlhvXO5AbeMQs2P46de5-lEP9616cg0Wj16jwKKj-eoqyir_xyD3Nqg82_V1nY7REBi15Gc7e3SlL5FUJGMdEinISOVqvnfhrgpoigDXKct-8jBgWnpmH0DzfJ4Z4MavKtfwE4WiZrEFDqB-acaLtumRVl4HJinyYkCaTT4a_BolU-uOmO1ci-pIeQ330J9MenPQvDYsmUWc9Z0Pj1dKxmQMMQnH_S5y8UONHXoQn98gfYqeX8PNcDhAVorzYj4l9IJextIv7osFTUWLV1T-7G0_3Zm0MdpPqCe_izsNpwv8jMT9WgAJ6_GvjCop6cz8IvGGRg4tDBfjkWQURaGiEfwrr_kdguYPNVuIUzH2G00N5az6EYmuekqJDj7ldfPVtcL7PBKpRGaI6io2XZRqnlHwX1UfRmnH8gELLdFBJKLTO30Z0t3MK3_NpjqTz-Z6wXMFkPYVMbhRgdeAKrX4IcLWovEf5SWSkwrfcBdjCCjGIvvMmjZS5SEEuihmqdbweIFdi-KTpHeAVrz-mLVre7OgbarUbvrmXV39CQYilPcTXRl8-w87WBxg3g80Aawvqyhuji_etzRyk9E4ntNhTF05fkjqt2V_oihIqEfWF8WSY4G8DV05SoArWk1EXWom6utco58bR61T41Kj-i4Sdl00tXPdi0DD8dV19SFNPQN1ya_CTvvtKvhKZ7GHXAfW-JBy2Sv5dv6iyogRQNoTDpVoW0ltXiOo2PJiiEIFEvcCxq65kQorP0bmmI6eInWOFIc6A-OLAlUdnIP4YLzKn7bYPfWmNej8n2wFtpxrU-rInjbwbGTRncI0AnSNVp9aXc5xvGjN6A6ahQn8XdBYGE8ABhGuofXpVZ2Y5bN4Y4Sv1VMtAjnsz9O4t-Yth1nwgbaTlxUVnO0gL1Sge6YOPRxze9T9yVlXtIeY_pP_xORKswcFhBeSpir9ru4rUyq8nyhp4rcV_VAJTbM6iXDdXzt_hCRlJreWoV0iCKlYaPCspisqqy6ijXNVqosFvkSZlVZI3ZHKBY8in58H5VEKdPLJG_wlY-9UC35hcDbpqUeSsRkXtPMemo74OomXbkPaKVcDJcjx5GmfRHFjvBcBQT6cJGIJ2bz-j_K70V9plxJxj8BSuC9T9iSsKpXdeuuw7USEf0Mb2lg34wdPPWV2D6c4vRoxx5FWP63aXjLxwQo3p2LAuU8odu9LmS77X5Q6Vtgynbf4W9cILFlqOGTW2L6BCeNbFmzTK3mrCVKEVH4YzOrObuEjJgq5eCz5p9RhAT97Sr_M5OfP8J83kCuxbNsfJn93ziio7o-sqwHf4LYxn6PXLQ0kDAfz2U2ps6rpnEguBZfWNzhXCTDDEerVvoUkDYGpIxP-R32XRWgkSWEyaWX1wZdR19DyHe-rN3rUJWmj0_grq9L9g1kzWLsdAas_oYCcVuIkPOH6pK0lyvzYXZ4fDttSKXpjFjwV_wVQXOjKzbRg4QEgyYtdnyxx3MQf-Mlr5D6ylEP9vZQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022829&tid=82&gprice=gSawW6o7A4IFAwUdp0gesxmWd6ufpX4x7nrbFs7_TnE&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCzRykY34CasXpJdS0odAPy-_bwAmltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTWAU_QXfxNBcKZ3HY9kdQGBIQW3C-bo3svKb3-6oRLldgu7ovTtELr69gMBIVJraKcY8bmaBAO1Xg3IS91WDk0AckvXQ6-33A-54hOzFEWdZ-8_cuM7QVh94e-11FW1Zkx9OYcpp2HMr5BanaTvzJ9fO5qClnuNa9jxFESOmn5HyauWLmB-mO_sV5T_-BJ1zbk1UpAnZdKcG_DEJHQERT1wNNBh59WrWjuQFRxUlQ4jf9CnmM1WRumcXRrFRAAy7SLJHZm6X32xogYjGCda8prPFV7djnCpMGABpzpn-Lcx6KDNKAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WN2CrujIspQD-gsCCAGADAGqDQJVU-oNEwjjra7oyLKUAxVUWggEHcv3FpiIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCWMQWDkEMNFAEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_2v0bCJ6g6_Cd38o10VLG5aq2NPIw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=3dca0c900e1f73432ddec173706af5cb&acid=30919&data=iJa9JArRN8SiCMR71xWRCJtbMkfWYxlOpiDE7qSmSdqs75N2F7ioLWHz2PTF2eKccCdt6G_56sFOgAq_V79QdwtXB1xPFyVCDRIwgNgeORvUzLLQtos-D4Mq7lqc_jmdStMILH5HE1XFaE24_RIdSlidhAYYiaSw-gQkY3lkdHn5dKqey5dZK5XevbMtCI-nB5g01GuWgRN2uwasMn-f5SDsuhsKEL9QEj2cVKQoDYg-MGbZcxw6Wr1ykSZqm621ufAPzP6wh-fWV3zmf9pwfcnOovmVWMbTXPulL0f9vIEIQnwN-GHETSB4oH4Lu3tH6edPGSDb70T0ephZrBpelTRoO_lM9a0oS8hJn4X-xPFoRCIjKBo_Z5Z2B2RY5Vo-1tS-amtUhU2Kxv9UVnxkre7GkefkjCJwE546yv4trJebQO5Z9FGGAlSroFcWjLBbS2QiEP3tBWjHIuQC3ziAb-UtDQlZ8yNyJTufr1vmo10QoPz8-hL1cpmaAnoniiEYR_pxL3xZWeOBQHHmV5S6VPX_thpQ6O_-P55fltEPe0_juFU5yvHt18pb74U5gLLJy9XX4fdIFMOZGL6G_DwUNexaoqCtTAQGgFs9HVDuHWQDMtvx8S-M-WNN7oDIZJS2BGJzNm57oQ426pjdlyuJb5EvC8KPg2lAhlUiW_rLxxtBZonj9ez5SVxOBnSC0rMjgJ-VsIB3zME61j7o053LIlwFZTBxdOtF1fRmGrln_dVQe9g8Xnrqe3s0VubNb4s5IqcUv95umW_syki7d9B2mrcsJP8UziuuwJk_InJnCGoiP1Uz9tcMtnitozpSA766QNjFbcY99HQZujkpVE4FLDMPuC-k9LvtIc2nuo8HCP5E0upfyUlDhsRlafrfYU81SkbiP9I1eW02ZwowXXcUbMJXyPMkKrU9GSJjpajJtEFFuc--r1Ow2FcVWFORqPsdw35KTd5WVJTnPIO10oVFACmbWi5789ayROzLS7BAUycksqR5eCAJ5oKvJdqVjwl-edVYaxflg2oZUY4lZ2A4q7OQpiiRJfnJ89YlD4htJJeIiYjrz6_Fa5_RMS7-b5rMcsXAbTQ5-2U9WVdtfjSnVs2KKafrkfZVndNKAAtNUkIo8fgcla6K-KBBG17Uwg3TvJmF_osrOMRtEb4w2BxozvKeJEx1Sob2Vn94S0v5DJVdsrKyelbc4Gt_RwaAsyrvcKaeeTPK1irwALjYaDoedyF0K3MURCQbsICKW5CwA8oCYE4e6CTKXFyPh_bbw3zTGbSu-Yl6xJJQNZLTj2lMUEF6IsOEe-YXtLsaUJ_G3hZ4pmDZZSl0D6GTetDHRvE9oIgOvYOK9MtFvikZOv4Lt1ta1hProdr3QbCH2nBNIDzraZh3mpmh2U1kcaBGgOd_s8lpFfXGfL5q2vB_hIEJqmVP3gvPPUXguINFW6MAs2JPUvZT19A_46TN8bt72DbzB2gp8SJNB_3rArYZFhqCLl2lhSm81FRxeqB8tyIt4dqBC6MVabYRFwnzjr7IfOyeXqE3vN8sIPUgoWLyGCh5QIb44HLzDz5wDLUNp9a5fnri0LWm9fsHeo8wiA_i_3geQb6H1chh_Q06HWB9Jl6dI8NLKo6UH9mKgh_zOlALqTyskqx2LflFuV-yOhj5E_wuTw1nnr5a4WQhxexKIs9yaaWo2IVAB3PIl6UUwDtsfSSPbURYtLNU4eP5dQQLwbU_3UOdASn0tr0pTGE3YmTudw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022829&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQggt-aJVXCwFydRP1iRFdtjq0fOlMcmFssNPWieSImC5FRGL2BgTzu1vnSaEDelRTjLgT0FigiYCDFN0uZ8xf__qn3bA)

Long ago it was considered safe to have encrypted passwords openly visible in the password file. When computers got faster and people got more security-conscious, this was no longer acceptable. Julianne Frances Haugh implemented the shadow password suite that keeps the encrypted passwords in the shadow password database (e.g., the local shadow password file */etc/shadow* , NIS, and LDAP), readable only by root.

The functions described below resemble those for the traditional password database (e.g., see **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3) and **[getpwent](https://linux.die.net/man/3/getpwent)** (3)).

The **getspnam** () function returns a pointer to a structure containing the broken-out fields of the record in the shadow password database that matches the username *name* .

The **getspent** () function returns a pointer to the next entry in the shadow password database. The position in the input stream is initialized by **setspent** (). When done reading, the program may call **endspent** () so that resources can be deallocated.

The **fgetspent** () function is similar to **getspent** () but uses the supplied stream instead of the one implicitly opened by **setspent** ().

The **sgetspent** () function parses the supplied string *s* into a struct *spwd* .

The **putspent** () function writes the contents of the supplied struct *spwd *p* as a text line in the shadow password file format to the stream *fp* . String entries with value NULL and numerical entries with value -1 are written as an empty string.

The **lckpwdf** () function is intended to protect against multiple simultaneous accesses of the shadow password database. It tries to acquire a lock, and returns 0 on success, or -1 on failure (lock not obtained within 15 seconds). The **ulckpwdf** () function releases the lock again. Note that there is no protection against direct access of the shadow password file. Only programs that use **lckpwdf** () will notice the lock.

These were the functions that formed the original shadow API. They are widely available.

**Reentrant versions**

Analogous to the reentrant functions for the password database, glibc also has reentrant functions for the shadow password database. The **getspnam_r** () function is like **getspnam** () but stores the retrieved shadow password structure in the space pointed to by *spbuf* . This shadow password structure contains pointers to strings, and these strings are stored in the buffer *buf* of size *buflen* . A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in **spbufp* .

The functions **getspent_r** (), **fgetspent_r** (), and **sgetspent_r** () are similarly analogous to their nonreentrant counterparts.

Some non-glibc systems also have functions with these names, often with different prototypes.

**Structure**

The shadow password structure is defined in *<[shadow.h](https://linux.die.net/include/shadow.h)>* as follows:
: 
  ```
  struct spwd {
      char *sp_namp;     /* Login name */
      char *sp_pwdp;     /* Encrypted password */
      long  sp_lstchg;   /* Date of last change
                            (measured in days since
                            1970-01-01 00:00:00 +0000 (UTC)) */
      long  sp_min;      /* Min # of days between changes */
      long  sp_max;      /* Max # of days between changes */
      long  sp_warn;     /* # of days before password expires
                            to warn user to change it */
      long  sp_inact;    /* # of days after password expires
                            until account is disabled */
      long  sp_expire;   /* Date when account expires
                            (measured in days since
                            1970-01-01 00:00:00 +0000 (UTC)) */
      unsigned long sp_flag;  /* Reserved */
  };
  ```

## Return Value

The functions that return a pointer return NULL if no more entries are available or if an error occurs during processing. The functions which have *int* as the return value return 0 for success and -1 for failure.

For the nonreentrant functions, the return value may point to static area, and may be overwritten by subsequent calls to these functions.

The reentrant functions return zero on success. In case of error, an error number is returned.

## Errors

**EACCES**

The caller does not have permission to access the shadow password file.

**ERANGE**

Supplied buffer is too small.

## Files

*/etc/shadow*

: local shadow password database file

*/etc/.pwd.lock*
: lock file

The include file *<[paths.h](https://linux.die.net/include/paths.h)>* defines the constant **_PATH_SHADOW** to the pathname of the shadow password file.

## Conforming To

The shadow password database and its associated API are not specified in POSIX.1-2001. However, many other systems provide a similar API.

## See Also

**[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getpwnam_r](https://linux.die.net/man/3/getpwnam_r)** (3), **[shadow](https://linux.die.net/man/5/shadow)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=5a6eb58923260a89f91aaecce8bc2a02&acid=30919&data=O57Bw_-LNUVxqGHusvxMiAvT0Q9nUbANbEkckaly5_4doI5YrWL1Gu-ajo_slatxudh-RjCV0eUSInyP3fn0gP6zDWNlgK1cgMkk3SRLWj2oMTEa4Z_0ap1mQ6L9ZBrWXzz828l9ckVXPxuKqIrvZ-7mO6izVxQd22zNcZe_cqWlzgSMuR35giIpN37leF0XcN0zD6mBlazlC1V62hH2U_HMdgycIg22BKCi4TMbiWEc7zEjGA1Io4zglP3a7EQHgtnBoCJb5F_zr8rFVFwxN3v-8-WCu0q5Rv7IhxBZ1FJ2UM4ojB0JZVCq_xqYUi1-3FUOpPCPFlhAi0OCDsptbfW1bUe8wd4CI_D4wRATwgx4GrXuKsZDZBtneGkHLSeuMucn1xsirMivBcDKtUXOrS08I0aESld8oeAjfwPPjVsUwqGVHsT-aGCwAWj2DunPGQLSbSRzVv2sXxcIB5IR2jiDwLMHF_GhcX2jVzPXoTJXrEVmoTRLP7hJdmWlODuxd86cqUszgvBx1K0TDKlb2z9GHhdY1dh4-pdyUrUNhCfTlVdvhgJwGa74qD5PanfqhxR4iw1AvKLyIYBd9W82bW1p-xHt9pPj0aUcJ7Aaa-_nA4uPg4HAAZX0OWSelLUGcLf-3a8ujTvorUhSpSTtVzwTema-7WC5bGna_HCLDn-yecUOob_q9uFsYxCsRP5U0OYSI3apKHUin19rOOia78PlTYmJDkSAZAdD-uji365De7GJAqRFKku6dPQaJJPJ7LE4urUoa8YrUYyEhPHbSZSUX01iDV_Rj6sbgYpu7boSxqB2Tnvy_Zv3tU3F5esT-V93vcxPb-wTTTiRnEQv0NLxZ5TlbYHzP0smt6c7dt2x9WHMtfYtWpnWpTKjj7Z33tg_SdeRCkBfS3QbuONrBSGuZB2vvAKgKuhaMcBZbdXmFPjYX_9DkL_AsbQ54lH33BopQhccsz0cjRKZ5Q1ULyGwHmrK4RxPrBsZA_GngLNTJYzOUtPjhsEm5iLck6o8I5qmqc7AmKJULQtlnqvSe_vq78I8WDzPSjWV1rwXwCV5kG-aiALmoQmKamIfVGl7y52i9W-kNbB7MZLx-16nGYinAnkraZEwCI-3k1ngv_Rff68HGExayZ7wdX60cbnCRxKp_WQ2OE8tsKqW-Gfn45Qag0ssV3xEo532_ayJhEg9-1LQ46rZgn3JX1MENhLDJiwwLRv3ondVQo9rdo-trI8RB6ZxCJ3HvehNCCV3ZjryNmDMDrK_EQsvH7ab1IlH4CkSRaDZOPs8EFCdj4bGvoFnUXXP-GKGKYQXrgHZxFDtihTYabXPln0uwIJqcLRWOfKq722-V5CGdMRtuXe6YKsTEJ2Ky8Bay49_GBqdQAGPAgO0kcFz8G4OIFfwUaH16081wwu4Uf87q34Jgde0aDBV3tuYsLAW9fa3VrUx9dkTBDVlZpcjrlAhELT9xR7moZO7JJv8hKkzouBhz2O3SZn11BXgWTNkPhkmy7gJ_QBhC0DOh3H_RYaKle3yxfyEMvInpgFbmABAZVfXAEc3V67LvilZnjmJntygoBV0fK97AA3TvjUHYSWd7gocq_pK-Yh-2DYfWYfpXQKS9qFYHdXu8Blowd_3A2Hhj_R6x7laLr9hEvvkzcMrth5jYeWgf41z2JuaOTFlIib4LAs24140PGnGNhxMPOQO-3y3u7fUr8NYPByFpOT3v_bYqllYH7APGurZ0ADU_WN_hfbSorobav33rxhCGEb0PzSVdzIgnOc1Y_Bf-pSgXGum_pKAqH3BHRabmIddwVt-i6BXVqCjkk5aHB9QgoPzuS7bjFs51-hdpYSfybuR14sTNyar4Ha7sZO0HoOHbDG86duWe4M8wmNWOIHwaEvQmEtI7mHSHg4gHKD6WYp08Obqd0LHoPLHYj4wfA8Kb2qXw_65t47xa--PZbn1_1ZFtN-_rRYpB57dqWr7zKkVadBH8Yj_Ji6HjdZOcbJ-S-ZDlb5Gmv7frOMDhjygNB3GFCqx5gqp5NSdIVYC0z19lHbeM71FNoJE5ZQX8iC6urL1ktyc-Wp37af_EgLoFvCR9aHombAZWyXz2I8-HwaJuokb5KRtm4J3D_UYi2yziRh6BpCzWDQNO0zG_8GLcHIItuZoV-AIUA9vx4Dxk3KShO45f6678YY1F85Y2xG32tNqYRtOhjr8C8CSNvLgAs9WlyYtUPV5fZYSFnSzjkk2CRVB3FSjnOEk_KPGXpyqBMz4x18xCA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020214&tid=102&gprice=aXU4amuj9ZbV5IBiLslJYf-uhbMfzP-XGeAbKt-ttjg&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCeIFwY34Cat2pJomkodAP-tnVyAWltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTWAU_Q3uftYmPzi_GahUBNWthj_g3TwDtYvnrJH-A4kSmA2Egq4cIv1yiX8FwQ6CSHqw2uwg9U-qjkTD-4LxCSX5lypsDvWO8h5-C1y5BOhF4AsqTsvSESNQmhp_S2V2EXm6kf4GGf2nGLUaKn5zdOheOtE5FIqw4PXKBa7hYyuP15sza92JGCdyPl-LoCNaF4S_DfzDgb1buuH67yDUtt_N9Y_FpbkKfulEam-xxeqpklp8JFw59WJcNSpcLIcoGni74Sz3_UYoMsyJw2l8DOZmgh4l6EP0GABpzpn-Lcx6KDNKAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WM_LrujIspQD-gsCCAGADAGqDQJVU-oNEwiQ7q7oyLKUAxUJUggEHfpsFVmIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCeN6FK4HQM9AEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1ncwFU2TmIOZIIgxeJhENQAWYjgg%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=5a6eb58923260a89f91aaecce8bc2a02&acid=30919&data=j5Cppx8ezAs8AaGJJlGq65ScI3P65HCPEB17rcpSNRiD3g8G5XCxavzPsC9gg3-quD6xBDoh3Dv4EecikeVTgZcp8cz6KhIGMBqceJOaR21blnfGLZR1eYhu1g586B95OU_SEcaHk2t_gOjNOkDpqCZsjYbmszWBzpRnR7ry2eR32SJHGO2CnrKlZ2Owc-JT3aY3U4WR2nXVD4cxHMGFcEnSMfqSRjnsnpfAy4SFLRdpoRC5h2xzAmb838pKhKyVrj27JjDzsuz0YwevKhDubQUtiyFWctT6jyrk5n4TrC9zOyhl7N3ltOn38Wf0lP5bmno21QMZ9eK8gmxl5gak-X_3j-dFsmekI5LYTn2NLHWnsysc_UqG8u5V0yQdUBrzH5F8spZGsTlegOsz9j_BVtepS8UiR-DAA7VsbAyKdLrISOCwed1xXiocwYvMUxGdNwMd7M3HwdutmYAd-OtAWTvhAMD41mn9t489GZdph7_20FHsG6qWX23DyNYYVY-e2-ixX0ufrvUiwNNkl9VqXhJif0R3pIbxIxUTFRQqt_eKBdnjrPXB4OouP6gFLiApGG_ivr-TFqC4LuG1CfVNcN3XEqrcbCQtm2YFaPukCJMme0CUasclEPryqEwpzwyufCKWI9z-VD17mfh5Ft0NJXdcHzHVLU82zxZxjpqBnSm9QSb5rUPD78YbpHDHQy-mDLumT8S1NzHGYRDv4HnlRAKLhAKqePG3ZazYJmB2fsFSNrKk6bETpZaSYPvGx_IOpTDaeF4bCFMpvoTxhEtJ0OQCZcVO-XiEs2k86P0bQrhSk3pjYllNxjxMCKE-4rHwHJDAq3Q_bYoeQyvT88rZQj0FywDgbhNTt6iY0ycEXi4d7v1aZI2uuBBgL4FY-tesDc_P7rvaGc2GRb3WDGGAIZ1-sQ8NkSBjMkEJRXb6zuk_b652AoRt02BXs9sNeKRQDUBImGJdMxr7AwV7VFn0Owe5tgcpV7Ef7VcHQ0q1jnDkTM2WjLHEPVHzzA0jBgUcsrfeXNYK41IyFHObX4lizcIqFeK3JANYVuI6FRPXyxzYQFIb7oplguev0vh0lgPpuBKQgv7Rq3SzIu5syfkyU0LURN7gBDjulbhqft5nPIjn7II_OVy6LBAXpTNz99vxJGWm7wBbD__7x6CXyRmccd8PC7Im8ba7O2tv0oPYJu4faww9LizLqp1YqeVNJPZV3JQxXxya3ZoclBW6FMWNSVGbDrZUvYOsAHGd0GTtSbv1jAqFWqVRmHAg4rBTA4hmnCqVtYZe9dRtpGrmWI3XeyRJmmzqgZ66Ey-90YvMg6DsXAC0tgObqLfQ1DfEenwR2cZaAxQTdEAs3RdxQyZgDshAJxX7PLhI38Hla3XFc4KUUjIuVnX2qBo0ft7Wex-7hXUyUgiUB02FPOadsGiUHqi8mh49XCkhXylsEi2SmLSPQIz-XtZx5nvp0bnTMNO48jADF4OcSrlvPPUdJa-f7xPeVsLkpmMuYl8D1RHxg3NSVFexjOASfaXeF7yDP22mWz8DPicFC2A5uOoADqS7knY0ZIJXzBhWqo-n08bT3eC-w6mEbJynXCzA_12DKeh2oWpE9fZvlfs_nSThblenUP26GoogsBDm9zVqsoR5F0fSBqViIXIwnNkSNklsu_ZjH0VCAzhK-EFk5NMUiH0jGYdHtEZ3d5sO7-0gx_frEAOEqy-Fp55jQnY3ct5jqekcYXm7xhIGfwO0VyXGvMM9wQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020214&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSBGzya0gkExwem8lLcVUGskXsrCmkkEe0kG6e2SvvMv8Pjyoa0RQe4rGuTFFVZyiF3g6d-y0aOErQ3ZC453xnuDgW6kQ)