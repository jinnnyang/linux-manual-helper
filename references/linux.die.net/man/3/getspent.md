---
title: "getspent(3): shadow password file entry - Linux man page"
source: "https://linux.die.net/man/3/getspent"
---

# getspent(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=21b87d61c730973eb339bc38e0661953&acid=30919&data=BwSlX1uH0vafuSwdP46hyr4X28yGom6p-dbJoIdTOzuoGE03GbN26HE8iix2RbdNS5CEr9Iwh73hr_ahGHbUbSo1InfZJI12QuAkUlZQk7whaW0P27jXTpkW3oRZewU39HWtYvwkRKvJ1OdBMF5D5MtsI5eYUenJATWQ2GZEqOVVpsqTJ0VFS7u8BgEyLhHBsZO_g_kQQyPicbdQu_bi5LrN8Ui2Sr56OzVVXHpmTJEiHcsu0QqwYHcIgAQah15Llzs1TneMUdt-rGD7jjGele5hPHzcUoJ1aO4IdM41_lltTR_q8NxdHDdSzTDmzzg0aVRcRxw4frYwbJaMKP3ItgzjEEeoKBU2l7pQAIwbcdLuH6o25wcP73VXmRdLqFSZamPBsxW_16FHl0uptK4LDXQB2DTuKuz2VH-RmjchFcmjymz2BzhsoZwljgfpQE_gRTKl3P-z9NkhLNg92NtxeUcpyVLY-2yH9fFGGvPwSqWBzE8ElgeCUt8y_9uwEwOxbguUn1fVQW0G3HTsc0FiSULKN54G1Pc-D-LsXLnNMy8Oy_9vPktgmgj_wzc23RCz4vGbcIkBXmHPp_PWQy8ujFFiV6RrsuYoSdSFPPYV6-Yk1mR0DfUg07BeDLvs7f5MFv-u6SVlkNoBXixxqqotiSZiBZNe7VeCG4yOIkpKVunX2KqhEJ93v9wtBDkRmrIpotJW2s-rS-CBB-MgNRUc9_ZwUV6JPVHK5ccxN1f75sKl_GVTg-5FR_YvRZjy_n6JGmQzwez1OzD7VTumN8z3yh9MeukkTq5JnEBCQoUZVamqcBGTTHyetGGUZ0Z0AEcrzPMqlvE7y2UvWoBBsXq4i_nUCgCFWqB4133898Loq12gJhXdGYbWIh28AEFuhtojyeQkGHG23dawS7yIBO1xinAwVICWvBgNx65asu59-QBl132RLvnoP-1pga8UM0W5jBJWXrBVrw4RwL8l9TjcC_l5OCY35xMdYym_onCOPqAnPO0GPbPQzsz6Pt82V-xZ1CAzpkbotvk-pKE1qPAQHewdaNVkBj_resEupTY1uBc5RMTbYRBu8d-Iv8TSAwiMoRK6AxgPJXU5jHnQh6kYbalv_V9Y2vkoBiG0QlPni26ozh1krUA7KeZ8TImVt4lTakeXXEg1fIBLXliP8BD90agN52iRSDZaPSG4LrDbmeGOJVzTB9gr-yMp6YOLclmovO2oK5Cpwxi3hkGYwibqGL43oZ7zdOWskKEQntwxd1sjSgrTRR3kRKODhAypk2clVDGezELajdzpw6huLuUEAMVUH2RqZmYTls2FetUvSS6kalyAYeu4waE7Q_JbIvLpjFmWYMXNx8ZMSWxFRp8lQuL33DxzDPxoEMUzoqiC8rryJPJ5P-8ZoEKleI6qgE32ye1Br4Qt8-b4tFtKWUXjtpM0TQT_wv9jVT4oR-2S15SAmrd-FUXQgkl0n6uOxWPJltfQgy3Yy3BGsN9rxmVQ7SczfqNesQZDOTb9zF7CS3PJQSgdcNAnvbja7idcX6nWMbMYK3wvQczGhbnESWp8Z5fRTQAka9vH8HgF6PBcuZlSlX8EwTDdtqYifaO3V5d0cRhg1qpyA5biTRq3fOdWAD9jAO46KNW6gXNTgyNmU81Y4wpacBcYNJ2ro5I9gABAqFWtW-G5AhveljmFyfPS0nPT38REsd2faopS1u8pPKlyu84eidEFvJjGnLzBC69JNNFOe82_040mAUElG-wpw2rdg-yI-KDliJGz6HpCK5PvIJqCDOaWTgi-YqaA_ANEuiS71Wvq8r_8nGVflT5mqt3ISfZyMdmdS3Vp-w9n3gEnxE9Zj_DMOXbR5_F9S913T793PRXGRyZ3Hzg6QUkq-_n7nKeLr6Fgq9cwnbFi0K9vTKSGGFtE2tcsbOooVdGItVhYhA3wOQyoC7K_nzQLIXxQ6gVMsYGLbWCgFxE9Fgr3xV0yxUnzKdfF0Uurs-Sp6o2NqNGOaqxkZBDRQtd7luma0EOubBXEQV_fj80SVTUnA73-UKLFpa4RIhp0zAwkDvWh466Rkn10hTqsR8hTuMDhsV9J_f4P_2uOrnj1HamEDVNKoQNeg3P8gUnJwOUCsWKOcTLyivk3EYp4n0MVK9RT21ehpcMP7RBIX-FEBuHmhpewg6ItbhKCpmBLpaHM-0_ga5TOcDqeuPfNqqmvR2W26oc50RC7Sq-BFm6CZnBZBPzM37DQlJNGyPxt3ji_&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010001&tid=82&gprice=cPwbzc8fQC5o0sCTKV29WwQEZZcSUFQ-rEc9Is9OIyU&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCOx1dXH4CataADemt6tkPvq3q-AKltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTQAU_Qve8PwjtPO3eFAGn23SEqjste3RZDmfje1k9MbTHaYY1YcEXhA5fqPfNvY--pxEEqXVqBzOAO5TsTSmL2kuhO83qsVrR6SDlJ_e_OLAxzfXe2mssadWfPJ0cirCVgaLDBRcU6179ofi_lG2EtH1t4GhbMYOTr4oSWzFCI_cLtEP0TV9XmGCFn_JNC4YaDyC7OmEQUDtzxbbyjl2HB7lPOj01P1xYAbUkCvKlFz9Ihdb6R4sWak6O0efOBI62Tw7wMV9c_N_OQn4Nk6rPpvaOABpzpn-Lcx6KDNKAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WIj86eTIspQD-gsCCAGADAGqDQJVU-oNEwj9o-rkyLKUAxXpljoFHb6WGi-IDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCeN6FK4HQL9AEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_2TZGZJDGBjTokhKLR04nO7MlLwVw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=21b87d61c730973eb339bc38e0661953&acid=30919&data=H0Y750BaoPywh8aVe-Cx2_GxOo-UOxnpvrApXl17kg3HCCzm3PypogORtTFsXVtsZyvEI105uTUB5B9CdGO5ZvWj35e7SFhjzMagb7QYhJ2UGn4YlL3LSsKIPhq0li026_H9wF_qprov6i3P7P4CiNOXyjGoh2Cf5hIU_Y3p1I1CQ3wnwmAg8EQzfV4vzdWEV7ECKY90xu4zUlYpNYwr3vx5b5uKv_A2jJ_rjjeAgoVIdws1icJvcHOGJctnZ0Xng-AHtObxDkbpyBPlTxo3wrv9xLJmLufe4kRnsunTDH_ww3506DXu_fpUB5WDOR7j5aOAwUNS_OM_8oyEO3Wr4_vE6ZwtHrRkYiykucw7MVcvJ5yDztPwgT9tLYjDLYdXozpYfEUJOKG919elCdjEqjXoIxv-V430QshH3WJBRBcHwbkZmuW7OqZj2Vn4Pgm7rfcZo6muKaNKe4hB9R6T6a9-kTHTB_7eQrt6usB9hfGqIq837zmuB3cX1xBj2wTBs-JqgBDW9iu6CmodhbbbFcJRE53e4UDo72rE6F6hH0H-vB1iJDESZYfbA4vFVNYcf5jlRnTOHdbVTKJBEjtKwWUHlJm2IxarLEHNRsWNSisLxn1Kj7QvUBvA5QT6DcCP0a0if4RkVLMIniXq0ibr--mglDvBZXHuCIjSMx7N_h0qxddJ86_VFQCv1NJyX-7n_LtWMijnt78-shiFr3QKQWbqnEJYFEQSaaOW24XjSjjS0TtSvNR3q2RRqGj8QNTKlk50b9nMzdAegSDDQc-qgKi2DJL0Ew1QuX1ugiE4TYdGgW5bQGmJVVF4mcPOvYrIKvy4DzLDAlijRURE6I8eBAEmYdC62kE34m7WPUzbzyVJ5Mi6iQm5VJQLSSZaS9iYh3Vo_egWEZbabdfRUkViiE-djKUOq9YKI5Ee735fVH014nyNHbSxBTZSiXGoHNq6CuvEHX5sw6XSD4hPkika6mEuuM4jzz7QaKKRLod7euAGNO-1bVUt0naWu4nYR0zqnInGUZaGjRVdbVkaSMUJBV9CdgP0lUrnXMcUfjP8YmQehyx39SigkNJPZQJcf5gJ3f5N7XBDpMavgrzrz6hdrEnFIvsuIQaWvDK8ylCZlY9koKz9IbCWKRCBxm_74dn8qWC0rFKTscecnZTURgBy2XVPNMdAbIuWifxGf1HO0NVkmZwxF5kZKIDzJFLoe5TMX3qk0DHJJoPoJBZUlhHa2-IgtGj6vKeZFHLnjkn5nS2yfaQUOgTTKaJuxvZ9WTzEOhU4lqcnTpKeBIS9uuo4lA3WAOCJN4iYlst1zfmZwfb4L0wMP94aOXzpk0EwJRrUjyc5H6pQiqfqX9GF7olRhIXgrpNcfj49H2VKef7gt6hZvYv5D7Jz-MMXPQ-ycGn7OfyU751CHJG97WPsPdp8euUk6EfwXWXAcKcMakI9bqCvFFBGqITtyNRULlmu1aLo5DBb-Lty63kPOHIF1BI3DPrZ6vUjFY9ObwEBwylut54eNOMZKozgJGtmjSY-R8M0-3-gvfEcpy0sCuW7bernH5FgrmxKZTqkCXAQzwBemkkSx6ZTs69AcNbFQ_yqjpNPHwXIJiKjMQfctxx3ZbFQhi_1TVKh-IrJxxxb8lmTJ5fBvZqHwnqDRMiXCbKzOR0irtF10AU3ubBxPhkIKbsh6EtvEKcGVA5fATyCZBptFNWcVhGaRBlRsqgy4YjPcNVRtE35yYSq2UHo5hk7RKD_Cw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010001&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQYGxSVVTm1MM_snUNZMW_vVFUlA070yBZrNVz68YPxn1guazT5pNNj4iFLXHoEaITFCq4fNTUrlgmp69C_IAzLhE1l6Q)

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

## Referenced By

**[getaliasent](https://linux.die.net/man/3/getaliasent)** (3), **[getent](https://linux.die.net/man/1/getent)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=43e4d324fe5622cd84138d74a1872dae&acid=30919&data=a6YEevta_phUv_Ut5auMxAhw0OlfhfBAabIwsakTEO7Rklqh5drbzU5_avq4mGsJbYF5em6Kx5Et_4i4vcFhDxAGToqdGddg7NLf7A3hDcoZ4hWrjprBagRr7IvjjugMna6-UfN63i2TpogEDm6OMWslTq_FpA1f-SEVM6831lPhMOXs-7sfMo-yBYaM3hJDOnL4Gw4sD-14scN8W6TD9ARFLC5XmAOxWi2MwLuHsu52ZUGgGFDohZIT3pkWnUg4-YDAN9iF2SX_JV2qrMbHr0dQk1Hr_dUPXCdGPSPysv6-mXqq5ylUlOIqJqKwQygTzxdw8anr0xkqbNOB3JtpMojzhiRoqQDhGVUwyMIPgAXDMqcWlV1qDYDwmQ7yX7riK5rkerRVjNwoVAvTAWZ_-9bQcya_HWtMdrB6hi85PPjtiPPl-ixijG2jkWprJzxLWAIPu8JAtvpp3rjo-LH9ShdVQZprYpteg2ZMvpZ9LAlbACkYESb7BDMy1bTP5FfYNYsLkFN-H4Bq04IOoiwFgm36z4TqOercO-a-8WvawJUcoL75w9iGxuG0bLPK_6MSAxKINOk6g88hfR3efdJG0UNmrSpXERZZ_t974ejIaJGJPbfxjphbeI_IxIfp5Drati6xuIf5YXyZQB273SluQA1EVNFTc2q4RGeWS-2VW84_7nN-E_-FZV2TCl15lZ0ufOdUHjWxavW6YzxwBFPkb3AIZWnRFC1IGMmPy86ZdCNZ-Lowjgl3Sy0sO0GY73Qw7z9VV1FdTRIrvkQ95YTtOiTqOHxuvIpuMw7AvPz4_1nE8dush5aW66_Bev6gCM56sZtKGNw2JqS1-dNCqNHoU3xWIkgrOYg-Mu6J7J3oISz1cawo6KdBkNpAQlw-5cA0_-BajHZVvIIesI5l92Qh4ZEQ_6sPYwOi0ZkPOM9cbn3kY1NDJ9Z8NXbLn8z1sF6lePduaRkbC3AkykoJ_z1X2JvhAZ-74zovIjql0ltpnUx1M-9bH5Y3yQfQjQyI1rDqMZi2EyJmetzsmJVzkYMF0HmQMd6fXJpoNJqgquUhHYBnoxgm9K8-ixAN4ffhfKDAvSOIcLf5hr7w9ISDjc2X_e6cZuI43g1IE5TfKUHo_HIHnhtXwTDOWEIPQHn8PPZ8g702deOYJIinY05iE5KI-zuqYeva8NP22jHHXTqwDLVLuJOKRv7vx8GpVlZ5QqXtetDL4UgzYu_nB3Tv1V-Gvn5obVtDANDtwqp6ebTvh1Fj6SMzejioGsb5BPsyDCUk7hy428D__V1GBG16TOT6Kvd5_Bas8AAlHuH0iSbplEhrxt9W0xVOFez3Ajs8z_AGro38P9uj3-d_JboDn7B7kDIiYAFoyisYeuwLnjnXrLu9XOFZd5JzkNO3llIVj-3zpBk9G3YCyldGBZlVOxP05PrflgLkmwm4-DnBTCwBmcOp6A6SfgPS7JQK_HfnHz8a7ByUjW7zHf6L7GwHM4LsgX-X67e11R4QiJN_5pa0zglrsZ-9ZDZFByl16l_ZJrB_IisgJK4aa-8rs3X9Yb0gd8obPpvsLhB3vOgv2uc1xZYe4218134yO1TsE0gopQr-y3QS5eomBxaGSHc0CZSargRyNJnKstQoW9SeZUeS0RUn8rONttcSg-RauPMfYmg8fMoQX-XykuQ5sccYajXBM16FzwFNHr2mMh-_b_wJ6wuZsHx_rufL8yglpKN0gWl-FpXAKIMBGZcFTvu_izjw72YS-kO42Y5V3dpE0LUU2TpBfz0O4q_WQjn54gPsm4kS5TrDIgEOXEhmNdswXhw-CLIoD8Q3ee3MZngQHAD2WPxc-zyuh0RI956Q_0YlBaTpTBaXBsLVzWP5joBk3uT4fWmtWLT5mj2i4wumVdtrPVp3uZHkeOWT2g5_j8DjL3kZ3owobGK-lLH04kwNLVMICNAmyIaB6M3WKbr55moacPKNJmwD2gadBjDiJzRlQJdvEP7f_T7OJB6E1YiBn6bSsYkXaIend66D14NUFAsxpVB_JhPkcMAT5dtyarBXTBXNKvKwcoN0K3GXEEF3-sL8uA2CclHYX-yOz5FfazMsBXwD_X0NtNEfaxsFkm9Id4_HV_G9XFzOKoY4Or2M3K6k9GkKBXSkim39OWRRoDSJlAiQYAXYq1Qu6Sf6YSpc0TMEcFlYb3CHhezG_WNTQSa3pdj5Ek7BdF-M2EcLFvL7BNpSgxFrmLVEfRacsEYsAZSqAbm_mi_5hth35-P4jVQkAQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01304&tid=102&gprice=AutljV6tLWRKW59aUy3fUJyyqEP_pBjc6Ydum00yPpM&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCQ7dJXH4Cavj5D5qqodAPhLya8AWltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTQAU_QZpOjKBm63FkBX4nI-1gWLXepK-D5KKLYaBN1WL2eGBg4h9L71G4GGcYQCG21ukc2uDvwcaAdoaIMOh9agEhWrBNInFefe0rIZn6wJAtFwlcvRcaE8Y75KLMxpwebdRNPyG55Hs9BiIb51ILBoJw6EZ4k9GV-5QSkbYviT04BoxkM7H8VY2kE2DJjhtTlDfCl4jH7bE_jhWBzr1OYFmwsWV3yz_EE9Iv5PVI5QR_y0q72nwaZ_Zc21anFWKuh138iD1uRJLc4qOPWe6M1r9aABpzpn-Lcx6KDNKAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WPnr7OTIspQD-gsCCAGADAGqDQJVU-oNEwiqoO3kyLKUAxUaVQgEHQSeBl6IDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCUe28_0EUMRAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_3rc2pb9pwQTHVp4h7lEXXBJbicdQ%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=43e4d324fe5622cd84138d74a1872dae&acid=30919&data=NcKJGQ5T1d3RCfNGuebiLH6QMsz9Jy_YzMIhkYhhNpSPBmjbO2T_yFVF4w7RzFLEljylSQW04sr4efmdnHtwMMOJqJm1ozHdQ4kS6FB-2qJ23aLp0kZ9kzeJDtQFgPnzt-HZB13uoenkyUNCNMk--cJQIVskIG7jLG0rrVijPq3j87mzb4r7sisJGqVufmYjUbXA-Si8dvuhMJPnKar7S-X4UYyPKAESC79KP5aEsBbo4-_iuk3hAiz8R-_FI-Z-kuDAqrRAC1349YwZjfRP-brXRPxHboQrt94QAprepHsakocE0FnqnBuThslnPWktdHw85QjvU2x4_LitwWD_MErFs1uBX5ihJ2cosdcO9RsIA-nSTCbUpjofU0spg0tS7XWpSRKdHBqWUHlKm59N4sv2fZiZkgx2uo7AKfIkmCG0451gcyiSyG-wsgVcuhNZ2kpB1NGYacO3HluCtgmlxxx7KvZxAZKW4z8rpbPOmMHbd2dXoUZA6rDnzlUA3kQ4OQPsR6xzqN6-e56Jg8CZFmJZ4M1oUV70JuHP7bcoTaQ-UFzyIaEXATTxns5wV7QBqw0C8EA3VBOPMks5yqeLsR9X8Q2EunL9ljAaiQPhM9lp5EjfQ7KEgv8DljT9kUEwJHiTCRcVmnbQKRpe_q_U2KSq8oWn6rLhybITURPvh0vS7vOgFrCWRCiZuTuyxp84i9UgoqbqynLTNAlivDd8Q_C5uMj06hhWvr5mqQ8mqONkYwqLCNyiy4K-4eGn7pggsEdE0xY1yXz4oGiuMkU52MtJaHk6SiDifR13c7qD0O-5WvAEYNtnvHcKEaEcCFvEsrrYF0z-_H2jcnaDnxMPQy5khb4psmuddXVx5H8mHkLau3Sa4iBsKUoHn0h9NFMfbuQbhPjh-5HkFSjEV-3xFopDzIH3xMPWzFKaLmYJofDnWoGg91VY87KJxkMaiwoZ0hNcrDLOseEwj899eCFo6vo-V915KPm2u2mai4nO0fTmMnk8bH8Bisc7zFt3jQnJybqI7XrwaeqC2h_lllqb_ofbqEwSu_31NG_nocyK7vMNQOYl-fbnUDbxKYzVyZvTV0txwLteeyoZV6KwNndm7JBJk5QVMoC-DSIMPZvkJpPdAjNLiscrSP53RqWEgH72ptTSSIxe4X7TnjE9kv28umboz2hxJNwB7akg42qLBvcrhf0LRrRlbPmiYsmnrIqOrfVggJu7MHoHwVeHSDyCM4mW1lat5RvX8paw9CEG8hLvRqzq_qKXMUgOjHpLtRhAcRjYPUZBddbvDpbCZ2hZzlhtlp89ZeYjmUVOf8Tgri3I-aO7j632M3kk6npTsyiQTZCAmCUvtwL0CLaDSh3WPHqsrTLM-lNrroNXvmKbZR4NleFTOyQAYm5cXDMUvEnyzHmhiY6Sfa0BMZoldtZsjOo1kz1cAAAgu5jk7tslXI0EYq0016ZeZ2vbZq1md_1dFMohWjhUDKuKCaxkRCb57elpQK7Wd7p-eRdiGm5bmidEkLVyTfDX5VdCfyGBbI4IDr4sy_d0Cq0zxfrwlfjcvMDQ6quDy2bzExZmj8wkgaNhknwEjy98iA8bF_6fak2dP7DlaEhf3Y9zTZpZ6Pto-GVUePjODnX8rdbCqh5BMwPii4pUAE_EYRUi-0YwxrTYb8lrC6uowxR_-aTibZFaQBfq-tcxbNVdXBSV6astME46c2Aw1X3xLLMX_q9qGKn5SuPPFp89Vwc0ldqcjBoKaw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01304&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQc_Gv7Bce7hc5VNAx_y98aF1HQKWpa__krRGj47fxBsrnhq0pliN5F-MnxYKlsfjuMk5EuRZbu5sPPrfsJRqrm7dw6Lg)